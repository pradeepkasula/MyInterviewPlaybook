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

### Q: What do temperature and top-p control, and what settings suit extraction versus brainstorming? {theory}
At each step the model produces a probability for every possible next token; sampling settings decide how it picks one.

- **Temperature** scales those probabilities. Low values (0 to 0.3) make the most likely token win almost always, so output is focused and repeatable. Higher values (0.7 to 1.0) flatten the distribution, giving more varied and creative text and more mistakes.
- **Top-p (nucleus sampling)** keeps only the smallest set of tokens whose probabilities add up to p (for example 0.9) and samples from those, cutting off the long tail of unlikely tokens.
- **Top-k** keeps only the k most likely tokens.

Typical choices:
- Extraction, classification, structured output, code: low temperature.
- Drafting, summarizing for people: moderate.
- Brainstorming names or test ideas: higher, and ask for several options.

Usually tune temperature or top-p, not both. Low temperature does not make answers correct, it makes them consistent; a wrong answer can be very repeatable. Some newer reasoning models fix or restrict these settings, so check the provider's documentation.

## Intermediate

### Q: How do you get reliable structured output, such as JSON, from an LLM? {coding}
Asking "reply in JSON" in the prompt works most of the time, which is not good enough for a pipeline. Use the strongest mechanism the provider offers, and validate anyway.

1. **Schema-constrained output:** many APIs accept a JSON Schema (structured outputs, or a tool definition whose input schema is your structure) and constrain generation to match it.
2. **Validate in code** with the same schema or a typed class, and treat a failure as a normal error.
3. **Retry with the validation error** included, a limited number of times, then send the item to a review queue.

```java
record ClaimExtraction(String policyNumber, LocalDate lossDate, BigDecimal amount, String lossType) {}

ClaimExtraction extract(String emailText) {
    String json = llm.complete(
        "Extract the claim fields from the email. Use null when a field is missing.",
        emailText,
        JsonSchema.of(ClaimExtraction.class));       // provider's structured output feature
    ClaimExtraction c = mapper.readValue(json, ClaimExtraction.class);
    validator.validate(c);                           // business rules: formats, ranges
    return c;
}
```

Prompt tips: describe each field and its format, say what to do when a value is missing (null, not a guess), give one or two examples for tricky cases, and keep the schema flat and small. Libraries such as Spring AI and LangChain4j map responses straight into Java records.

## Experienced

### Q: After switching to a newer model, a claim-classification feature quietly got worse. How do you catch this before release and prevent it? {scenario}
Model upgrades change behaviour even when the prompt stays the same: different defaults, different handling of edge cases, different output formats. Without an evaluation set you only find out from users.

Catch it:
- **Build an evaluation set** of a few hundred real, labelled examples (anonymized), weighted toward hard and costly cases: ambiguous descriptions, rare categories, mixed languages.
- **Measure per class,** not only overall accuracy: precision and recall for each category, plus the confusion matrix, since a drop in one rare but important class hides inside a good average.
- **Run it in CI** for every change to the model, prompt, temperature or preprocessing, and block the release if metrics fall below agreed thresholds.
- **Compare side by side** before switching: run old and new models on recent production traffic in shadow mode and review disagreements.

Prevent and recover:
- **Pin model versions** (dated or versioned model IDs) instead of moving aliases, so upgrades are deliberate.
- Keep the prompt, model ID and settings in versioned configuration so you can roll back in minutes.
- Monitor in production: label distribution drift, the share of low-confidence results, and human-review overrides.
- Re-tune the prompt for the new model with the evaluation set, rather than assuming the old prompt is optimal.
