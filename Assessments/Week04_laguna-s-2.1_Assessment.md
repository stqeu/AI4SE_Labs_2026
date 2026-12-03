# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a well-structured LangGraph pipeline that turns a corpus of mixed document types into a single structured requirements document. It uses 5 LLM-invoking nodes (extractor, planner, consolidator, reviewer, reviser) and 5 deterministic nodes (loader, prededup, assembler, validator, renderer) across 3 distinct models (gpt-5-mini, gpt-5.6-luna, gpt-6-luna), with a reviewer→reviser→validator feedback loop bounded by a deterministic router. The final run produced 308 requirements and 13 blacklisted statements from 714 candidates, all accounted for exactly once and traced to all 20 input documents. All ANS1–ANS5 and OS1–OS9 requirements are met or explicitly addressed.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `agentic_network/nodes/llm.py:281` reviewer_node, `:219` planner_node, `:245` consolidator_node, `:570` reviser_node, `:111` extractor_node — five LLM-invoking nodes (extractor, planner, consolidator, reviewer, reviser), each calling `call_json`/`call_complete` from `llm_client.py`.

**ANS2** - `agentic_network/nodes/deterministic.py:149` loader_node, `:165` prededup_node, `:359` assembler_node, `:571` validator_node, `:775` renderer_node (plus `repair_plan` at `:194`) — five deterministic non-AI nodes doing file loading, TF-IDF similarity, assembly, validation, and rendering.

**ANS3** - `agentic_network/graph.py:98-100` conditional edge from reviewer via `route_after_review` (`:61`) back to reviser, and `reviser → validator` (`:100`) — a feedback loop where the reviewer checks the consolidator/reviser output and loops until approved, max 3 rounds.

**ANS4** - `agentic_network/config.py:27-31` defines `model_extractor=gpt-5-mini`, `model_planner=gpt-5.6-luna`, `model_consolidator=gpt-5.6-luna`, `model_reviewer=gpt-6-luna`; `.env.example:8-10` confirms the three distinct models. Run log (`RUN_LOG.md`) confirms all three were used in one run.

**ANS5** - `agentic_network/graph.py:78` `StateGraph(GraphState)`, `:39` `fan_out_documents` returning `Send`, `:46` `fan_out_topics` returning `Send`, `:98-99` conditional edges for the loop, `:102` `g.compile()` — full LangGraph wiring with a typed state and two `Send` fan-outs.

**OS1** - `agentic_network/nodes/deterministic.py:589` `render_markdown` writes one single `requirements.md` with structured sections: About, ID scheme + priority scale, Glossary, Source documents, Functional requirements, Non-functional/constraints, Traceability, Blacklist, Open issues.

**OS2** - `agentic_network/nodes/deterministic.py:438-440` validator assigns `FR-nnn`/`NFR-nnn`/`CON-nnn`/`BL-nnn` via deterministic counter from `ID_PREFIX` (`schemas.py:68`); LLM schemas deliberately contain no ID fields (`schemas.py:12-13`).

**OS3** - Consolidator task A merges semantic duplicates (`prompts.py:137`); Planner rule 1 co-locates same-need candidates in one topic (`prompts.py:81-85`); pre-dedup (`nodes/deterministic.py:165`) groups near-duplicates; reviewer check 1 (`prompts.py:261`); validator flags candidates used by two requirements (`nodes/deterministic.py:508-530`).

**OS4** - Extractor rule 7 requires verbatim evidence (`prompts.py:42`); extraction runs once per document so source is certain (`nodes/llm.py:57-91`); `source_doc_id` attached by code (`schemas.py:143`); validator derives `sources` from `merged_from` (`nodes/deterministic.py:427-428`); bidirectional traceability tables in `render_markdown` (`nodes/deterministic.py:710-729`).

**OS5** - `prompts.py:115-117` writing rule: name 3–8 words, description starts with "The system shall" as one paragraph of 3–6 sentences; validator flags descriptions under 30 words (`nodes/deterministic.py:451-458`) and names over 10 words (`nodes/deterministic.py:473-478`).

**OS6** - `prompts.py:123-126` specifies MoSCoW scale; priority definitions rendered in section 2 of the document (`nodes/deterministic.py:649-655`); `PRIORITY_SCALE` in `schemas.py:46-64`; extractor rule 8 collects priority hints (`prompts.py:44-46`).

**OS7** - Planner glossary picks one preferred term per concept (`prompts.py:91-95`); Consolidator task C resolves conflicts (`prompts.py:144-149`); Consolidator task F returns only new glossary terms (`prompts.py:161-162`); topic names become consistent document sections (`nodes/deterministic.py:348-349`); reviewer checks terminology (`prompts.py:263-264`).

**OS8** - Extractor rule 1: "Missing a requirement is worse than extracting one too many" (`prompts.py:16-23`); Consolidator task B: "account for every candidate" + COMPLETENESS_REPAIR (`prompts.py:141-143`, `nodes/llm.py:193-213`); plan repair assigns forgotten candidates (`nodes/deterministic.py:236-246`); validator blocks approval while any candidate is unaccounted (`nodes/deterministic.py:532-545`).

**OS9** - Consolidator task D blacklists with reason conflict/nonsensical/out_of_scope plus explanation (`prompts.py:150-155`); blacklist section rendered in `requirements.md` with reason, sources, conflicting requirement, and explanation (`nodes/deterministic.py:732-749`); validator checks out_of_scope discards explain why the item is not about the software (`nodes/deterministic.py:491-500`).
