---
track: aiengineering
slug: prompt-engineering
title: Prompt Engineering
mono: Prompt
prefix: PE
order: 2
summary: Instructions, examples, structure and reliable behavior from a model.
---
## Beginner

### Q: What is prompt engineering, and why is it critical for AI applications? {theory}
Prompt engineering is designing instructions, context and examples so an LLM reliably does the task. It is the cheapest, fastest lever to improve quality before RAG or fine-tuning, and it directly controls accuracy, cost and safety.

**Real-world:** A clear prompt with role, task, format and examples can lift extraction accuracy from 70% to 95% without any training.

```mermaid
flowchart LR
  T[Thought] --> A[Action: tool call] --> O[Observation] --> T
```

### Q: What is the difference between prompt engineering and context engineering? {theory}
Prompt engineering is wording the instruction. Context engineering is deciding everything that goes into the context window: instructions, retrieved docs, memory, tool results, history and their ordering/size. In agents, context engineering matters far more than clever wording.

### Q: What is in-context learning, and how does it differ from fine-tuning? {theory}
In-context learning is the model adapting to a task from examples placed in the prompt, with no weight updates. Fine-tuning changes the weights permanently. ICL is instant and flexible but uses context tokens every call; fine-tuning bakes behavior in.

### Q: What is chain-of-thought (CoT) prompting, and when should you use it? {theory}
CoT asks the model to reason step by step before answering, which improves math, logic and multi-step tasks. Use it for reasoning problems; skip it for simple lookups or when using reasoning models that think internally.

**Real-world:** "Think step by step" before computing a refund amount with several discount rules.

### Q: What is tree-of-thought prompting? {theory}
ToT lets the model explore multiple reasoning branches, evaluate partial thoughts and backtrack (search over thoughts), rather than one linear chain. Good for planning/puzzles; expensive.

### Q: What is ReAct (Reasoning + Acting) prompting, and how does it work? {theory}
ReAct interleaves Thought, Action (tool call) and Observation in a loop so the model reasons, uses tools, reads results and continues until it can answer.

**Real-world:** Agent: Thought "need weather", Action search("Pune weather"), Observation "31C", Answer.

### Q: What is a system prompt, and how does it influence model behavior? {theory}
The system prompt is a high-priority instruction block setting role, rules, tone, tools and constraints for the whole conversation. It shapes behavior consistently, but is not a security boundary because users can try to override or extract it.

### Q: What is prompt injection, and how do you defend against it? {theory}
Prompt injection is untrusted text (user input, web pages, emails) that contains instructions the model obeys. Defend with layered controls: separate and label untrusted data, least-privilege tools, input/output filters, human approval for sensitive actions, and never trusting model output as code or commands.

### Q: What is jailbreaking in LLMs, and what are common jailbreak techniques? {theory}
Jailbreaking tricks a model into ignoring its safety rules. Common techniques: role-play personas ("DAN"), hypothetical/fiction framing, encoding or translating the request, multi-turn gradual escalation, and prompt-suffix attacks. Defend with safety training, classifiers and red teaming.

### Q: What is the difference between prompt engineering and prompt tuning? {theory}
Prompt engineering edits text manually and changes nothing in the model. Prompt tuning learns soft prompt embeddings (continuous vectors) via training while the model weights stay frozen.

### Q: What is role prompting, and when is it effective? {theory}
Role prompting assigns a persona ("You are a senior tax accountant") to set tone, depth and vocabulary. It helps with style and domain framing, but does not add real knowledge, so combine with facts and constraints.

### Q: What is prompt chaining, and how do you design a chain of prompts for complex tasks? {theory}
Prompt chaining splits a complex task into sequential prompts where each output feeds the next, with validation between steps.

**Real-world:** Contract review: extract clauses, classify risk, then draft a summary. Each step is testable on its own.

### Q: What are meta-prompts, and how can they be used to generate prompts? {theory}
A meta-prompt asks an LLM to write or improve prompts (given a task description, examples and failure cases). Useful for bootstrapping, optimizing and generating variants (e.g., DSPy-style optimization), but outputs still need evaluation.

### Q: What is the "lost in the middle" problem in long-context prompting? {theory}
Models recall information at the beginning and end of long prompts better than the middle. Put key instructions and critical facts at the start or end, rank retrieved chunks accordingly, and keep the context short.

## Intermediate

### Q: Explain zero-shot, one-shot, and few-shot prompting with examples. {theory}
Zero-shot gives only the instruction. One-shot adds one example. Few-shot adds several examples to show format and style.

**Real-world:** "Classify sentiment: 'Loved it' -> Positive. 'Terrible' -> Negative. 'It was okay' -> ?" is few-shot.

### Q: Explain self-consistency prompting and how it improves reasoning. {theory}
Sample several chain-of-thought answers at higher temperature and take the majority final answer. It reduces random reasoning errors at the price of more tokens.

### Q: How do you structure prompts for consistent structured output (JSON, XML)? {theory}
Provide an explicit schema and example, use JSON mode/structured outputs or function calling, apply constrained decoding, keep temperature low, validate with a schema (Pydantic/JSON Schema) and retry on failure with the error.

### Q: How do you optimize prompts for cost and latency? {theory}
Shorten prompts, remove redundant instructions, use prompt caching for static prefixes, route easy tasks to smaller models, cap output length, batch requests, and stream responses. Measure tokens per request and p95 latency.

### Q: How do you handle multi-turn conversations with LLMs? {theory}
Send history with each call (or a summary plus recent turns), keep the system prompt pinned, trim old turns by token budget, store long-term facts separately, and handle references like "that one" by passing sufficient prior context.

### Q: How do you evaluate and iterate on prompt quality? {theory}
Build a labeled test set, define metrics (accuracy, format validity, rubric/LLM-judge scores), change one thing at a time, compare versions, review failures, and track results. Treat prompts like code with versioning and regression tests.

### Q: How do you handle edge cases and adversarial inputs in prompt design? {theory}
List edge cases (empty, very long, malformed, multilingual, hostile input) in the eval set, add instructions for them, pre-validate inputs, use delimiters around user content, include refusal and fallback paths, and test with red-team prompts.

### Q: How do you handle multi-language prompting effectively? {theory}
Write instructions in one language (usually English) and specify the response language, test per language, supply native examples, use multilingual models, and mind tokenization cost for non-English text.

## Scenarios and design

### Q: What is a prompt template, and how do you design one for production use? {scenario}
A template is a reusable prompt with variables (user input, context, date) and fixed instructions. For production: version it, separate system/user parts, validate inputs, escape untrusted content, include output schema, and test with a regression set.

### Q: What are the common failure modes in prompting, and how do you debug them? {scenario}
Common failures: ambiguity, ignored constraints, hallucination, wrong format, verbosity, sensitivity to wording, position bias. Debug by simplifying the prompt, inspecting failures, adding examples or explicit constraints, lowering temperature, and testing components in isolation.

### Q: What are output parsers, and why are they needed for production applications? {scenario}
Output parsers convert free-form LLM text into structured objects (JSON, enums, dates), validate them and trigger retries on failure, so downstream code does not break on unexpected text.

### Q: Your few-shot prompting gives inconsistent results across similar inputs. How do you stabilize it? {scenario}
Use fixed, diverse and representative examples, order them consistently, balance classes, include edge cases, retrieve examples dynamically by similarity, lower temperature, and add a clear format instruction.

### Q: Your LLM classification system is too sensitive to prompt wording changes. How do you reduce prompt sensitivity? {scenario}
Use clear label definitions and several examples, evaluate on paraphrased prompts, average across prompt variants (ensembling), calibrate with logprobs, or fine-tune a classifier on labeled data for stability.

### Q: Your chatbot's system prompt containing proprietary business logic is being leaked by users. How do you prevent it? {scenario}
Assume the system prompt can leak: keep secrets and business rules in server-side code, not in the prompt. Add refusal instructions, output filters for prompt text, and monitoring. Never put keys or sensitive logic in prompts.

### Q: Your LLM agent is vulnerable to prompt injection that reveals the system prompt. How do you defend it? {scenario}
Treat the model as untrusted: give tools least privilege, validate and filter outputs, mark external content as data not instructions, require human approval for risky actions, run injection detectors, and red-team regularly.

### Q: Your chain-of-thought prompting is not improving LLM accuracy on reasoning tasks. What do you fix? {scenario}
Check that the task needs reasoning (not retrieval), the model is capable enough, examples show good reasoning, the final answer is extracted cleanly, and self-consistency or a verifier is used. For reasoning models, remove "think step by step" and let built-in thinking work.

### Q: Your AI system works in English but fails for other languages. How do you add multilingual support? {scenario}
Evaluate per language, use multilingual models, provide examples in target languages, specify output language, translate with fallback, localize terminology, and check tokenization and retrieval quality per language.

### Q: Your zero-shot cross-lingual transfer from English fails on other languages. How do you fix it? {scenario}
Add few-shot examples in the target language, translate the prompt or instructions, use a model with strong multilingual training, fine-tune on target language data, or translate input to English and back as a fallback.
