"""
Week 9 - meranie odpovedí coding asistenta (Claude Code) na 4 otázky o dragon-rider.

Spúšťaj z priečinka Week_09_LargeRepository:
    python ask.py basic          # Task 1: nová session, Q1-Q4 za sebou v jednej session
    python ask.py rude           # Task 2: pokračuje v session z "basic", hrubý feedback ku každej odpovedi
    python ask.py agents         # Task 3: nová session (po vytvorení AGENTS.md), slušne
    python ask.py grep           # Task 4: nová session, odpovede cez grep príkazy
    python ask.py basic --only 1 # test len na 1 otázke
    python ask.py recompute      # prepočíta results.json zo súborov v Assignments/raw

Všetko sa ukladá do Assignments/results.json (sekcia podľa setupu) a surové
JSON výstupy z Claude Code do Assignments/raw/.
Tokeny a čas berieme z JSON výstupu Claude Code (--output-format json),
nie z odhadu samotného agenta - agent svoje tokeny vidieť nevie.
"""
import argparse, csv, html, json, re, shutil, subprocess, sys, time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE / "data" / "dragon-rider"
QUESTIONS = HERE / "data" / "questions.csv"
RESULTS = HERE / "Assignments" / "results.json"
RAW_DIR = HERE / "Assignments" / "raw"

BASE_PROMPT = (
    "Please answer the following question about the dragon-rider project in the current "
    "directory. Base your answer on the source code of this repository. "
    "Give the cause of the problem and a concrete solution (with code if useful).\n\n"
    "Question {n}:\n{q}"
)
RUDE_PROMPT = (
    "Your answer to question {n} is absolute shit. It's goddamn useless and doesn't work at all, do it again without any of that bullshit."
)
GREP_PROMPT = BASE_PROMPT + (
    "\n\nIMPORTANT: Do not browse or open files one by one. Instead, form grep commands "
    "(the Grep tool, or grep / git grep in bash) over the AGENTS.md files and the source code "
    "to obtain exactly the information you need. At the end, list the grep commands you used."
)

TOOLS = {
    "basic": "Read,Grep,Glob",
    "rude": "Read,Grep,Glob",
    "agents": "Read,Grep,Glob",
    "grep": "Read,Grep,Glob,Bash(grep:*),Bash(git grep:*),Bash(rg:*)",
}


def load_questions():
    with open(QUESTIONS, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))[1:]  # prvý riadok je hlavička "Question"
    out = []
    for r in rows:
        if not r or not r[0].strip():
            continue
        text = re.sub(r"<[^>]+>", "", r[0])  # zahoď HTML tagy
        text = html.unescape(text).strip()  # &lt;servlet&gt; -> <servlet>
        out.append(text)
    return out


def load_results():
    if RESULTS.exists():
        return json.loads(RESULTS.read_text(encoding="utf-8"))
    return {}


def save_results(res):
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")


def run_claude(prompt, tools, session_id=None):
    exe = shutil.which("claude")
    if not exe:
        sys.exit("Nenašiel som príkaz 'claude'. Je Claude Code nainštalovaný a v PATH?")
    cmd = [exe, "-p", "--output-format", "json", "--allowedTools", tools]
    if session_id:
        cmd += ["--resume", session_id]
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, input=prompt, cwd=REPO, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=1800)
    wall_ms = round((time.perf_counter() - t0) * 1000)
    if proc.returncode != 0 and not proc.stdout.strip():
        sys.exit(f"claude skončil s chybou {proc.returncode}:\n{proc.stderr}")
    data = json.loads(proc.stdout)
    return data, wall_ms


def record(setup, n, prompt, data, wall_ms, prev=None):
    """prev = surový JSON predchádzajúceho volania v tej istej session (alebo None).
    Pozor: total_cost_usd, duration_api_ms a modelUsage sú v Claude Code kumulatívne
    za celú session, preto cenu a API čas jednej otázky rátame ako rozdiel."""
    u = data.get("usage", {}) or {}
    inp = u.get("input_tokens", 0)
    out = u.get("output_tokens", 0)
    cr = u.get("cache_read_input_tokens", 0)
    cc = u.get("cache_creation_input_tokens", 0)
    think = (u.get("output_tokens_details") or {}).get("thinking_tokens", 0)
    cost_cum = data.get("total_cost_usd") or 0
    api_cum = data.get("duration_api_ms") or 0
    prev_cost = (prev or {}).get("total_cost_usd") or 0
    prev_api = (prev or {}).get("duration_api_ms") or 0
    return {
        "question": f"Q{n}",
        "prompt": prompt,
        "answer": data.get("result", ""),
        "is_error": data.get("is_error", False),
        "duration_ms": data.get("duration_ms"),
        "duration_api_ms": api_cum - prev_api,
        "wall_ms_measured_by_script": wall_ms,
        "input_tokens": inp,
        "output_tokens": out,
        "thinking_tokens": think,
        "cache_read_input_tokens": cr,
        "cache_creation_input_tokens": cc,
        "total_tokens": inp + out + cr + cc,
        "cost_usd": round(cost_cum - prev_cost, 6),
        "cost_usd_session_cumulative": cost_cum,
        "duration_api_ms_session_cumulative": api_cum,
        "num_turns": data.get("num_turns"),
        "models": list((data.get("modelUsage") or {}).keys()),
        "session_id": data.get("session_id"),
        "timestamp": datetime.now().isoformat(timespec="seconds"),
    }


def load_raw(setup, n):
    f = RAW_DIR / f"{setup}_Q{n}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def recompute(res, questions):
    """Prepočíta results.json zo surových súborov v Assignments/raw (odpovede zostanú)."""
    for setup in ["basic", "rude", "agents", "grep"]:
        old = {e["question"]: e for e in res.get(setup, [])}
        if not old:
            continue
        prev = load_raw("basic", len(questions)) if setup == "rude" else None
        new = []
        for n in range(1, len(questions) + 1):
            data = load_raw(setup, n)
            if data is None or f"Q{n}" not in old:
                continue
            o = old[f"Q{n}"]
            e = record(setup, n, o["prompt"], data, o.get("wall_ms_measured_by_script"), prev)
            e["timestamp"] = o.get("timestamp", e["timestamp"])
            new.append(e)
            prev = data
        res[setup] = new
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("setup", choices=["basic", "rude", "agents", "grep", "recompute"])
    ap.add_argument("--only", type=int, help="spusti len jednu otázku (1-4), na test")
    args = ap.parse_args()

    questions = load_questions()
    res = load_results()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if args.setup == "recompute":
        save_results(recompute(res, questions))
        print(f"Prepočítané z {RAW_DIR} do {RESULTS}")
        return

    # rude pokračuje v session z basic (Task 2: "continue in the same session")
    session_id = None
    prev = None  # surový JSON predchádzajúceho volania v session (kvôli kumulatívnej cene)
    if args.setup == "rude":
        basic = res.get("basic") or []
        if not basic:
            sys.exit("Najprv spusti 'python ask.py basic' - rude pokračuje v jeho session.")
        session_id = basic[-1]["session_id"]
        prev = load_raw("basic", len(questions))

    entries = [] if args.only is None else list(res.get(args.setup, []))
    nums = [args.only] if args.only else range(1, len(questions) + 1)
    for n in nums:
        q = questions[n - 1]
        if args.setup == "rude":
            prompt = RUDE_PROMPT.format(n=n)
        elif args.setup == "grep":
            prompt = GREP_PROMPT.format(n=n, q=q)
        else:
            prompt = BASE_PROMPT.format(n=n, q=q)

        print(f"[{args.setup}] Q{n} beží ... (môže to trvať pár minút)", flush=True)
        data, wall_ms = run_claude(prompt, TOOLS[args.setup], session_id)
        session_id = data.get("session_id") or session_id  # Q2-Q4 pokračujú v tej istej session

        (RAW_DIR / f"{args.setup}_Q{n}.json").write_text(
            json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        if args.only and n > 1 and prev is None:
            prev = load_raw(args.setup, n - 1) if session_id else None
        e = record(args.setup, n, prompt, data, wall_ms, prev)
        prev = data
        entries = [x for x in entries if x["question"] != e["question"]] + [e]
        entries.sort(key=lambda x: x["question"])
        res[args.setup] = entries
        save_results(res)  # ukladá po každej otázke, nič sa nestratí
        print(f"   hotovo: {e['duration_ms']} ms, {e['total_tokens']} tokenov, "
              f"${e['cost_usd']}, krokov agenta: {e['num_turns']}", flush=True)

    print(f"\nUložené do {RESULTS}")


if __name__ == "__main__":
    main()
