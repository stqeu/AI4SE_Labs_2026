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