---
track: aiengineering
slug: ai-safety
title: AI Safety, Ethics, and Responsible AI
mono: Safety
prefix: SF
order: 10
summary: Prompt injection, guardrails, privacy, fairness and red teaming.
---
## Beginner

### Q: What are hallucinations in LLMs, and how do you mitigate them? {theory}
Hallucinations are fluent but false or unsupported outputs. Mitigate with RAG grounding, citations, lower temperature, "say I don't know" instructions, verification steps (NLI, tool checks), structured outputs, fine-tuning on faithful data and human review for high-risk cases.

```mermaid
flowchart LR
  I[Input] --> IG[Input guardrails] --> M[Model] --> OG[Output guardrails] --> H{Risky?}
  H -->|yes| HU[Human review]
  H -->|no| O[Respond]
```

### Q: What is prompt injection, and what are the different types (direct, indirect)? {theory}
Direct injection: the user types instructions to override rules ("ignore previous instructions"). Indirect injection: malicious instructions hidden in content the model reads (web pages, emails, documents). Indirect is more dangerous for agents because the user never sees it.

### Q: What is AI alignment, and why is it important? {theory}
Alignment makes models pursue intended human goals and values (helpful, honest, harmless). It matters because capable models optimizing the wrong objective can cause harm; it's pursued with RLHF, Constitutional AI, red teaming and oversight.

### Q: What are the key data privacy considerations (GDPR, CCPA) when building AI applications? {theory}
Lawful basis and consent, data minimization, purpose limitation, user rights (access, deletion, opt-out), data residency, retention limits, vendor agreements (DPAs), security and DPIAs. Don't send personal data to providers without a lawful basis.

### Q: What is explainability in AI, and why does it matter? {theory}
Explainability gives understandable reasons for a model's output. It builds trust, supports debugging and compliance (e.g., explaining a loan denial) and helps detect bias.

### Q: What is the difference between interpretability and explainability? {theory}
Interpretability is understanding how the model works internally (mechanisms). Explainability is providing human-understandable reasons for specific outputs, which may be post-hoc approximations.

### Q: What is mechanistic interpretability, and why do AI labs invest in it? {theory}
Mechanistic interpretability reverse-engineers neural networks into understandable circuits and features. Labs invest because it could verify what a model is doing, detect deception or hidden goals and improve safety beyond black-box testing.

### Q: What are sparse autoencoders (SAEs), and how do they help us interpret LLMs? {theory}
SAEs learn a sparse, overcomplete dictionary from a model's internal activations so each learned feature corresponds to a human-interpretable concept (e.g., "Golden Gate Bridge"). They help find and steer features inside LLMs.

### Q: What are adversarial attacks on AI systems, and how do you defend against them? {theory}
Adversarial attacks use crafted inputs (perturbed images, adversarial suffixes, jailbreaks) to cause errors. Defend with adversarial training, input preprocessing, anomaly detection, ensembles, rate limits and red teaming.

### Q: What is data poisoning, and how can it affect AI models? {theory}
Data poisoning injects malicious or biased examples into training/fine-tuning/retrieval data to implant backdoors or degrade behavior. Defend with data provenance, filtering, anomaly detection, access controls and model testing for backdoors.

### Q: What is responsible AI, and what frameworks exist for implementing it? {theory}
Responsible AI means building AI that's fair, transparent, safe, private and accountable. Frameworks: NIST AI RMF, EU AI Act, OECD principles, ISO/IEC 42001, Microsoft/Google responsible AI standards.

### Q: What is the EU AI Act, and how does it affect AI engineering? {theory}
The EU AI Act classifies AI by risk: banned practices, high-risk systems (hiring, credit, health) with strict requirements (risk management, data governance, documentation, logging, human oversight), limited-risk transparency duties and general-purpose model obligations. Engineers must build documentation, logging, testing and oversight into systems.

### Q: What is model card documentation, and why is it important? {theory}
A model card documents a model's intended use, training data, performance, limitations, biases, safety tests and risks. It supports transparency, safe use and compliance.

### Q: What is differential privacy, and how can it be applied during model training? {theory}
Differential privacy adds calibrated noise (e.g., DP-SGD clips per-example gradients and adds noise) so no single person's data significantly changes the model, giving a measurable privacy guarantee (epsilon) at some accuracy cost.

### Q: What is federated learning, and how does it protect data privacy? {theory}
Federated learning trains models on devices or sites where data lives; only model updates are sent to a server and aggregated. Raw data never leaves, often combined with secure aggregation and differential privacy.

**Real-world:** Phone keyboards learn next-word suggestions without uploading your typing.

### Q: What is the NIST AI Risk Management Framework (AI RMF)? {theory}
NIST AI RMF is a voluntary US framework with four functions - Govern, Map, Measure, Manage - to identify and reduce AI risks across the lifecycle with trustworthy AI characteristics (valid, safe, secure, explainable, private, fair).

## Intermediate

### Q: How do you implement input and output guardrails for AI systems? {theory}
Input guardrails: validate length/format, detect injection, PII and off-topic requests. Output guardrails: check schema, toxicity, PII, grounding and policy before returning. Use rules plus classifiers and LLM judges, log blocks and tune false positives.

### Q: How do you detect and mitigate bias in AI systems? {theory}
Audit data and outputs across groups, use fairness metrics, counterfactual tests, rebalance or augment data, add debiasing in training or post-processing, set human review and monitor continuously.

### Q: How do you build trust with users in AI-powered applications? {theory}
Be transparent that it's AI, show sources and uncertainty, give users control and feedback, set honest limitations, provide consistent behavior, handle errors gracefully, and protect privacy.

### Q: How do you implement content safety filters for AI-generated content? {theory}
Run toxicity, hate, sexual, violence and self-harm classifiers (or moderation APIs) on prompts and outputs, apply policy thresholds, add human review for borderline, and monitor false positives and negatives.

### Q: How do you handle copyright and intellectual property concerns with AI-generated content? {theory}
Check training data licenses, avoid reproducing protected text/images (filters, similarity checks), offer indemnity or provenance when possible, give attribution, follow local law and have a takedown process. Get legal advice.

### Q: How do you implement audit trails and logging for AI decisions? {theory}
Log inputs, model/prompt version, outputs, retrieved sources, decisions, user and timestamps in immutable, access-controlled storage with retention rules and PII protection, so any decision can be reconstructed.

### Q: You removed PII, but users were re-identified from anonymized data. How do you prevent re-identification? {theory}
Anonymization alone is weak. Use k-anonymity, l-diversity, differential privacy, aggregation, remove quasi-identifiers (zip, birth date, gender combinations), limit access and test linkage attacks.

### Q: A pre-trained model from an open-source repo may contain a hidden backdoor. How do you detect it? {theory}
Prefer trusted sources and check hashes/signatures, use safe formats (safetensors, not pickle), scan for malicious code, test for backdoor triggers (neural cleanse, behavioral tests), run in a sandbox and evaluate behavior thoroughly.

### Q: Radiologists agree with AI 98% of the time, even when it is wrong. How do you prevent human over-reliance on AI? {theory}
Counter automation bias: show uncertainty and explanations, require independent human assessment before seeing AI output (sometimes), display AI errors in training, audit disagreements, calibrate trust and monitor human override rates.

## Scenarios and design

### Q: How do you handle misuse and abuse of AI systems in production? {scenario}
Rate limit and detect abuse patterns, use moderation, authenticate users, block known bad actors, monitor logs, have usage policies and enforcement, and provide reporting and incident handling.

### Q: How would you design an AI incident response plan? {design}
Define severity levels, roles and on-call, detection and triage, containment (kill switch, rollback), communication (users, regulators), root-cause analysis, fixes, regression tests and blameless post-mortems; rehearse with drills.

### Q: Your healthcare chatbot gives medical diagnoses it should not make. How do you add safety guardrails? {scenario}
Add scope restrictions (no diagnosis, give general information only), disclaimers, retrieval from vetted sources, red-flag symptom detection with escalation to emergency/clinician, refusal classifiers, clinical review and audit logs.

### Q: Your AI system is reproducing copyrighted material verbatim. How do you prevent this? {scenario}
Use output similarity/duplicate detectors against known works, reduce memorization (dedupe training data), instruct and filter against reproducing copyrighted text, limit long verbatim quoting, and keep takedown processes.

### Q: Your resume screening AI rejects more female candidates for engineering roles. How do you fix gender bias? {scenario}
Audit the training data and features for bias, remove gender-proxy features, rebalance or reweight, apply fairness constraints, anonymize resumes, evaluate by group, use human oversight and monitor continuously.

### Q: Your AI model passes bias checks by gender and race separately, but fails for intersectional groups. How do you handle it? {scenario}
Evaluate subgroups at intersections (e.g., Black women), ensure enough data per slice, use intersectional metrics and slice-based testing, augment data and mitigate for the worst-off groups.

### Q: Your AI denied a loan, and the customer demands a GDPR explanation. How do you provide one? {scenario}
Provide a meaningful explanation of the logic and main factors (SHAP/reason codes), human review rights, and a way to contest the decision (GDPR Article 22 and 15). Keep model decisions documented and explainable.

### Q: A user invokes the right to be forgotten, but their data is in your model weights. How do you comply? {scenario}
Delete the user's data from datasets, indexes and logs; for weights, retrain or fine-tune without it when feasible, use machine unlearning techniques, or architectures that avoid storing personal data in weights (RAG with deletable stores). Document the approach and consult legal.

### Q: The EU AI Act may classify your AI system as high-risk. How do you comply? {scenario}
Classify the system, implement risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy and robustness testing, conformity assessment and post-market monitoring.

### Q: Your differentially private model lost significant accuracy. How do you balance privacy and utility? {scenario}
Tune the privacy budget (epsilon), use more data, larger batches, better clipping, pre-train on public data then fine-tune with DP, and pick the privacy-utility point acceptable for the risk.

### Q: One malicious participant is poisoning your federated learning model. How do you defend against it? {scenario}
Use robust aggregation (median, trimmed mean, Krum), update clipping and anomaly detection, authenticate participants, reputation scores and secure aggregation with validation of updates.

### Q: Your AI hiring model uses proxy features for protected attributes. How do you eliminate proxy discrimination? {scenario}
Remove or test proxies (zip code, school), run correlation and fairness audits, use causal analysis, adversarial debiasing or constraints, and validate outcomes by group.

### Q: Your predictive model creates a feedback loop of biased outcomes. How do you break it? {scenario}
Break feedback loops by monitoring outcomes by group, using randomization/exploration, correcting for selection bias, retraining with counterfactual or independent data, and having human oversight and periodic audits.

### Q: Your AI generates fake news images. How do you implement watermarking for AI-generated content? {scenario}
Embed invisible watermarks (e.g., SynthID), attach C2PA provenance metadata, offer detection tools, label content and restrict harmful prompts. Watermarks can degrade, so combine methods.

### Q: Your AI denies a service, and the user has no way to challenge it. How do you design an appeals process? {scenario}
Provide clear notice of automated decisions, reason codes, human review channel with SLAs, a way to submit more information, logs of decisions and tracked appeal outcomes that feed model improvement.

### Q: An auditor asks why your AI rejected a request 6 months ago, and you have no logs. How do you build audit trails? {scenario}
Build immutable audit logs now, capturing model/prompt versions, inputs, outputs, features, decision and timestamps; keep them for the required retention period with access controls and privacy handling.

### Q: Your LLM's training data was deliberately poisoned by an adversary. How do you respond? {scenario}
Contain by stopping use, identify poisoned data via provenance and anomaly detection, remove it, retrain or fine-tune from clean checkpoints, add data validation, and disclose and monitor per policy.

### Q: Your AI mental health chatbot gave harmful advice to a user in crisis. How do you mitigate harm? {scenario}
Immediately pause or restrict, add crisis detection with safe responses (crisis resources and human escalation), no medical advice, clinician oversight, red team with vulnerable-user scenarios, review incidents and notify as required.

### Q: Your AI system caused incorrect critical decisions. How do you run a blameless post-mortem? {scenario}
Reconstruct a timeline using logs, focus on system and process causes not individuals, find contributing factors (data, prompts, controls), define action items with owners, add tests and monitoring, and share learnings.

### Q: Your content moderation flags normal cultural expressions as offensive in other markets. How do you adapt cross-culturally? {scenario}
Use region-specific policies and local-language reviewers, culturally diverse training and evaluation data, context-aware classification, configurable thresholds, appeals, and ongoing feedback from regional experts.

### Q: Your AI training produces massive carbon emissions. How do you reduce environmental impact? {scenario}
Use smaller or distilled models, efficient training (mixed precision, sparse), better data selection, reuse pre-trained models and fine-tune with LoRA, run in regions with clean energy, improve hardware utilization and report emissions.
