---
track: aiengineering
slug: ai-system-design
title: AI System Design
mono: Design
prefix: SD
order: 7
summary: End-to-end AI product architectures and trade-offs.
---
## Scenarios and design

### Q: Design a Real-Time Voice AI Agent {design}
Pipeline: client audio (WebRTC) -> VAD and turn detection -> streaming ASR -> LLM (streaming, tools) -> sentence chunking -> streaming TTS -> audio back. Target under ~800 ms end-to-end. Add barge-in handling, filler phrases for tool calls, memory/RAG, telephony (SIP) and observability.

**Real-world:** Latency budget example: ASR 200 ms, LLM first token 300 ms, TTS first audio 150 ms, network 100 ms.

```mermaid
flowchart LR
  U[User] --> G[Gateway: auth, rate limit] --> R[Router] --> I[Inference fleet]
  I --> ST[Stream tokens] --> U
  R --> C[(Cache)]
  I --> M[Monitoring + evals]
```

### Q: Design ChatGPT: Training to Serving (End to End) {design}
Training: data collection and cleaning -> pre-training -> SFT -> RLHF/DPO -> evals. Serving: API gateway/auth -> safety filters -> router -> inference cluster (vLLM-like, continuous batching, KV cache, tensor parallelism) -> streaming -> logging/feedback. Plus conversation store, rate limits, monitoring and rollout canaries.

### Q: Design a RAG System (Chat with Your Documents) {design}
Ingest (parse, chunk, embed, index in vector DB + BM25) -> query rewrite -> hybrid retrieval -> rerank -> prompt with citations -> LLM -> answer with sources. Add caching, access control, evaluation and feedback loops.

### Q: Design an enterprise RAG assistant over 10M documents with per-user permissions. {design}
Connectors with incremental sync, ACL metadata stored per chunk, sharded hybrid index, query-time permission filters, reranker, citations, per-tenant isolation, audit logs, freshness updates, and an eval set. Never rely on the LLM to enforce permissions.

### Q: Design Memory for a Personal AI Assistant {design}
Memory layers: short-term (recent turns), long-term facts (extracted and stored in a DB/vector store with timestamps), episodic summaries. Write path: extract and dedupe facts; read path: retrieve relevant memories into context. Include user controls to view/edit/delete, conflict handling and privacy.

### Q: Design a Deep Research Agent {design}
Planner decomposes the question, parallel researcher agents search and read sources, notes are saved to a scratch store, a synthesizer writes a cited report and a verifier checks claims. Add budgets, source quality scoring, and loop limits.

### Q: Design a Multi-Agent Customer Support System {design}
Router/triage agent classifies intent, specialist agents (billing, tech, orders) use tools and RAG, a supervisor handles handoffs, escalation to a human with full context on low confidence or sentiment, plus guardrails, analytics and QA evals.

### Q: Design an On-Device AI Assistant {design}
Use a small quantized model (SLM) via NPU/GPU runtime, local retrieval on device data, privacy by design, a cloud fallback for hard queries, memory and battery limits, model updates over the air, and fast wake/response.

### Q: Design a Multimodal Search System (Text, Image, Video) {design}
Index each modality with multimodal embeddings (CLIP-style), extract frames/captions/transcripts for video, store in a vector DB with metadata, support hybrid text+vector search, rerank, and return thumbnails/timestamps. Add ingestion pipelines and caching.

### Q: Design an LLM Inference Platform (vLLM-as-a-Service) {design}
API gateway -> scheduler with continuous batching and priority queues -> GPU workers running vLLM-like engines (paged attention, tensor parallel) -> autoscaling on queue depth -> model registry, multi-LoRA serving, prefix caching, metrics (TTFT, tokens/s), billing and quotas.

### Q: Design an LLM Evaluation Platform {design}
Datasets and golden sets, run orchestration over models/prompts, metrics (automatic, LLM judge, human), result store with versioning, dashboards, regression gates in CI, and online feedback integration.

### Q: Design a Text-to-Image Generation Service (Midjourney-like) {design}
Prompt safety filter -> text encoder -> diffusion model on a GPU queue -> upscaler -> NSFW/copyright filter -> storage/CDN. Add job queue, priority tiers, caching, rate limits, watermarking, and cost-aware autoscaling.

### Q: Design a Music Generation Service (Suno-like) {design}
Lyrics/prompt understanding -> music token or diffusion model generating audio in segments -> vocoder/codec decode -> mastering -> moderation and copyright checks -> delivery. Asynchronous job queue, GPU pools, previews, and content provenance.

### Q: Design an AI Coding Agent. {design}
Agent loop with repo tools (search, read, edit, run tests, git), sandboxed execution, planning, context compaction, test-driven verification, permission prompts, PR creation, and evals on real issues. The harness quality is as important as the model.

### Q: Design a code generation and review system. {design}
Generate code with repo context (RAG over codebase), run linters/tests in a sandbox, review with an LLM for bugs/security/style, post inline comments on PRs, and measure acceptance rate and false positives. Humans approve merges.

### Q: Design a content moderation system using AI. {design}
Multi-stage: fast rules and classifiers for obvious cases, LLM for nuanced cases, policy taxonomy, human review queue for borderline, appeals, regional policy configs, logging and feedback to retrain, and metrics for precision/recall by category.

### Q: Design a real-time AI recommendation system. {design}
Event stream (clicks) -> feature store -> candidate generation (embeddings/ANN) -> ranking model -> re-rank with business rules and LLM explanations -> serve under 100 ms. Online learning, A/B testing and cold-start handling.

### Q: Design an AI-powered email assistant. {design}
Connect to mail (OAuth), classify and prioritize, retrieve context from threads and calendar, draft replies in the user's style, show drafts for approval before sending, with privacy controls and no auto-send for risky actions.

### Q: Design a medical diagnosis assistant using AI. {design}
Decision support only: retrieve guidelines (RAG over trusted sources), structured patient inputs, LLM summarization with citations and uncertainty, clinician-in-the-loop, strict safety rules, audit logging, privacy compliance (HIPAA/GDPR) and regulatory validation.

### Q: Design a fraud detection system powered by LLMs. {design}
Combine rules and ML models for scoring with LLMs for investigating cases and summarizing evidence, graph features across accounts, real-time scoring path with tight latency, analyst review queue, feedback loop and strong audit trails.

### Q: Design an AI-powered data extraction pipeline from unstructured documents. {design}
Ingest documents -> OCR/layout parsing -> classify type -> LLM extraction with JSON schema -> validation rules and confidence scores -> human review for low confidence -> output to systems. Track accuracy per field.

### Q: Design a Text-to-SQL system over a data warehouse with thousands of tables. {design}
Schema retrieval (embed tables/columns and descriptions, retrieve relevant subset), include sample values and join hints, generate SQL, validate and dry-run on a read-only replica, self-correct on errors, return results with the SQL shown, and cache successful queries.

### Q: Design a personalized learning assistant. {design}
Build a learner profile and knowledge graph, retrieve curriculum content, generate adaptive explanations and exercises, assess mastery, schedule spaced repetition, and keep guardrails for correctness and age appropriateness.

### Q: Design an AI system for automated code migration. {design}
Parse code into an AST/dependency graph, plan the migration, apply transformations (rules or LLM) in small batches, compile and run tests after each batch, auto-fix failures, open PRs per module and track progress dashboards.

### Q: Design an AI-powered legal document review system. {design}
Ingest contracts, extract clauses, compare to playbook/policies with RAG, highlight risks with citations to the exact text, produce redlines for lawyer review, maintain privilege and confidentiality, audit trail, and never present output as final legal advice.

### Q: Design a conversational AI system with memory across sessions. {design}
Store conversation turns and extracted facts per user in a database, retrieve relevant memories at session start, summarize old sessions, handle consent, deletion and conflicts, and keep the prompt within budget.

### Q: How do you design for latency vs quality trade-offs in AI systems? {design}
Route easy tasks to small/fast models and hard ones to larger models, stream output, cache, limit reasoning effort, use speculative decoding and parallel calls. Define SLOs per feature: chat needs fast TTFT, batch analysis can wait.

### Q: How do you implement caching strategies for LLM applications? {design}
Layers: exact-match cache, semantic cache (embedding similarity with threshold), prompt prefix caching, retrieval/result caches, tool result caches. Set TTLs, version keys by model/prompt, and avoid caching personalized or sensitive answers.

### Q: How do you design rate limiting and cost management for AI APIs? {design}
Per-user/org quotas in tokens (not just requests), token-bucket limiters, budget alerts and hard caps, model tiering, usage attribution by team, dashboards and anomaly alerts for runaway loops.

### Q: How do you handle failover and fallback strategies for AI systems? {design}
Retry with backoff, circuit breakers, secondary provider/model failover, cached or rule-based fallbacks, queue and retry later for non-urgent work, health checks, and tested runbooks. Normalize prompts across providers.

### Q: How do you design an AI system for high availability and fault tolerance? {design}
Redundant providers/regions, stateless services, multi-AZ deployments, queues for buffering, timeouts and circuit breakers, health-based routing, replicated stores, chaos testing and clear SLOs.

### Q: How do you design an AI system that gracefully degrades when the model is unavailable? {design}
Degrade in steps: smaller model, cached answers, retrieval-only results (show documents without generation), rule-based flows, then a clear message with a human fallback. Core workflows must work without the LLM.

### Q: What are the key considerations for multi-region deployment of AI systems? {design}
Data residency and regulations, latency to users, regional GPU capacity, replicated vector indexes and configs, model version consistency, failover routing, cost, and per-region compliance (GDPR) and logging.

### Q: Design an AI-powered search engine for an e-commerce platform. {design}
Query understanding (LLM rewrite, spelling, intent), hybrid retrieval (BM25 + vectors) over product catalog, filters and facets, learning-to-rank with clicks and purchases, personalization, conversational shopping assistant, and A/B testing on conversion.

### Q: Design an AI gateway/proxy for managing LLM access across an organization. {design}
Central gateway: auth/SSO, per-team keys and quotas, model routing, prompt and response logging with PII redaction, caching, guardrails, cost attribution, provider failover, and policy enforcement.

### Q: How do you design a RAG system that handles conflicting information across sources? {design}
Add source metadata (authority, date), detect contradictions via comparison, rank by trust/recency, have the LLM present both sides with citations, and flag for human resolution when unresolved.

### Q: How do you approach capacity planning for an AI system? {design}
Estimate request rate, tokens per request, target latency, GPU throughput (tokens/s per GPU), peak-to-average ratio and KV cache memory, then compute GPUs needed with headroom (30-50%), plus cost and growth. Load test to validate.

### Q: Design a multi-tenant AI chatbot platform where each business gets a custom chatbot. {design}
Per-tenant knowledge bases (namespaces with isolation), configurable prompts and branding, shared inference with per-tenant quotas, tenant-aware auth, usage billing, and isolation tests to prevent data leakage.

### Q: Design an AI meeting summarizer system for thousands of meetings daily. {design}
Audio -> diarized transcription -> chunk by topic -> LLM summaries, action items and decisions -> store and push to tools. Queue-based async processing, batching, cost control with smaller models, and privacy/consent handling.

### Q: Design an AI notification system that prioritizes instead of broadcasting. {design}
Score each notification by urgency, relevance and user context with a model, group/digest low priority, respect quiet hours and preferences, learn from engagement, and cap daily volume. Always allow critical alerts.

### Q: Design an AI-powered anomaly detection system for cloud infrastructure. {design}
Collect logs/metrics/traces, detect anomalies with statistical/ML baselines, correlate across services, use an LLM to summarize likely root cause and suggest runbooks, dedupe alerts, and feed human feedback back.

### Q: Design an AI-powered document processing pipeline for financial institutions. {design}
Secure ingestion, OCR/layout parsing, classification, field extraction with validation rules, reconciliation against systems of record, compliance checks, human review queues, immutable audit logs and encryption.

### Q: Design an AI dynamic pricing engine. {design}
Features: demand, inventory, competitor prices, time and events. Model predicts demand elasticity and optimizes price within business constraints and guardrails (min/max, fairness). Run experiments and monitor, with LLMs only for explanation/analysis.

### Q: Design an AI resume screening system that handles 100K applications per week. {design}
Parse resumes, extract structured skills, match against job criteria using embeddings plus rules, LLM-generated explanations, human review of borderline and rejected cases, bias audits, no protected attributes, and compliance logging. Batch queue handles ~100K/week easily.

### Q: Design an AI voice assistant architecture. {design}
Wake word/VAD -> streaming ASR -> NLU/LLM with tools and memory -> TTS, with device and cloud components, low latency, barge-in, personalization, privacy controls and fallback skills.

### Q: Design a multi-agent workflow system where agents collaborate on complex tasks. {design}
Orchestrator or graph defines roles, shared state/memory, message passing, task queue, conflict resolution, verification agent, budgets, tracing, and human approval gates.

### Q: Design a real-time AI transcription system for concurrent audio streams. {design}
Audio ingest via WebSocket/WebRTC, chunking with VAD, GPU streaming ASR servers batching many streams, partial and final transcripts, load balancing with sticky sessions, autoscaling and backpressure handling.

