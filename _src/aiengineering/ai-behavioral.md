---
track: aiengineering
slug: ai-behavioral
title: Behavioral and Scenario-Based Questions
mono: STAR
prefix: BH
order: 14
summary: Judgment, ownership and communication for AI roles.
---
## Scenarios and design

### Q: What is AI Engineering, and how does it differ from Machine Learning Engineering? {scenario}
AI engineering builds products on top of pre-trained foundation models (prompting, RAG, agents, evaluation, serving, safety). ML engineering mostly trains and deploys custom models from data (features, training pipelines, tuning). AI engineers focus on integration, evals and reliability rather than model training.

```mermaid
flowchart LR
  S[Situation] --> T[Task] --> A[Action] --> R[Result] --> L[Lesson]
```

### Q: How do you decide whether a problem needs AI or a traditional software solution? {scenario}
Use AI when the task is fuzzy, language-heavy or has too many rules to code (summarizing, classification of free text, extraction, conversation). Use traditional software when rules are clear, outputs must be exact, or errors are costly. Often combine them: AI for understanding, code for decisions.

### Q: How do you measure the ROI of an AI feature? {scenario}
Compare benefits (time saved, conversion, deflection, revenue) to total cost (tokens, infrastructure, engineering, evaluation, review). Define a baseline, run an A/B test, track task success and cost per outcome, and report payback period.

**Real-world:** Support bot deflects 30% of tickets at $0.10 each vs $5 human handling.

### Q: How do you handle hallucinations when they occur in a production AI system? {scenario}
Contain it quickly (feature flag, fallback, warning), log the case, find the root cause (retrieval, prompt, model), fix and add it to the regression set, add guardrails or verification, communicate to affected users and monitor.

### Q: How do you decide between using an LLM API vs self-hosting an open-source model? {scenario}
API for speed, best quality, low ops and low volume. Self-host for privacy/compliance, high steady volume, customization or latency control. Decide by data sensitivity, cost at scale, quality needs, team skills and vendor risk; start with APIs and move if justified.

### Q: How do you manage stakeholder expectations for AI projects? {scenario}
Be honest: show demos with real failure cases, define success metrics and acceptable error rates early, deliver in stages, report progress with evals, and explain that AI is probabilistic and needs ongoing tuning.

### Q: Describe your approach to debugging a poor-performing RAG system. {scenario}
Debug in stages: check whether the answer exists in the corpus, whether it was retrieved, whether it was ranked in the top-k, whether the context was used correctly by the LLM. Fix parsing, chunking, embeddings, hybrid search, reranking and prompts accordingly using a labeled test set.

### Q: How do you stay current with the rapidly evolving AI landscape? {scenario}
Follow papers, model release notes and engineering blogs, build small prototypes, run my own evals on new models, join communities, and focus on fundamentals so I can judge new tools.

**Real-world:** Reading arXiv summaries, provider changelogs and trying new models on my eval set.

### Q: How do you balance innovation with reliability in AI systems? {scenario}
Ship new capabilities behind flags and canaries, gate changes with evals, keep fallbacks and monitoring, and limit blast radius. Experiment in low-risk areas first and promote when metrics are stable.

### Q: Tell me about a challenging AI project you worked on. What was the problem? What approach did you take? What trade-offs did you make? What was the outcome? {scenario}
Use the STAR format: Situation (the business problem), Task (my role), Action (design choices, e.g., RAG vs fine-tuning, evals, trade-offs like latency vs quality), Result (measured impact such as accuracy, cost, adoption) and lessons learned. Include numbers and a failure you fixed.

### Q: How would you handle a situation where an AI model produces biased or harmful outputs in production? {scenario}
Immediately mitigate (disable or filter, rollback), investigate the pattern, add test cases and guardrails, review the data and prompts, retrain or adjust, notify stakeholders and run a post-mortem with monitoring improvements.

### Q: How do you approach cost optimization for an AI system that's exceeding budget? {scenario}
Analyze cost by feature, model and token usage; route simple tasks to smaller models, cache, shorten prompts, limit outputs, batch, and negotiate pricing or self-host if volume justifies it, validating quality after each change.

### Q: Describe a time when you had to choose between model accuracy and latency. How did you make the decision? {scenario}
Explain how I measured both on real data, what users needed (e.g., chat needs under 2 s), tried smaller models, caching and streaming, and chose the option meeting the SLA with acceptable quality, with a fallback to the higher-quality path when needed.

### Q: How would you handle a situation where your AI system's quality degrades over time? {scenario}
Set up monitoring and periodic evals on fresh samples, check for data drift, model/provider updates, prompt changes and knowledge staleness, pin model versions, refresh retrieval data, and retrain or update prompts when metrics fall.

### Q: How do you communicate AI limitations to non-technical stakeholders? {scenario}
Use plain language and examples: it predicts likely text, so it can be wrong; we reduce risk with sources, checks and human review; show measured accuracy and failure cases; and describe what it should and shouldn't be used for.

### Q: How would you approach building an AI feature with limited labeled data? {scenario}
Start with prompting and RAG, use few-shot examples, generate synthetic data and have experts review it, active learning to label the most informative items, transfer learning with LoRA, and collect production feedback to grow the dataset.

### Q: Describe your experience working with cross-functional teams on AI projects. {scenario}
Work with product, design, domain experts, data and security teams: align on goals and metrics, share eval results, involve experts in labeling and review, document decisions, and keep regular demos.

### Q: Where do you see AI engineering heading in the next 3-5 years? {scenario}
More agents and automation, smaller efficient and on-device models, stronger reasoning, multimodal and voice interfaces, standard protocols like MCP, evaluation and observability maturing, and stricter regulation, shifting the work toward systems, evals and safety.

### Q: Why are you interested in this AI engineering role? {scenario}
Connect my experience to the company's product: I enjoy shipping reliable AI systems end to end, the team works on problems I find meaningful, and I'm keen to grow in evaluation, agents and production scale. Be specific about the company and role.

### Q: Your PM wants to ship an AI feature with a 15% hallucination rate on edge cases. How do you communicate the risk? {scenario}
Present data: show failure examples and their impact, estimate the cost (support burden, legal risk, trust), and offer options: limit scope, add human review or verification, lower-risk rollout with a flag, set a target rate and monitoring plan. Let the decision-makers choose with clear risk.

### Q: A non-technical executive asks why your AI feature cannot be 100% accurate. How do you explain LLM limitations? {scenario}
Explain that LLMs predict likely words rather than look up facts, so some errors are unavoidable; we can reduce them with grounding, checks and review, but never to zero. Compare to a smart new employee who sometimes misremembers, so we add verification where mistakes are costly.

### Q: You need to choose between a complex agentic system that scores 15% better on benchmarks, or a simpler RAG pipeline that is easier to maintain. How do you decide? {scenario}
Choose the simpler RAG unless the agentic system's gain is meaningful for users: compare maintainability, cost, latency, failure modes and the value of 15% on the real metric (not benchmarks). Start simple, measure, and add complexity only where evals show it pays off.
