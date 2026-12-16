# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 3b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: I appreciate inclusion of CoT as a bit different framework compared to those that define prompt sections; look up think tags for alternative ways to prompt LLM to reason

## Task 2
- Awarded: 1b
- Commentary: it would be nice to see a violin plot of individual inference times; Claude Opus is the beast here - CoT seems like outsider here due to inference times and no gain in accuraccy -> with weaker model, you'd typically observe tradeoff accuracy-inference time between CoT and non-CoT prompts

## Task 3
- Awarded: 1b
- Commentary: F1 is nice choice here as the most used classification/retrieval metric; notice how different/more nuanced metric can make a big difference in comparisons

## Task 4
- Awarded: 0b
- Commentary: nothing submitted

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: topic-wise packaging of requirements is very nice along with observed issue of losing requirement when processing all at once; cache is nice addition, more so the mock LLM; the TF-IDF + cosine similarity with stop words, stemming already form a nice NLP pipeline, is there a reason for preffering stems over lemmas (not doubting it, just curious)?; structuring the code into several scripts is nice - even more if each agent was a separate script; the output document has nice features such as the preface, summaries, table of analysed documents, priority justification, classification by several aspects - functional vs. non-f., authentication vs. analytics vs. ..., open issues; nice use of LangGraph's map-reduce/orchestrator-worker
- Breakdown:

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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: with the first prompt, you ensured nice results; walking one-by-one through the architectures is nice; asking specific questions afterwards is a double-edged blade - on one hand, you receive answers generated in full complexity of the problem, on the other hand you risk context degradation by approaching model's context window, it may not be problem for this model-problem size, but you may experience situations with much more complex architectures or models with smaller context window, also keep in mind that context degrades earlier than it formally overflows

## Task 2
- Awarded: 1.5b
- Commentary: cool that you reiterate the ADR based on human perception (from a first glance its difficult to tell why A won) - this detailed was lost on many ADRs I read for these labs; TLDR is a cool idea; I appreciate the subtle detail 'Status Proposed', many mindlessly marked it 'Accepted' - it needs to be accepted by the decision maker (as you hint by 'pending team review'); cool that 'context' is so detailed; great that you include detailed Rationale of the decision; options against decision drivers a cool idea

## Task 3
- Awarded: 2b
- Commentary: great that the skill reduced time and improved some aspects; the weaker aspects can be mitigated by skill refinement or by carrying conversation; the skill's purpose is not necessarily autonomy - it may just save you from repetitively explaining things, but can still involve you in the discussion; cool that you split the skill into two - those are indeed two separate activities and one can be performed without the other; both have nice quality gates (Q&A, checklist); you are right that skill reduces involvement and therefore contributes to your deskilling - but so does any tool simplifying your life; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 0.75b
- Commentary: AST parsing is exactly what we hoped to see, great; I find the rejected idea of 1 file-1 chunk interesting, cool that it was part of the consideration; your observation about the repository fitting into the context window and therefore not needing RAG in this instance is very on point - proving repository that exceeds context windows would put strain on both free plans and paid plans as well, plus debugging would be much more time-consuming; cool that you differentiate chunks based on what they are (method, class, module....); one weakness of your approach is ommiting non-python files - configuration, documentation, etc. files may be just as valid for repository-level context; also you recognize that RAG is not needed for this repository but will be for larger repositories - why don't you apply the same logic on chunk size (you state that in this repository, per-method chunking yields chunks of reasonable size) - what if in different repository methods were huge?

## Task 3
- Awarded: 1.75b
- Commentary: great that you use an offline embedder, even moreso that you acknowledge it is not code-oriented (absolutely allright for scope of this assignment); npy for vectors plus JSON for metadata is definitely better than plain JSON; it would be cooler to see a vector database in use, but at least you explicitly acknowledge that

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; chunk-type and empty method filtering are nice additions

## Task 5
- Awarded: 1b
- Commentary: great that the setup worked for some cases; your remark about RAG not retrieving all relevant code is correct - more in the bonus section

## Bonus 1
- Awarded: 1b
- Commentary: the idea of retrieving relevant code via deterministic dependency identification plus RAG for enforcing repository-level consistency is much better than what we did for the lab(imagine implementing all of it); the remark about overfitting to tests and idea of holding some back is a fantastic addition; also your are correct about the way harnesses retrieve context these days (hence why Marcus stated that RAG is dead), but sometimes you build your own harness (remember when you created the LangGraph agentic network) where RAG can make more sense or just be easier to implement, the extra point is that sometimes grep may struggle to match texts formulated differently (even if the expression in grep contains several alternatives), whereas vector similarity is a statistics-based model of semantics

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task 1 - output styles feature is a good option, you can use use Claude.md to specify some base instructions, alternatively system prompt can also be modified (claude --append-system-prompt) or fully replaced (claude --system-prompt) via CLI (or so I read it); task4 - I also found https://github.com/anthropics/claude-code/issues/27359 but perhaps overkill for this lab - a custom agent is a good option;

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
