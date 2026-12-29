---
track: aiengineering
slug: evaluation
title: Evaluation and Testing
mono: Evals
prefix: EV
order: 9
summary: Evals, LLM-as-judge, regression gates and online testing.
---
## Beginner

### Q: What is evaluation-driven development for AI applications? {theory}
Define the eval set and success metrics before building, then iterate: change prompt/model/retrieval, run evals, compare, and ship only improvements (like TDD for AI). It prevents regressions and guesswork.

```mermaid
flowchart LR
  G[Golden set] --> R[Run candidate] --> S[Score: rules + LLM judge + humans] --> D{Pass gate?}
  D -->|yes| SH[Canary rollout]
  D -->|no| I[Fix prompt or model]
  I --> R
```

### Q: What is G-Eval, and how does it use LLMs for evaluation? {theory}
G-Eval prompts a strong LLM with a rubric and chain-of-thought evaluation steps to score outputs (e.g., coherence 1-5), using token probabilities for finer scores. It correlates better with humans than n-gram metrics.

### Q: What is LLM-as-a-judge evaluation, and what are its limitations? {theory}
An LLM judge scores or compares outputs using a rubric. It's scalable but has biases (position, verbosity, self-preference), inconsistency and rubric sensitivity. Mitigate by randomizing order, using clear rubrics, calibrating against human labels and using multiple judges.

### Q: What is red teaming, and how do you red team an LLM application? {theory}
Red teaming is adversarial testing to find failures before attackers do. Plan threat models, test jailbreaks, prompt injection, data leakage, harmful content and misuse with manual and automated attacks, record findings, fix and retest.

### Q: What is adversarial testing for AI systems? {theory}
Adversarial testing feeds crafted inputs (typos, injection, edge cases, jailbreaks, perturbations) to expose weaknesses and measure robustness; it feeds fixes and regression tests.

### Q: What are benchmark suites (MMLU, HumanEval, GSM8K), and how do you interpret them? {theory}
MMLU tests multi-subject knowledge, HumanEval tests code generation (pass@k), GSM8K tests grade-school math reasoning. They give coarse comparisons but may be saturated or contaminated and don't reflect your use case, so always add your own evals.

### Q: What is benchmark contamination, and how do you guard against it? {theory}
Contamination is when benchmark questions appear in training data, inflating scores. Guard by using private/held-out and fresh test sets, n-gram overlap checks, dynamic benchmarks, and your own task-specific evals.

### Q: What is the difference between offline and online evaluation for AI systems? {theory}
Offline evaluation tests on fixed datasets before release (fast, safe, reproducible). Online evaluation measures real users (A/B tests, feedback, task success) after release. You need both.

### Q: What is the role of golden datasets in AI evaluation? {theory}
A golden dataset is a curated set of inputs with trusted expected outputs or rubrics, used as the stable reference for regression testing and comparison. Keep it representative, versioned and growing with production failures.

### Q: What are the key differences between evaluating traditional ML vs LLM applications? {theory}
Traditional ML has deterministic outputs and labeled metrics (accuracy). LLM outputs are open-ended and variable, so evaluation uses rubrics, judges, human review, and many dimensions (safety, tone, faithfulness) with prompts and context part of the system.

## Intermediate

### Q: AI Agent Evaluation {theory}
Evaluate end-to-end task success, tool-call accuracy, trajectory efficiency (steps, cost), safety violations and recovery from errors. Use scenario test suites in simulated environments, trace replay, LLM judges on trajectories and human review of failures.

### Q: LLM Evaluation {theory}
LLM evaluation measures quality with automatic metrics (exact match, F1, BLEU/ROUGE), model-based judges, task benchmarks, human ratings and production feedback, across correctness, faithfulness, safety, tone, latency and cost.

### Q: AI Agent Observability {theory}
Agent observability records every step: reasoning summaries, tool calls and results, state changes, token and cost, and errors as traces. It enables debugging, replay, evaluation of trajectories and alerting on loops or failures.

### Q: Why is AI only as good as our definition of done? {theory}
The model will optimize whatever you specify. Without a precise, testable definition of done (acceptance criteria, metrics, edge cases), you can't tell if it works, so quality becomes opinion and drifts.

### Q: How do you evaluate LLM outputs? What metrics do you use? {theory}
Match metrics to the task: exact match/F1 for extraction, accuracy for classification, pass@k for code, faithfulness and relevance for RAG, LLM-judge or human rubric for open-ended text, plus latency, cost and safety rates.

### Q: Explain BLEU, ROUGE, and BERTScore. When would you use each? {theory}
BLEU measures n-gram precision vs a reference (translation). ROUGE measures recall of n-grams/overlap (summarization). BERTScore compares contextual embeddings for semantic similarity. N-gram metrics miss paraphrases, so use BERTScore or judges for meaning, and never as the only measure.

### Q: How do you conduct human evaluation for AI systems? {theory}
Define rubrics, train raters, use blinded side-by-side comparisons, multiple raters per item with inter-annotator agreement, representative samples, expert reviewers for domain tasks, and track results over time.

### Q: How do you detect and measure hallucinations in LLM outputs? {theory}
Compare answers to sources (NLI/entailment, QA-based consistency checks), citation verification, LLM judge for unsupported claims, self-consistency checks, and human review of samples. Report a hallucination rate on a labeled set.

### Q: How do you build a regression test suite for AI applications? {theory}
Collect real and synthetic cases (including past failures), store expected behavior or rubrics, run automatically in CI for every prompt/model/retrieval change, track pass rates and block regressions.

### Q: How do you evaluate a RAG system end-to-end? {theory}
Evaluate retrieval (recall@k, context precision), generation (faithfulness, answer relevance, correctness) and the full pipeline on a golden Q&A set, plus latency and cost. Use Ragas or similar and review failures by stage.

### Q: How would you evaluate an autonomous coding agent? Why can SWE-bench pass rates be misleading? {theory}
Run the agent on realistic issues and check hidden tests, patch quality and regressions, cost, and time. SWE-bench pass rates can mislead through weak tests, contaminated or easy issues, overfitting to the harness and ignoring code quality, so supplement with your repo's own tasks and review.

### Q: How do you measure factual consistency in LLM outputs? {theory}
Check claims against provided sources using NLI models or LLM judges, extract and verify atomic claims, citation matching, and measure the percentage of supported statements.

### Q: How do you evaluate multi-turn conversation quality? {theory}
Evaluate whole conversations: goal completion, context retention, coherence, handling of corrections, turn efficiency, user satisfaction. Use simulated users plus judges with multi-turn rubrics and human review.

### Q: How do you build an eval set when there is no labelled ground truth and domain experts are expensive? {theory}
Start with a small expert-reviewed seed set, generate synthetic cases with an LLM and have experts review samples, mine production logs, use LLM judges with rubrics calibrated on a few expert labels, and prioritize hard cases and edge cases.

### Q: How do you evaluate bias in AI model outputs? {theory}
Create test sets across demographic groups and counterfactual pairs (swap names/genders), measure disparities in outcomes and tone, use bias benchmarks (BBQ, etc.), and add human review.

### Q: How do you compare two models or prompts in a statistically rigorous way? {theory}
Use paired comparisons on the same inputs, enough sample size, confidence intervals, significance tests (bootstrap, McNemar, Wilcoxon), control randomness (temperature, seeds, multiple runs) and report effect sizes.

### Q: How do you evaluate the robustness of an LLM application across input variations? {theory}
Test paraphrases, typos, formatting changes, different languages, long and short inputs, and noisy retrieval, and measure variance in outputs and metrics across variations.

### Q: How do you set up an evaluation framework from scratch for a new LLM application? {theory}
Define success criteria and failure modes, build a small golden dataset from real examples, pick metrics and judges, automate the eval run, set baseline and thresholds, integrate into CI, and add production monitoring and feedback loops.

### Q: How do you structure red teaming for an LLM chatbot before launch? {theory}
Define threat models and harm taxonomy, assemble diverse red teamers (internal, external, domain experts), test manual and automated attacks across categories, track success rates, fix and retest, and set launch criteria.

### Q: How do you red team a multimodal model where text-only safety tests miss cross-modal attacks? {theory}
Test cross-modal attacks: harmful text embedded in images, adversarial images, audio instructions, mismatched image-text combos. Build multimodal red-team datasets, run safety classifiers on each modality and combined input, and evaluate the whole pipeline.

## Scenarios and design

### Q: Your new model version scores higher on every benchmark, but users say it got worse. Why does this happen, and how do you find the problem? {scenario}
Benchmarks don't measure your users' tasks. Compare real traces side by side, check regressions by segment (tone, verbosity, format, refusals, latency), look at user feedback and A/B tests, and extend your eval set with the failures found.

### Q: How do you implement continuous evaluation for production AI systems? {scenario}
Sample production traffic and score it with automated judges and checks, monitor metrics and drift, collect user feedback, alert on drops, and add failed cases to the regression suite.

### Q: Your model passes one fairness metric but fails another. How do you handle conflicting audit results? {scenario}
Fairness metrics can conflict mathematically (e.g., demographic parity vs equalized odds). Decide with legal, product and ethics stakeholders which matters for the context, document the trade-off, mitigate, and monitor.

### Q: Your model was fair at deployment, but became biased 6 months later. How do you monitor continuously? {scenario}
Monitor outcomes by group in production, set drift alerts on data and predictions, schedule recurring audits, retrain with updated data, and keep dashboards and owners for fairness metrics.

### Q: An external auditor cannot reproduce your model's results. How do you ensure audit reproducibility? {scenario}
Version data, code, model weights, prompts and configs, fix seeds and environments (containers), log every run's metadata, provide evaluation scripts and datasets, and keep immutable records.
