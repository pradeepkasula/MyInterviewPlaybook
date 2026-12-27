---
track: ai
slug: llm
title: LLM Fundamentals
mono: LLM
prefix: L
order: 1
summary: Tokens, context windows, sampling, prompting, structured output, cost and latency of large language models.
---
## Beginner

### Q: What are tokens and the context window, and why do they matter for cost and quality? {theory}
- **Token:** the unit a model reads and writes, a word piece of roughly 3 to 4 characters of English on average. Code, numbers and many non-English scripts use more tokens per word.
- **Context window:** the maximum number of tokens the model can consider at once, counting the system prompt, conversation history, retrieved documents, tool results and the answer it generates.

Why they matter:
- **Cost:** APIs charge per input and output token, and output tokens usually cost several times more. Sending a whole 200-page policy document on every call is expensive; retrieving the three relevant sections is not.
- **Latency:** time to first token grows with input size, and total time grows with output length.
- **Quality:** a bigger context is not automatically better. Relevant facts buried among irrelevant ones are used less reliably, so curate what goes in.
- **Limits:** if the prompt plus the expected answer exceed the window, the request fails or history has to be trimmed or summarized.

Practical habits: count tokens with the provider's tokenizer or API, cap output length, put stable instructions first so prompt caching can reuse them, and log token usage per feature.
