---
track: aiengineering
slug: llmops
title: LLMOps and Production AI
mono: LLMOps
prefix: LO
order: 8
summary: Serving, monitoring, cost control and reliability of LLM apps.
---
## Beginner

### Q: What is chunked prefill, and why does it improve tail latency under mixed traffic? {theory}
Chunked prefill splits a long prompt into smaller pieces interleaved with decode steps in the same batch. Long prefills no longer block ongoing generations, keeping inter-token latency (p99) stable under mixed traffic.

```mermaid
flowchart LR
  A[App] --> G[LLM gateway] --> P1[Provider A]
  G --> P2[Provider B fallback]
  G --> CA[(Semantic cache)]
  G --> OB[Tracing + cost metrics]
```

### Q: What is Prefill-Decode Disaggregation, and when does it pay off? {theory}
Prefill-decode disaggregation runs prefill and decode on separate GPU pools (transferring the KV cache between them) so each can be optimized and scaled independently. It pays off at high scale with long prompts and strict latency SLOs.

### Q: What is LLMOps, and how does it differ from traditional MLOps? {theory}
LLMOps adds prompt/version management, token cost control, hallucination and safety monitoring, LLM-specific evaluation (judges), retrieval and agent tracing, and API/provider management to classic MLOps (training pipelines, features, drift).

### Q: What is model quantization? {theory}
Quantization stores weights (and sometimes activations/KV) in fewer bits (INT8, INT4, FP8) to shrink memory and speed inference with small quality loss. A 70B model drops from 140 GB (FP16) to ~35 GB (INT4).

### Q: What is LLM observability? {theory}
LLM observability captures traces of every step (prompt, retrieval, tool calls, outputs, latency, tokens, cost) so you can debug and evaluate behavior. Tools: LangSmith, Langfuse, Arize, OpenTelemetry-based tracing.

### Q: What are guardrails for LLMs, and how do you implement them? {theory}
Guardrails are checks around the model: input filters (injection, PII, topic), output validators (schema, toxicity, policy, grounding) and action controls. Implement with rules, classifiers, LLM judges or libraries (NeMo Guardrails, Guardrails AI), and log violations.

### Q: What is CI/CD for AI applications, and how does it differ from traditional CI/CD? {theory}
CI/CD for AI also tests prompts, retrieval and model behavior: automated eval suites with golden sets gate every change to prompts, models or data; deploy with canaries and monitor quality, not just unit tests passing.

### Q: What is model versioning, and how do you handle model rollbacks? {theory}
Version model weights, configs, prompts and eval results together. Roll back by switching the traffic alias to the previous version (blue/green or canary), keeping the old version warm until the new one is proven.

### Q: What is the role of feature flags in AI deployments? {theory}
Feature flags enable gradual rollouts, kill switches, per-tenant model or prompt choices, and experiments without redeploying. They let you disable a risky AI feature instantly.

### Q: What is a gateway pattern for LLM API management? {theory}
An LLM gateway sits between apps and model providers to centralize auth, keys, routing, rate limits, caching, logging, guardrails, retries/failover and cost tracking (e.g., LiteLLM, Portkey).

### Q: When would you choose vLLM vs SGLang vs TensorRT-LLM? {theory}
vLLM: broad compatibility and strong throughput, easiest default. SGLang: best with shared prefixes, agents, structured outputs. TensorRT-LLM: maximum speed on NVIDIA when you can afford the engineering. Benchmark with your own workload.

### Q: What is semantic routing, and how do you implement it in a multi-model system? {theory}
Semantic routing uses embeddings or a small classifier to send each request to the best model, prompt or tool (cheap model for FAQs, strong model for reasoning). Implement with labeled examples, similarity thresholds and fallbacks, and monitor misroutes.

## Intermediate

### Q: How does Prompt Caching work? {theory}
Prompt caching stores the computed KV cache for a repeated prompt prefix (system prompt, documents, tool definitions), so later requests skip recomputing it. It cuts latency and cost (cached tokens are billed much lower). Keep static content at the start of the prompt and variable content at the end.

**Real-world:** A 20K-token policy document reused across 1,000 chat turns is processed once.

### Q: Prefill vs Decode {theory}
Prefill processes the whole prompt in parallel and builds the KV cache (determines time to first token). Decode generates tokens one at a time reading the cache (determines tokens/sec).

### Q: Why is prefill compute-bound and decode memory-bandwidth-bound? {theory}
Prefill does large matrix-matrix multiplications over many tokens, so GPU compute (FLOPs) is the limit. Decode handles one token per sequence but must read all model weights and KV cache from memory each step, so memory bandwidth is the limit.

### Q: Explain post-training quantization (PTQ) vs quantization-aware training (QAT). What breaks when you push weights to 2-4 bits? {theory}
PTQ quantizes a trained model using a small calibration set (GPTQ, AWQ) - fast and cheap. QAT simulates quantization during training so the model adapts - better quality at very low bits. At 2-4 bits outlier weights/activations, attention and sensitive layers degrade, so use mixed precision and per-group scales.

### Q: How do you implement content filtering for AI outputs? {theory}
Run moderation classifiers or APIs on outputs (toxicity, self-harm, hate, sexual), block or rewrite violations, apply policy per market/age, and keep a human review queue and metrics for false positives.

### Q: How do you implement A/B testing for LLM systems? {theory}
Split traffic between prompt/model variants, measure business and quality metrics (task success, thumbs, escalation rate, cost, latency), use enough sample size and guardrail metrics, and roll out gradually. LLM outputs are noisy, so use larger samples.

### Q: How do you implement rate limiting and throttling for LLM APIs? {theory}
Apply per-user and per-key limits on requests and tokens, use token buckets, queue with priorities, return 429 with Retry-After, and apply backpressure. Protect against bursts and abuse.

### Q: How do you handle model updates and migrations without downtime? {theory}
Use blue/green or canary deployments, shadow traffic comparisons, regression evals, backwards-compatible prompts and schemas, gradual traffic shifting and instant rollback.

### Q: How do you handle PII and sensitive data in LLM inputs and outputs? {theory}
Detect and redact PII before sending to providers (regex, NER, Presidio), use zero-retention agreements or private deployments, encrypt data, restrict access, mask logs, and apply consent/GDPR rules.

### Q: How does Token Streaming work? {theory}
The server streams tokens as they are produced (Server-Sent Events or WebSockets) so users see text immediately instead of waiting for the full response. It improves perceived latency though total time is unchanged.

### Q: How do you implement streaming responses for real-time AI applications? {theory}
Use SSE or WebSockets, enable stream=true in the API, forward chunks through the backend without buffering, handle disconnects and partial outputs, run output moderation on rolling windows, and render incrementally on the client.

### Q: How does vLLM work? {theory}
vLLM is a high-throughput inference engine using PagedAttention (KV cache in non-contiguous blocks, no fragmentation), continuous batching, prefix caching, tensor parallelism and quantization, exposing an OpenAI-compatible API.

### Q: How does SGLang work? {theory}
SGLang is a serving framework with RadixAttention (prefix cache shared as a radix tree), a fast scheduler and a structured-generation frontend language. It shines for workloads with shared prefixes, agents and constrained output.

### Q: How does TensorRT-LLM work? {theory}
TensorRT-LLM is NVIDIA's library that compiles models into optimized GPU engines (fused kernels, FP8/INT4, in-flight batching, paged KV cache) for maximum performance on NVIDIA hardware, at the cost of more complex build and deployment.

### Q: How does llama.cpp run LLMs on everyday hardware? {theory}
llama.cpp is a C/C++ runtime with GGUF quantized models running on CPUs, Apple Silicon and modest GPUs, using aggressive quantization, memory mapping and optimized kernels so LLMs run on laptops and phones.

### Q: Cloud vs on-device Model Deployment for AI applications. {theory}
Cloud: strongest models, easy scaling, but network latency, ongoing cost and data leaving the device. On-device: privacy, offline, zero per-call cost and low latency, but limited model size, battery and update complexity. Hybrid routes hard queries to the cloud.

### Q: How do you implement fallback strategies when the primary model is unavailable or rate-limited? {theory}
Maintain a priority list of models/providers, detect errors/429s, use circuit breakers, retry with backoff, switch to a secondary model with adapted prompts, and fall back to cached or simplified responses. Test failover regularly.

### Q: How do you manage secrets and API keys securely in LLM applications? {theory}
Store keys in a secrets manager (Vault, AWS Secrets Manager), never in code or prompts, rotate regularly, use scoped short-lived credentials, keep them server-side, and monitor usage for leaks.

## Scenarios and design

### Q: Explain the AI product lifecycle from ideation to production. {scenario}
Ideation and feasibility -> data and prototype with prompts -> evaluation set -> build with RAG/agents/fine-tuning -> safety and cost review -> staged rollout -> monitoring and feedback -> continuous improvement.

### Q: How do you serve LLMs in production? {scenario}
Use an inference engine (vLLM, TensorRT-LLM, SGLang) behind an API gateway with autoscaling, batching, streaming, caching, quantization, observability, rate limiting and fallbacks, or use a managed API.

### Q: How do you monitor LLM applications in production? {scenario}
Track latency (TTFT, tokens/s), throughput, errors, cost per request, token usage, quality scores (sampled LLM-judge/human), hallucination and safety flags, user feedback, drift in inputs, and retrieval metrics. Alert on SLO breaches.

### Q: How do you estimate the cost of running an AI-powered feature in production? {scenario}
Cost = (input tokens x price) + (output tokens x price) per request, multiplied by volume, plus retrieval, embeddings, hosting and evaluation. Model average and p95 token usage, cache hit rates and retries, and compare API vs self-hosted costs.

**Real-world:** 10K requests/day x 2,000 tokens x price per million gives monthly spend.

### Q: How do you optimize LLM inference costs in production? {scenario}
Route easy requests to smaller models, cache and use prompt caching, shorten prompts, limit output, quantize, batch, use speculative decoding, distill, and fine-tune smaller models. Measure quality while cutting.

### Q: How do you version and manage prompts in production? {scenario}
Store prompts in version control or a prompt registry with IDs, link them to eval results, deploy by version/alias, support rollback and A/B, and keep templates separate from code with change review.

### Q: What are the key SLAs and metrics for production AI systems (latency, throughput, availability)? {scenario}
Track p50/p95/p99 latency, TTFT, tokens per second, throughput, availability (e.g., 99.9%), error rate, quality and safety rates, cost per request, and queue time. Set SLOs per feature.

### Q: How do you implement structured output from LLMs reliably in production? {scenario}
Use provider structured-output/JSON-schema modes or constrained decoding, validate with Pydantic, retry with the error message, keep schemas simple, and monitor parse-failure rates.

### Q: How do you handle long contexts efficiently in production (context compression, prefix caching)? {scenario}
Prefix caching, prompt compression, retrieval of only relevant chunks, summarizing history, hierarchical processing, and models with efficient attention/GQA. Put static content first for cache hits.

### Q: Your LLM API has latency spikes during peak hours. How do you stabilize it? {scenario}
Add queueing and autoscaling, batching, caching, rate limits and priority tiers, provision for peak, use faster/smaller models for easy traffic, retry with jitter, and provider fallbacks.

### Q: Your LLM endpoint's p99 latency doubled after a deploy with no model change. How do you diagnose it? {scenario}
Compare traces before/after: check changes in prompt size, retrieved context, batch/concurrency settings, library or driver versions, cache hit rate, GPU memory, and queueing. Profile TTFT vs decode time, roll back and bisect.

### Q: Your LLM costs are too high in production. How do you reduce costs without degrading quality? {scenario}
Find the biggest cost drivers via token and per-feature reports, then route to cheaper models, cache, trim prompts and outputs, use prompt caching, distill or fine-tune a smaller model, and batch offline work. Verify quality with evals.

### Q: Your application is hitting LLM provider rate limits during peak hours. How do you handle it? {scenario}
Spread load across keys/regions, request higher limits, queue and smooth bursts, use retries with backoff, cache, reduce tokens, add secondary providers and prioritize critical traffic.

### Q: Your application depends on one LLM provider. How do you switch providers without downtime? {scenario}
Put an abstraction layer/gateway in front, keep prompts portable and tested per provider, maintain eval suites, dual-run in shadow mode, shift traffic gradually with flags, and keep rollback ready.

### Q: Your AI system handles 100 requests/sec but crashes at 5000. How do you scale for concurrent requests? {scenario}
Make services stateless, use async I/O and queues, autoscale inference with load-based metrics, use continuous batching, add caches, rate limits and backpressure, load test, and remove bottlenecks (DB, vector store, network).

### Q: A traffic spike brings down your AI system. How do you handle peak traffic? {scenario}
Autoscale, shed or queue low-priority load, rate limit, serve cached or degraded responses, pre-warm capacity, use circuit breakers, and run load tests and capacity plans for spikes.

### Q: One LLM provider outage took down your entire system. How do you eliminate single points of failure? {scenario}
Use multi-provider/multi-region failover, gateway routing with health checks, fallback models (including a self-hosted one), caching and graceful degradation, and run regular failover drills.

### Q: Your multi-LLM pipeline fails when one model in the chain breaks. How do you handle orchestration failure? {scenario}
Add per-step timeouts, retries, fallbacks and circuit breakers; validate intermediate outputs; use saga-style compensation, checkpoint progress and resume; and return partial results where possible.

### Q: Your AI pipeline has zero visibility into which step is failing. How do you add observability? {scenario}
Instrument each step with distributed tracing (spans for retrieval, rerank, LLM, tools), log inputs and outputs with redaction, record metrics and costs per step, and add dashboards and alerts.

### Q: You quantized your LLM, but accuracy dropped significantly. How do you minimize quantization loss? {scenario}
Use better quantization (AWQ/GPTQ with good calibration data), keep sensitive layers or outliers in higher precision (mixed precision), try 8-bit or FP8 instead of 4-bit, do QAT or a short fine-tune, and evaluate on your tasks.

### Q: One failing AI component can take down your entire platform. How do you design graceful degradation? {scenario}
Isolate components with bulkheads and timeouts, make non-critical features optional, use fallbacks (cached, rule-based, smaller model), circuit breakers, queue-based decoupling, and show clear degraded-mode messaging.
