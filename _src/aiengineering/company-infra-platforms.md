---
track: aiengineering
slug: company-infra-platforms
title: Company-wise: AI Infrastructure and Platform Companies
mono: Infra Co
prefix: IP
order: 17
summary: Reported interview questions from Databricks, Groq, Together AI, Hugging Face, Scale AI, Perplexity.
---
## Intermediate

### Q: Given allowed IP ranges as CIDR blocks plus explicit deny ranges, implement is_allowed(ip) efficiently for millions of checks per second. {theory}
*Asked at: Databricks (Coding and Data Structures)*

Parse CIDRs into integer ranges, build a binary trie (longest prefix) or sorted interval list; deny rules take precedence by checking deny first. Use bit operations and a trie or interval tree for fast lookups.

### Q: A Structured Streaming job reads Kafka and writes to a Delta table. The cluster is killed mid-batch and restarts. Does the customer get duplicate rows? Explain at the level of the checkpoint and the transaction log. {theory}
*Asked at: Databricks (Coding and Data Structures)*

With checkpoints and Delta's transactional, idempotent writes (batch ID tracking) there are no duplicates: Spark replays the uncommitted batch using the Kafka offsets in the checkpoint, and Delta ignores a batch already committed for that stream. Exactly-once holds if the sink is idempotent/transactional.

### Q: When would you fine-tune instead of using RAG or prompt engineering, and if you do, LoRA or full fine-tuning? {theory}
*Asked at: Databricks (Fine-Tuning, Post-Training and Alignment)*

Use prompt engineering first, RAG for dynamic/private knowledge, and fine-tune for consistent style, format, latency/cost savings with smaller models, or specialized behavior. Prefer LoRA for speed and cost; use full fine-tuning when you have large data and need deep changes.

### Q: Our compiler statically schedules every instruction and every chip-to-chip transfer. What does that compiler need to know that an NVCC-style compiler does not, and what breaks when it's wrong? {theory}
*Asked at: Groq (Coding and Data Structures)*

The compiler must know exact timing: every operation latency, memory bank access, data movement and link latency, so it can schedule cycle by cycle with no dynamic hardware arbitration. If the model of timing is wrong, results stall or become wrong, since there is no runtime scheduler to hide errors.

### Q: Write the host-side runtime that feeds a deterministic accelerator across many chips. What is genuinely hard about it? {theory}
*Asked at: Groq (Coding and Data Structures)*

The runtime loads program binaries, synchronizes clocks across chips, streams inputs and outputs without breaking deterministic timing, and handles failures. The hard part is keeping host timing from perturbing a statically scheduled system, and error handling without dynamic fallbacks.

### Q: A model passes bit-exact against the functional simulator on one chip but produces wrong output at rack scale. How do you find it? {theory}
*Asked at: Groq (Coding and Data Structures)*

Compare intermediate tensors between single-chip and multi-chip runs layer by layer to find the first divergence, check partitioning/collectives, inter-chip data ordering, precision/accumulation order differences, link errors and synchronization or off-by-one issues in communication schedules.

### Q: An LPU has no HBM at all, just on-die SRAM. Redo the decode roofline argument for that machine and tell me what changes. {theory}
*Asked at: Groq (Inference, Serving and GPU Performance)*

On-die SRAM has far higher bandwidth than HBM and no off-chip weight reads, so decode is not as bandwidth-bound and batching is less necessary for utilization. The bottlenecks become SRAM capacity (many chips needed to hold weights), interconnect and compute.

### Q: On a GPU you batch to amortise weight reads. What is the batching calculus on an SRAM-only machine, and how should that change how we price? {theory}
*Asked at: Groq (Inference, Serving and GPU Performance)*

On GPUs batching amortizes weight reads; on an SRAM-only deterministic machine weights are always local, so batch size 1 can still run fast and latency is predictable. Pricing can favor low-latency premium service per token rather than throughput discounts, depending on utilization.

### Q: Determinism is the headline claim. What does it actually buy at p99, and why does it matter especially for agentic workloads? {theory}
*Asked at: Groq (Inference, Serving and GPU Performance)*

Determinism gives predictable latency (tiny p99-p50 gap) and reproducible performance. For agents with many sequential calls, tail latency compounds, so low variance makes multi-step tasks much faster and more predictable.

### Q: How would you serve a large mixture-of-experts model on a statically scheduled fabric when expert selection is data-dependent? {theory}
*Asked at: Groq (Inference, Serving and GPU Performance)*

Expert selection is dynamic, which conflicts with static schedules. Approaches: place all experts across chips with scheduled all-to-all over the fabric, pad to fixed capacity per expert, schedule for worst case, or route tokens through a fixed communication pattern with masked compute.

### Q: Explain speculative decoding. When does it help, when does it hurt, and why adapt the speculator to live traffic? {theory}
*Asked at: Together AI (Inference, Serving and GPU Performance)*

A draft model proposes tokens and the target verifies them in one pass. It helps when acceptance rate is high (predictable text, code) and latency-bound low-batch decoding; it hurts at large batch sizes where the GPU is compute-bound or acceptance is low. Adapting the speculator to live traffic keeps acceptance high.

### Q: Price a dedicated endpoint: estimate cost per million output tokens for a 70B model, and explain the throughput-latency trade. {theory}
*Asked at: Together AI (Inference, Serving and GPU Performance)*

Cost per million tokens = GPU cost per hour / (tokens per second x 3600) x 1,000,000. Example: 2 x H100 at $6/hr total produce ~2,000 tokens/s at batch -> $6 / 7.2M tokens = ~$0.83 per million. Higher batch raises throughput but increases per-request latency.

### Q: `transformers` famously repeats code: each model gets its own self-contained modeling file. Defend that decision, then critique it. {theory}
*Asked at: Hugging Face (Coding and Data Structures)*

Defending: self-contained files are easy to read, modify and hack, avoid abstraction that obscures the model, and prevent changes to one model breaking others. Critique: code duplication increases maintenance, bug fixes must be repeated and improves via modular tools ("modular transformers") solve this.

### Q: Why did Hugging Face create safetensors when pickle-based checkpoints already worked everywhere? {theory}
*Asked at: Hugging Face (Coding and Data Structures)*

Pickle can execute arbitrary code when loading, and safetensors stores tensors in a simple safe format with zero-copy, lazy loading and fast memory-mapping. It prevents malicious checkpoints and is faster and simpler.

### Q: A user loads a 2 TB dataset with `datasets` on a 64 GB RAM machine and it works. How? And when does it stop working? {theory}
*Asked at: Hugging Face (Coding and Data Structures)*

The datasets library uses Apache Arrow memory-mapped files so data is read from disk on demand rather than loaded into RAM, and supports streaming. It stops working when operations need the whole dataset in memory (global shuffles, expensive map without caching), or disk is too slow.

### Q: Compare BPE, WordPiece and Unigram tokenization. Why is `tokenizers` written in Rust, and what tokenizer bugs bite people in practice? {theory}
*Asked at: Hugging Face (LLM Internals and Architecture)*

BPE merges frequent pairs; WordPiece picks merges by likelihood and marks continuations; Unigram starts from a big vocabulary and prunes by probability, allowing multiple segmentations. Rust gives fast, parallel tokenization. Common bugs: whitespace/normalization differences, special tokens, truncation and mismatched tokenizers.

### Q: What problem do chat templates solve, and what goes wrong when they're ignored? {theory}
*Asked at: Hugging Face (LLM Internals and Architecture)*

Chat templates format messages (roles, special tokens) into the exact prompt format the model was trained on. If ignored, the model sees wrong formatting, producing degraded quality, role confusion and safety issues.

### Q: Build the task-lifecycle core of an annotation platform. Start simple; I'll add consensus of k annotators, then priority re-review, then annotator cooldowns. {theory}
*Asked at: Scale AI (Coding and Data Structures)*

Design a Task state machine (created, assigned, in_review, completed), assignments with annotator IDs, consensus via majority vote with k annotators, priority queue for re-review on disagreement, and cooldown tracking. Keep logic in a service with clear interfaces and tests per requirement.

### Q: Compare SFT, RLHF, DPO and RLVR for improving an instruction-tuned model. What data does each need, and when would you pick which? {theory}
*Asked at: Scale AI (Fine-Tuning, Post-Training and Alignment)*

SFT needs labeled demonstrations and teaches behaviors. RLHF needs preference comparisons plus a reward model and RL. DPO uses preference pairs directly (simpler). RLVR uses automatically verifiable rewards (math, code). Pick SFT first, DPO for style/safety preferences, RLVR for reasoning tasks with checkable answers.

### Q: We sell RL environments. Design one for “book a multi-city trip in a web travel app”, specify the reward, and tell me how you stop the policy hacking it. {theory}
*Asked at: Scale AI (Fine-Tuning, Post-Training and Alignment)*

Environment: simulated travel site with an API, state tracking and checkable goal (confirmations for all cities, constraints on dates and budget). Reward: success plus partial credit for constraints, penalties for invalid actions. Prevent hacking with hidden tests, randomization, state verification (not text claims) and adversarial reviews.

### Q: How would you benchmark an LLM agent's tool use, say, for enterprise workflows composing 10+ APIs? {theory}
*Asked at: Scale AI (Evaluation and Observability)*

Build realistic tasks composed of multiple API calls in a sandbox with mock services, check final state and intermediate calls, measure success rate, correct parameters, ordering and cost, test error handling and run multiple trials.

### Q: Implement beam search for an autoregressive model. When would an answer engine actually use it? {theory}
*Asked at: Perplexity (Coding and Data Structures)*

Beam search keeps the top B partial sequences by cumulative log-probability at each step and expands them. An answer engine rarely uses it for open-ended text (it is bland and costly) but may use it for structured outputs, translation or constrained generation.

### Q: Discuss reranker architecture choices: cross-encoder, ColBERT, LLM-based. {theory}
*Asked at: Perplexity (RAG and Retrieval)*

Cross-encoders score query-document pairs jointly (accurate, slow, no precomputation). ColBERT stores token vectors for late interaction (good accuracy, faster, bigger index). LLM-based rerankers use reasoning/listwise ranking (strongest but costliest and slower).

### Q: How would you evaluate answer quality for an answer engine, continuously and at scale, with both automated and human signals? {theory}
*Asked at: Perplexity (Evaluation and Observability)*

Define quality dimensions (accuracy, citation support, freshness, completeness), automatic checks (claim-citation entailment, LLM judges), human review on samples, user feedback signals, side-by-side comparisons, regression suites and dashboards.

## Experienced

### Q: Implement a thread-safe batching logger: many producer threads call log(msg); a background thread flushes batches of up to 100 messages every second or when full. {coding}
*Asked at: Databricks (Coding and Data Structures)*

Use a thread-safe queue; producers put messages; a background thread flushes when 100 messages accumulate or a 1-second timeout occurs, then writes the batch.

```python
import queue, threading, time
class BatchLogger:
    def __init__(self, sink):
        self.q, self.sink = queue.Queue(), sink
        threading.Thread(target=self.run, daemon=True).start()
    def log(self, m): self.q.put(m)
    def run(self):
        while True:
            batch, end = [], time.time() + 1
            while len(batch) < 100 and time.time() < end:
                try: batch.append(self.q.get(timeout=max(0, end - time.time())))
                except queue.Empty: break
            if batch: self.sink(batch)
```

### Q: Write the server-side handler for streaming token generation. Handle client disconnects correctly. {coding}
*Asked at: Together AI (Coding and Data Structures)*

Use async generators with streaming responses (SSE). Check for client disconnect on each write (e.g., request.is_disconnected()), cancel the generation task to free GPU resources, flush tokens as produced, and handle errors by sending an error event.

```python
async def stream(req):
    async def gen():
        task = engine.generate(req.prompt)
        try:
            async for tok in task:
                if await req.is_disconnected(): task.cancel(); break
                yield f"data: {tok}\n\n"
        finally: task.cancel()
    return StreamingResponse(gen(), media_type="text/event-stream")
```

### Q: Given annotation sessions as (start, end) timestamps, return the peak number of concurrent annotators and the intervals at peak load. {coding}
*Asked at: Scale AI (Coding and Data Structures)*

Sort start and end events, sweep through them tracking the count, and record the max and the intervals where it is reached. O(n log n).

```python
def peak(sessions):
    ev = sorted([(s, 1) for s, e in sessions] + [(e, -1) for s, e in sessions])
    cur = best = 0; res = []; start = None
    for t, d in ev:
        cur += d
        if cur > best: best, res, start = cur, [], t
        elif cur == best and start is None: start = t
    return best
```

### Q: Implement a client pool over multiple LLM providers with failover: providers fail, time out, or rate-limit, and callers should just get a completion. {coding}
*Asked at: Perplexity (Coding and Data Structures)*

Maintain a list of providers with health state, try the primary, on failure/timeouts/429 move to the next with backoff and circuit breakers, track latency and error rates, normalize request/response formats and return the first success.

```python
async def complete(req, providers):
    for p in providers:
        if p.open_circuit(): continue
        try: return await asyncio.wait_for(p.call(req), 20)
        except (Timeout, RateLimit, ServerError): p.record_failure()
    raise RuntimeError("all providers failed")
```

### Q: You need to embed millions of text chunks. The embedding service takes batches with a max batch size and a max total-token limit. Write the batcher and make it fast. {coding}
*Asked at: Perplexity (Coding and Data Structures)*

Sort/queue chunks, fill batches until either the max batch size or token limit is reached, send concurrently with limited parallelism, retry on failures, and keep order. Pre-tokenize to count tokens and bucket by length to reduce padding.

```python
def batches(chunks, max_n, max_tok):
    b, t = [], 0
    for c in chunks:
        n = count_tokens(c)
        if b and (len(b) >= max_n or t + n > max_tok): yield b; b, t = [], 0
        b.append(c); t += n
    if b: yield b
```

## Scenarios and design

### Q: You have a stream of billions of events and need the top-K most frequent keys with bounded memory. Exact is impossible: what do you do? {scenario}
*Asked at: Databricks (Coding and Data Structures)*

Use approximate heavy hitters: Count-Min Sketch or Space-Saving with a heap per partition, merge across partitions (sketches add), and use exact counting only for the candidate keys in a second pass if precision matters.

### Q: A Spark job joining a 2 TB fact table to a 50 GB dimension table has one straggler task running 100x longer than the rest. Diagnose and fix it. {scenario}
*Asked at: Databricks (Coding and Data Structures)*

A skewed join key. Confirm in the Spark UI (one task with huge shuffle read). Fix with broadcast join (50 GB may be too large, increase broadcast threshold), salting the hot key, adaptive query execution skew handling, or splitting hot keys.

### Q: Take a working GenAI agent prototype to production for an enterprise. What's your checklist between demo and launch? {scenario}
*Asked at: Databricks (Evaluation and Observability)*

Checklist: eval suite with golden data and thresholds, guardrails and PII handling, security and permissions, observability and tracing, cost and latency budgets, fallbacks and human escalation, versioning and rollback, load testing, and a staged rollout with feedback.

### Q: A customer insists on fine-tuning an open model on their support tickets because “we want our own model.” You think RAG solves it. What do you do? {scenario}
*Asked at: Databricks (Applied and Forward-Deployed Scenarios)*

Ask what they want to achieve: tone, domain knowledge, data control? Run a quick comparison: RAG baseline vs fine-tuned small model on their tickets with an eval set. Show results and costs, and recommend RAG (plus optional fine-tune for style) if it meets targets.

### Q: An agent you shipped four months ago runs on a base model being deprecated in 60 days. How do you swap the model without regressing quality, and what had to be in place beforehand? {scenario}
*Asked at: Databricks (Applied and Forward-Deployed Scenarios)*

You need an eval suite and golden dataset, prompt versioning and tracing in place beforehand. Then run the evals on candidate models, adjust prompts, compare cost/latency, shadow-test on production traffic, canary the rollout, and keep rollback.

### Q: Design the IR and pass pipeline for a compiler targeting a spatial dataflow accelerator. Where does the memory-residency decision live, and why? {design}
*Asked at: Groq (Coding and Data Structures)*

IR levels: graph IR (operators), tensor IR with tiling, then a spatial/schedule IR with placement and timing. Passes: fusion, tiling, memory allocation, scheduling and communication insertion. Memory residency belongs in the tensor/schedule IR because tiling and placement determine whether data stays in on-chip SRAM.

### Q: A 70B dense model at 8-bit weights, chips with ~230 MB of SRAM each. Walk me through the deployment and the unit economics. {scenario}
*Asked at: Groq (Inference, Serving and GPU Performance)*

70B at 8-bit = 70 GB; at ~230 MB per chip you need ~300+ chips just for weights (plus activations and KV). Economics: very high per-token speed and low latency, but high hardware count per model replica, so cost per token depends on utilization of that large replica.

### Q: We pair LPX decode accelerators with NVIDIA GPUs doing prefill and attention. Design the serving path across those two machines. {design}
*Asked at: Groq (AI System Design)*

GPUs handle prefill (compute-bound) and possibly attention with large memory, while the LPX handles decode matmuls (bandwidth-bound). Split by layer or phase; transfer KV/activations over a fast fabric, schedule requests across both, and keep batching and latency consistent.

### Q: A prospective customer runs their workload on H100s. Talk me through when you would tell them not to move. {scenario}
*Asked at: Groq (Applied and Forward-Deployed Scenarios)*

Say not to move if their workload is throughput/batch bound, relies on very large batch sizes or fine-tuning/training, needs the full CUDA ecosystem, has variable model needs, or if current latency is already acceptable and migration costs exceed savings.

### Q: Tell me about a performance optimisation you shipped. Give me the numbers, and tell me why I should believe them. {scenario}
*Asked at: Groq (Behavioral and Culture)*

Give a concrete before/after: profiling method, bottleneck found, change made, measured improvement (latency, throughput, cost) with benchmark conditions and confidence intervals, plus how you ensured correctness and no regressions.

### Q: Design the scheduler for a continuous-batching inference engine. {design}
*Asked at: Together AI (Inference, Serving and GPU Performance)*

Maintain waiting and running queues. At each step admit new requests when KV blocks and token budget allow, run one prefill (chunked) or decode step for the batch, remove finished sequences, preempt (swap/recompute) on memory pressure, and prioritize by arrival time or SLA.

### Q: A customer's distributed training job on your GPU cluster gets 55% scaling efficiency at 64 nodes. Debug it. {scenario}
*Asked at: Together AI (Fine-Tuning, Post-Training and Alignment)*

Check communication overhead (NCCL, network bandwidth, topology, InfiniBand config), straggler nodes, data loader bottlenecks, batch size too small per GPU, overlap of compute and communication, FSDP/ZeRO settings, and profile with Nsight/PyTorch profiler.

### Q: Design a serverless inference platform serving 100+ open models on a shared GPU fleet. {design}
*Asked at: Together AI (AI System Design)*

Model registry and loader, router keeping popular models warm, cold-start via fast weight loading from local NVMe/object storage, autoscaling on demand, multi-LoRA sharing, GPU packing, per-model quotas and metering, and eviction policies.

### Q: A customer wants to migrate from a proprietary frontier-model API to an open model. How do you run that engagement? {scenario}
*Asked at: Together AI (Applied and Forward-Deployed Scenarios)*

Assess quality with their prompts on candidate open models, pick one and quantize/fine-tune if needed, set up serving (dedicated endpoint), run shadow traffic and evals, migrate gradually with fallback, tune prompts and monitor cost/latency.

### Q: Walk me through what actually happens when someone calls AutoModelForCausalLM.from_pretrained(…, device_map=“auto”, torch_dtype=“auto”). {scenario}
*Asked at: Hugging Face (LLM Internals and Architecture)*

It resolves the config, downloads weights (safetensors shards), builds the model with empty/meta weights, uses accelerate to infer a device map across GPUs/CPU based on memory, loads the weights shard by shard with the dtype from the config, and dispatches layers to devices.

### Q: Fine-tune an 8B model on a single 24 GB GPU. Walk me through the memory maths and the exact stack you'd use. {scenario}
*Asked at: Hugging Face (Fine-Tuning, Post-Training and Alignment)*

8B in 4-bit QLoRA uses ~5-6 GB for weights, adapters and optimizer states are small, so activations plus gradient checkpointing fit in 24 GB. Stack: transformers + bitsandbytes + PEFT + TRL (SFTTrainer), gradient checkpointing, paged AdamW, bf16, and small batch with accumulation.

### Q: You're building a web-scale pretraining corpus (FineWeb-style). Walk me through the pipeline and how you decide whether each filter earns its place. {scenario}
*Asked at: Hugging Face (Fine-Tuning, Post-Training and Alignment)*

Pipeline: URL filtering, text extraction (trafilatura), language ID, quality heuristics, deduplication (MinHash), PII/toxic filtering, then quality classifiers. Each filter earns its place by ablations: train small models on filtered vs unfiltered data and compare benchmark scores.

### Q: Design the Hugging Face Hub: millions of git repos where individual files are tens to hundreds of GB. {design}
*Asked at: Hugging Face (AI System Design)*

Git-like model on top of LFS/object storage: deduplicate by content hashing (chunk-level dedupe like Xet), store large files in object storage with CDN, metadata and commits in a database, sparse/partial downloads, access control, and fast resumable transfers.

### Q: Design the serverless inference layer: any of thousands of Hub models can receive a request at any moment. {design}
*Asked at: Hugging Face (AI System Design)*

Maintain a catalog of models and a cluster that loads models on demand, use caching of popular models, queue requests during cold start, fast weight loading, autoscaling to zero, and multi-tenant isolation.

### Q: A community contributor opens a PR adding a new model architecture to `transformers`. You're the reviewing maintainer: what do you check, and how do you handle the interaction? {scenario}
*Asked at: Hugging Face (Behavioral and Culture)*

Check architecture correctness against the reference (numerical equivalence tests), code style and conventions, tests, documentation, license and weights availability, compatibility with the library API, and performance. Be welcoming, give specific feedback and guide first-time contributors.

### Q: Design an end-to-end pipeline producing RLHF preference data for a frontier lab: 100k prompt-response comparisons a week, with quality guarantees. {design}
*Asked at: Scale AI (AI System Design)*

Prompt sourcing and filtering, response generation from multiple models, annotator pools with training and qualification, comparison UI with guidelines, multiple annotations per item, gold questions, agreement monitoring, audits, reviewer escalation, data versioning and delivery with documentation.

### Q: Design a private LLM benchmark and leaderboard (SEAL-style). How do you keep it trustworthy as labs optimise against it? {design}
*Asked at: Scale AI (AI System Design)*

Keep test sets private and rotate them, limit query access, use contamination checks, independent rater panels, multiple metrics and confidence intervals, prevent overfitting with fresh sets, transparent methodology and audits.

### Q: Your annotators have no ground truth: the tasks are subjective preference judgments. How do you measure and improve label quality? {scenario}
*Asked at: Scale AI (Evaluation and Observability)*

Use multiple annotators per item and measure inter-annotator agreement (Krippendorff's alpha), calibrate with gold tasks, annotator performance tracking, clearer rubrics with examples, adjudication, and model-assisted checks for suspicious patterns.

### Q: An eval pipeline you own suddenly reports a 6-point drop for a customer's model between Tuesday and Wednesday. The model didn't change. Debug it. {scenario}
*Asked at: Scale AI (Evaluation and Observability)*

Check what changed: dataset version, eval code or prompt versions, judge model update, sampling randomness (seeds), infrastructure changes, data pipeline, API differences or contamination. Re-run on a pinned snapshot, compare per-example diffs, and fix the root cause.

### Q: Some annotators are pasting your tasks into ChatGPT and submitting the output. How do you detect and handle it? {scenario}
*Asked at: Scale AI (Safety, Security and Responsible AI)*

Detect with timing and typing patterns, text similarity to LLM outputs (stylometry, AI-text detectors), honeypot tasks, gold-question accuracy anomalies, copy-paste telemetry, and verify with follow-ups. Respond with warnings, removal, policy and tooling to block copy-paste.

### Q: An enterprise wants a document-Q&A assistant over 2M internal documents, pilot in four weeks, and their security team forbids data leaving their VPC. Scope and design it. {scenario}
*Asked at: Scale AI (Applied and Forward-Deployed Scenarios)*

Scope: VPC-only deployment, ACL-aware ingestion of 2M documents, hybrid retrieval and reranking, a self-hosted or VPC-hosted LLM, citations, evaluation on a golden set, pilot to one team in 4 weeks, monitoring and security review.

### Q: A robotics customer asks for 50,000 hours of manipulation demonstrations across 12 tasks and three embodiments. Design the collection pipeline, and tell me what makes one demonstration worth keeping. {scenario}
*Asked at: Scale AI (Applied and Forward-Deployed Scenarios)*

Pipeline: teleoperation setups per embodiment, task protocols, data capture (video, joint states, force), quality checks (success, smoothness, calibration), annotation and metadata, and selection. A good demonstration is successful, smooth, diverse and well-annotated, with consistent sensors and few corrections.

### Q: You're ingesting millions of web pages a day. Detect near-duplicates (same article, different boilerplate) efficiently. {scenario}
*Asked at: Perplexity (Coding and Data Structures)*

Use MinHash with LSH on shingles of the main text after boilerplate removal, or SimHash with Hamming distance, to find near-duplicates in sub-linear time; cluster candidates and keep one canonical page.

### Q: p95 time-to-first-token regressed from 1.2 s to 3 s after a release. Walk me through finding and fixing it. {scenario}
*Asked at: Perplexity (Inference, Serving and GPU Performance)*

Compare traces before and after the release: look at retrieval latency, prompt length, queue time, model version, cache hit rate, rate limits and GPU saturation. Bisect the change, then fix (revert, tune, parallelize, cache) and add a latency regression test.

### Q: You retrieved 50 candidate passages but the model's useful context budget is ~10. How do you choose, and how do you know your choices are good? {scenario}
*Asked at: Perplexity (RAG and Retrieval)*

Rerank, dedupe, ensure diversity, use passage-level relevance scoring and compress or extract relevant sentences. Measure with answer quality and citation accuracy on a labeled eval set, ablate k and compare.

### Q: Design an answer engine: a user types a question and gets a cited, streamed answer. Your end-to-end budget is 3 seconds to a complete short answer. {design}
*Asked at: Perplexity (AI System Design)*

Query understanding -> retrieval from search index (hybrid) -> fetch and extract top pages in parallel -> rerank and select passages -> LLM generation with citations, streamed -> citation verification. Meet 3 seconds with parallel steps, caching, streaming and fast models.

### Q: Design the retrieval pipeline pulling from 100B web pages with sub-second latency and freshness guarantees. {design}
*Asked at: Perplexity (AI System Design)*

Sharded inverted and vector indexes across many machines, tiered by quality and freshness, crawl pipeline with priority queues, incremental indexing, real-time indexing for fresh content, ANN retrieval plus lexical, caching, and a coordinator merging results quickly.

### Q: Design the ranking system combining BM25, dense retrieval and LLM reranking across multiple indexes. {design}
*Asked at: Perplexity (AI System Design)*

Retrieve candidates from BM25 and dense indexes per source, merge with reciprocal rank fusion, rerank with a cross-encoder and optionally LLM, then apply freshness and authority signals. Tune weights with labeled relevance data and online metrics.

### Q: Design Comet's hybrid browser architecture combining on-device privacy with cloud AI assistance. {design}
*Asked at: Perplexity (AI System Design)*

Browser runs local processing for privacy (page context, personal data stays on device), with user consent sends minimized context to cloud models, uses permission prompts for actions, local indexes for history, and secure sandboxing for agent actions.

### Q: How does an answer engine handle breaking news: a query about something that happened 20 minutes ago? {design}
*Asked at: Perplexity (AI System Design)*

Use real-time crawling and news feeds with immediate indexing, freshness-aware ranking, time filters, queries routed to recent sources, quick fetch of the live pages, citations with timestamps, and uncertainty when sources are sparse.

### Q: Design the citation-verification system to reduce hallucinations in generated answers. How do you ensure every claim is actually supported by its cited source? {design}
*Asked at: Perplexity (Safety, Security and Responsible AI)*

Extract claims, retrieve cited passages, check entailment with an NLI model or LLM judge, require quotes or span-level grounding, remove or rewrite unsupported claims, and track citation accuracy as a metric.

### Q: What makes a Perplexity answer great vs mediocre? Where does Perplexity lose to traditional search, and where does it win? You clearly use it: what's broken, and what would you ship to fix it? {scenario}
*Asked at: Perplexity (Behavioral and Culture)*

Great answers are accurate, directly responsive, well-cited, concise and fresh. Perplexity wins on synthesis and speed for informational queries; traditional search wins for navigation, shopping and exhaustive browsing. Give your product opinion: e.g., improve source transparency, follow-ups and trust signals.
