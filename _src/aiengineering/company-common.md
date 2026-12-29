---
track: aiengineering
slug: company-common
title: Company-wise: Common Questions
mono: Common
prefix: CM
order: 20
summary: 119 questions that many companies ask, tagged with where they were reported.
---
## Beginner

### Q: What is the KV cache, and what are its memory implications at scale? Derive the formula. {theory}
*Asked at: OpenAI, xAI, Mistral AI, Amazon, Apple, NVIDIA, Together AI, Character.AI*

The KV cache stores each layer's keys and values for past tokens so decode computes only the new token. Size per sequence = 2 x layers x kv_heads x head_dim x seq_len x bytes. Example: Llama-3 70B (80 layers, 8 KV heads, 128 dim, FP16) is ~0.33 MB per token, so 8K tokens is ~2.6 GB per request; it often exceeds weights at high concurrency.

### Q: What is Multi-head Latent Attention (MLA) and why did DeepSeek introduce it? {theory}
*Asked at: DeepSeek, Moonshot AI*

MLA compresses keys and values into a low-rank latent vector per token and re-expands them at attention time (absorbing the up-projection into the query/output matrices). It cuts KV cache by roughly 5-10x versus MHA while keeping quality close to MHA; DeepSeek introduced it to make long-context serving cheap.

### Q: What is continuous (in-flight) batching and why did it replace static batching? {theory}
*Asked at: Anthropic, xAI, Mistral AI, NVIDIA, Together AI*

Static batching waits for the whole batch and wastes slots on finished sequences. Continuous batching schedules at the iteration level: finished sequences leave and new ones join every step, so the GPU stays full and throughput rises 2-20x with lower queueing latency.

### Q: What is speculative decoding? Why is output quality preserved, and when does it not help? {theory}
*Asked at: NVIDIA, Together AI*

A small draft model proposes several tokens; the target verifies them in one forward pass and accepts the longest prefix using rejection sampling that preserves the target distribution exactly. It gives 2-3x lower latency when acceptance is high and batch is small; it does not help at large batch sizes, with poor drafts or high-entropy sampling.

### Q: What is a reranker, when should you use one, and what does a cross-encoder cost you? {theory}
*Asked at: Cohere, Microsoft, Perplexity*

A reranker rescores the top 50-100 candidates with a model that reads query and document together (cross-encoder), giving large precision gains. Cost: extra latency (tens to hundreds of ms) and compute that scales with candidate count; no precomputation is possible.

### Q: What is distillation, and how do you build a strong small model from a large one? {theory}
*Asked at: Alibaba*

Distillation trains a small student to imitate a larger teacher via soft logits (KL loss) or teacher-generated data (including reasoning traces). Build strong small models with high-quality diverse synthetic data, filtering by quality or verification, multi-stage training and evals against the teacher.

### Q: What is the difference between jailbreaking and adversarial prompting? {theory}
Jailbreaking aims to bypass the model's safety training to produce prohibited content (role-play, encoding tricks). Adversarial prompting is broader: any crafted input that causes failures, including prompt injection, confusion, data extraction or robustness failures.

## Intermediate

### Q: What are Multi-Query Attention (MQA) and Grouped-Query Attention (GQA), and what do they trade away? {theory}
*Asked at: Meta, Mistral AI*

MQA shares one K/V head across all query heads; GQA shares K/V among groups of query heads. Both shrink the KV cache and decode bandwidth by the group factor. The trade is a small quality loss (MQA more than GQA) and reduced capacity for head-specific attention patterns.

### Q: Explain FlashAttention. It does not reduce FLOPs, so why is it faster? {theory}
*Asked at: Together AI*

FlashAttention computes exact attention in tiles that stay in on-chip SRAM, using an online softmax so the NxN score matrix is never written to HBM. FLOPs stay the same, but attention is memory-bound, so cutting HBM reads/writes gives 2-4x speedups and O(N) memory.

### Q: How does Byte Pair Encoding work, and what are its failure modes (numbers, code, non-Latin scripts)? {theory}
*Asked at: Alibaba, Sarvam AI, Hugging Face*

BPE starts from bytes/characters and repeatedly merges the most frequent adjacent pair into a new token until the vocabulary is full; encoding applies the merges in order. Failure modes: numbers split inconsistently (hurts arithmetic), code whitespace, rare scripts exploding into many tokens (higher cost and worse quality), and glitch tokens never seen in training.

### Q: What is positional encoding in transformers, and how has it evolved (sinusoidal → learned → RoPE → ALiBi)? {theory}
Attention is permutation-invariant, so position must be injected. Sinusoidal: fixed absolute. Learned: trainable absolute (limited to trained length). RoPE: rotates Q/K by position-dependent angles so dot products depend on relative distance. ALiBi: adds a linear distance penalty to attention scores, extrapolating well.

### Q: What do the Chinchilla scaling laws say, and how do they differ from earlier scaling intuitions? {theory}
*Asked at: Anthropic*

Chinchilla found that for a fixed compute budget, model size and training tokens should scale roughly equally (~20 tokens per parameter), so earlier models like GPT-3 were undertrained. Today labs often overtrain smaller models far beyond that to lower inference cost.

### Q: What is a mixture-of-experts architecture and how does it scale capacity without scaling FLOPs? {theory}
*Asked at: Mistral AI, Cohere, DeepSeek, Moonshot AI, Zhipu AI, Alibaba*

MoE replaces the MLP with many expert MLPs and a router that sends each token to the top-k experts. Total parameters (capacity) grow with expert count, but active parameters and FLOPs per token stay near the dense cost. Costs: memory for all experts, load balancing, and all-to-all communication.

### Q: Why is LayerNorm placed pre-block in modern transformers, and what is RMSNorm? {theory}
Pre-LN normalizes inputs of each sublayer, keeping the residual path clean so gradients flow and deep models train stably without warmup tricks. RMSNorm drops mean-centering and only divides by the root-mean-square times a learned scale, which is cheaper and works equally well.

### Q: Explain SwiGLU and why gated activations replaced ReLU/GELU in modern LLM MLP blocks. {theory}
*Asked at: Meta*

SwiGLU computes (Swish(xW1) * xV) W2: a gate multiplies a linear branch. The gating gives richer, input-dependent feature selection and consistently lower loss than ReLU/GELU at equal compute (the hidden size is reduced to ~8/3 d to match parameters).

### Q: How does PagedAttention work, and what problem of KV-cache fragmentation does it solve? {theory}
*Asked at: NVIDIA, Together AI*

PagedAttention stores the KV cache in fixed-size blocks (like OS pages) with a per-sequence block table instead of one contiguous buffer. This removes fragmentation and over-reservation (waste drops from 60-80% to under 4%), enables sharing prefixes via copy-on-write, and allows bigger batches.

### Q: Explain prefix caching / prompt caching. When should you use it, and what invalidates a cached prefix? {theory}
*Asked at: Moonshot AI, Character.AI*

Prefix caching reuses the KV cache of an identical leading portion of the prompt across requests, skipping prefill (lower cost and TTFT). Use it for long system prompts, few-shot examples, documents and multi-turn chats. Any change to a token in the prefix, tool list or ordering invalidates everything after it; so put static content first.

### Q: Compare FP16, BF16, FP8, INT8, INT4 and FP4 for serving. What breaks at each step down? {theory}
*Asked at: Mistral AI, Apple, NVIDIA, Together AI, Character.AI*

FP16/BF16: baseline (BF16 has more range). FP8: ~2x memory and speed with minor loss, needs scaling. INT8: weights/activations need outlier handling (SmoothQuant). INT4: weight-only (AWQ/GPTQ) works well; accuracy drops on reasoning and long contexts. FP4: hardware-supported on newest GPUs but needs fine-grained scaling and calibration.

### Q: Compare tensor, pipeline, data, sequence and expert parallelism. When do you combine them? {theory}
*Asked at: Google DeepMind, Meta, Amazon, NVIDIA*

Tensor parallelism splits matrices across GPUs (needs fast NVLink, inside a node). Pipeline parallelism splits layers into stages (low communication, bubbles). Data parallelism replicates the model across batches. Sequence/context parallelism splits long sequences. Expert parallelism places experts on different GPUs. Combine TP within node, PP/EP across nodes, DP on top.

### Q: How would you cut LLM serving cost by 10x? Enumerate every lever and rank them. {theory}
*Asked at: Microsoft, Amazon, NVIDIA, Cursor*

Levers ranked by typical impact: route to smaller models; quantize (FP8/INT4); prompt/prefix caching and response caching; continuous batching with good utilization; shorter prompts and outputs; speculative decoding; distillation; batch APIs for offline work; autoscaling and spot GPUs; better hardware choice.

### Q: Explain disaggregated prefill/decode serving and when it pays for itself. {theory}
*Asked at: Moonshot AI, Groq*

Disaggregation runs prefill and decode on separate GPU pools and transfers the KV cache between them. Each pool is tuned (compute-optimized vs bandwidth-optimized, different parallelism and batch sizes), removing interference. It pays off at large scale with long prompts and strict TTFT/TPOT SLOs; the KV transfer cost needs fast interconnect.

### Q: What chunking strategy would you use for a large technical documentation corpus, and why? {theory}
*Asked at: Glean*

Split by document structure (headings, code blocks, tables), keep chunks about 300-800 tokens with small overlap, prepend breadcrumb context (title, section path, version), keep code with its explanation, and store metadata for filtering. Evaluate chunk size with recall@k on real questions.

### Q: How do you choose between a sparse retriever (BM25) and a dense retriever? When do you need both? {theory}
*Asked at: Microsoft, Perplexity, Glean*

BM25 is great for exact terms, IDs, rare names and code; dense retrieval captures meaning and paraphrase. Use both (hybrid with reciprocal rank fusion) when queries mix keywords and semantics, which is most production search.

### Q: How would you evaluate the quality of a RAG pipeline: retrieval and generation separately? {theory}
*Asked at: Cohere*

Evaluate retrieval separately (recall@k, MRR, nDCG against labeled relevant chunks) and generation separately (faithfulness to context, answer relevance, correctness, citation accuracy) using LLM judges plus human spot checks. Then end-to-end task success.

### Q: What is HyDE (hypothetical document embeddings) and when does it outperform standard dense retrieval? {theory}
HyDE asks an LLM to write a hypothetical answer and embeds that instead of the short query, bridging the query-document style gap. It helps for short or vague queries and zero-shot domains; it hurts when the LLM hallucinates misleading content or latency is tight.

### Q: How does agentic RAG differ from standard RAG, and when is the extra complexity justified? {theory}
Agentic RAG lets an LLM plan: decompose questions, choose sources/tools, retrieve iteratively, check sufficiency and re-query. It is justified for multi-hop questions, multiple data sources, and ambiguous queries, but adds latency, cost and failure modes versus a single retrieve-and-answer pass.

### Q: How do you handle tables, figures and multi-column PDFs in a retrieval pipeline? {theory}
Use layout-aware parsing (OCR, table detectors), extract tables as structured text (markdown/CSV with captions), describe figures with a vision model, handle columns in reading order, keep tables whole in a chunk, and store page and bbox for citations.

### Q: How do you keep an index fresh when the underlying corpus changes continuously? {theory}
*Asked at: Perplexity, Cursor*

Use change data capture or webhooks to detect updates, re-chunk and re-embed only changed documents, upsert and delete by document ID, version embeddings, process via queues, monitor index lag, and run periodic reconciliation.

### Q: How do you attribute every claim in a generated answer to a specific retrieved span? {theory}
*Asked at: Perplexity, Harvey, Abridge*

Retrieve spans with IDs, ask the model to emit citations next to each claim, then verify each claim with an NLI/LLM check against the cited span, remove unsupported claims and show highlighted source spans. Track the unsupported-claim rate.

### Q: Explain the ReAct pattern and what it solves over chain-of-thought alone. {theory}
ReAct interleaves reasoning ("Thought") with tool calls ("Action") and results ("Observation") in a loop. Compared with chain-of-thought alone, it grounds reasoning in real data, reduces hallucination and lets the model adapt its plan as it learns.

### Q: How do you handle tool-call errors, timeouts and retries in an agentic loop? {theory}
*Asked at: OpenAI, Cognition*

Validate arguments, set per-call timeouts, retry transient errors with exponential backoff and jitter, return structured errors to the model so it can adjust, cap retries, use idempotency keys for writes, and escalate or stop with a clear message when failing repeatedly.

### Q: How many tools is too many? How do you design tool schemas an LLM can actually use correctly? {theory}
*Asked at: Anthropic, Cognition*

Accuracy drops as tool count rises (typically beyond ~20-30). Use clear names, short descriptions with examples, tight schemas with enums, few overlapping tools, grouped namespaces, and dynamic tool selection by retrieval when there are many.

### Q: How does multi-agent orchestration work, and when does it break down? {theory}
*Asked at: Cognition*

An orchestrator delegates to specialized agents (or peers) and merges results. It breaks down when agents share partial context and make conflicting decisions, communication costs grow, errors compound, and debugging becomes hard; prefer a single agent with read-only sub-agents unless parallelism clearly helps.

### Q: Explain GRPO and why dropping the value network matters at scale. {theory}
*Asked at: DeepSeek*

GRPO samples a group of answers per prompt and uses the group-normalized reward as the advantage (reward minus group mean, divided by std), so no value network is needed. This halves memory and removes critic training instability, which matters for large models.

### Q: Explain the LoRA decomposition mathematically. Why does it work, and how do you choose the rank r? {theory}
LoRA freezes W and learns a low-rank update delta W = B A (A: r x k, B: d x r), scaled by alpha/r. Fine-tuning updates have low intrinsic rank, so few parameters suffice. Choose r by task difficulty (8-16 for style, 64+ for hard domains), tuning with validation.

### Q: How does QLoRA achieve its memory reduction, and what are the quantization trade-offs? {theory}
*Asked at: Hugging Face*

QLoRA stores the frozen base in 4-bit NormalFloat with double quantization and trains LoRA adapters in bf16 with paged optimizers, letting a 65B model fine-tune on one 48 GB GPU. Trade-offs: slower steps due to dequantization and small accuracy differences from quantization noise.

### Q: Compare LoRA, prefix tuning, prompt tuning and full fine-tuning. When would you choose each? {theory}
*Asked at: Sarvam AI, Apple*

Full fine-tuning: best quality, most memory. LoRA: cheap, swappable adapters, near full quality. Prefix tuning: learned prefix vectors in each layer. Prompt tuning: learned soft tokens only at the input (lightest, weaker on small models). Choose by budget, task difficulty and serving needs.

### Q: Explain reward hacking in RLHF and how labs address it. {theory}
*Asked at: Scale AI*

Reward hacking is when the policy exploits flaws in the reward model (length bias, flattery, formatting tricks) to get high reward without real quality. Labs counter with KL penalties, ensembles of reward models, regular refresh with new comparisons, adversarial data, length-controlled rewards, and human audits.

### Q: Why do benchmark scores improve while users say the system got worse? Enumerate the reasons. {theory}
*Asked at: Cognition*

Reasons: benchmarks are saturated or contaminated, they don't reflect your users' tasks, overfitting to the metric, regression in untested areas (latency, tone, safety), judge bias, distribution shift and changes in refusal behavior. Fix with product-specific evals and online metrics.

### Q: How would you evaluate an agent, as opposed to a single model response? {theory}
*Asked at: Moonshot AI, Zhipu AI, Scale AI, Cognition*

Evaluate trajectories and outcomes: task success, correct tool choices and arguments, steps and cost, recovery from errors, safety constraint violations and consistency across runs. Use sandboxed environments with state checks and multiple trials for variance.

### Q: How do you prevent an agent with tool access from exfiltrating data via a malicious web page? {theory}
*Asked at: OpenAI*

Treat web content as untrusted data, block or sanitize instructions in it, restrict tool permissions and network egress (allowlists), disable automatic link rendering that leaks data in URLs, require user approval for actions that send data out, separate sessions with sensitive data from browsing, and monitor for exfiltration patterns.

### Q: How do you handle PII in prompts, logs and training data? {theory}
*Asked at: Abridge*

Detect and redact PII before storage or sending to third parties, minimize what goes into prompts, encrypt and restrict logs, set retention limits, pseudonymize, use zero-retention vendor agreements, exclude PII from training unless consented, and support deletion requests.

### Q: How would you audit a deployed model for differential performance across user groups? {theory}
*Asked at: Microsoft*

Define groups, build evaluation sets with demographic or dialect coverage, measure metrics per group (accuracy, refusal rates, toxicity, error), test statistical significance, analyze causes, mitigate with data and prompt changes and re-evaluate, with ongoing monitoring.

### Q: How do vision-language models get images into an LLM: projector, cross-attention, or native tokens? {theory}
*Asked at: Meta, Alibaba*

Common approach: a vision encoder (ViT) produces patch embeddings, a projector (MLP or Q-Former) maps them into the LLM's embedding space as image tokens that are concatenated with text. Alternatives: cross-attention layers (Flamingo style) or native multimodal tokens trained from scratch.

### Q: What changes when you move from images to video? {theory}
*Asked at: Meta*

Video adds time: many frames increase token count dramatically, so sample frames, compress with pooling or token merging, add temporal position encoding, handle audio, and need temporal reasoning and much more compute/data.

### Q: Cascaded ASR+LLM+TTS versus native speech-to-speech: argue both sides. {theory}
*Asked at: ElevenLabs*

Cascaded: modular, controllable, easy to debug and swap models, supports tools and text logging; adds latency and loses prosody. Speech-to-speech: lower latency, preserves emotion and enables natural overlap; harder to control, evaluate, call tools and guarantee safety.

### Q: How do you evaluate ASR quality beyond WER, and TTS quality when there is no single correct output? {theory}
*Asked at: ElevenLabs*

For ASR, use WER by domain, entity/term accuracy (drug names, numbers), diarization error and robustness by accent/noise. For TTS, use MOS listening tests, A/B preference, intelligibility (ASR round-trip WER), speaker similarity and pronunciation error rates.

### Q: Explain streaming TTS chunking and jitter-buffer sizing. {theory}
*Asked at: ElevenLabs*

Stream audio in small chunks (e.g., 20-100 ms) as the model generates, start playback after a minimal buffer, and size the jitter buffer to the network jitter (typically 40-120 ms): too small causes glitches, too large adds latency. Adapt dynamically using measured jitter.

## Experienced

### Q: Explain scaled dot-product attention and why the 1/sqrt(d_k) scaling factor matters. {coding}
Attention = softmax(QK^T / sqrt(d_k)) V: each token's query is compared with all keys, the scores become weights, and the weights mix the values. Without scaling, dot products grow with variance d_k, pushing softmax into saturated regions with near-zero gradients; dividing by sqrt(d_k) keeps the variance near 1.

```python
def attn(Q, K, V, mask=None):
    s = Q @ K.T / np.sqrt(Q.shape[-1])
    if mask is not None: s = np.where(mask, s, -1e9)
    w = np.exp(s - s.max(-1, keepdims=True)); w /= w.sum(-1, keepdims=True)
    return w @ V
```

### Q: What makes an agent loop terminate correctly? How do you bound cost and steps? {coding}
Define explicit stop conditions (goal reached, final answer tool), step and time budgets, token/cost limits, loop detection (repeated identical actions), and a fallback to ask for help or return partial results.

```python
def run(task, max_steps=10):
    msgs = [task]
    for _ in range(max_steps):
        r = llm(msgs)
        if r.final: return r.text
        msgs.append(tool(r.call))
    return "step budget exceeded"
```

### Q: Implement a text chunker with overlap that never splits a semantic unit. {coding}
*Asked at: Harvey*

Split into sentences or paragraphs (semantic units), pack them into chunks up to a token limit, and carry the last unit(s) as overlap into the next chunk; never cut inside a unit.

```python
def chunk(units, max_tok=300, overlap=1):
    out, cur = [], []
    for u in units:
        if cur and sum(map(tok, cur)) + tok(u) > max_tok:
            out.append(" ".join(cur)); cur = cur[-overlap:]
        cur.append(u)
    if cur: out.append(" ".join(cur))
    return out
```

### Q: Implement cosine similarity search over embeddings, then explain why you would not ship it. {coding}
Normalize vectors and compute dot products, then take the top k with argpartition. Do not ship it because brute force is O(N d) per query and cannot meet latency at millions of vectors; use ANN indexes (HNSW/IVF), filtering, sharding and updates.

```python
def search(q, M, k=5):
    q = q / np.linalg.norm(q); M = M / np.linalg.norm(M, axis=1, keepdims=True)
    s = M @ q; i = np.argpartition(-s, k)[:k]
    return i[np.argsort(-s[i])]
```

## Scenarios and design

### Q: Your p99 latency doubled after a deploy with no model change. Walk through the diagnosis. {scenario}
*Asked at: OpenAI, Amazon, Databricks, Perplexity*

Compare traces before and after: check GPU utilization, queue time, batch size, KV cache pressure and preemptions, cache hit rate, request mix (longer prompts), network or load balancer changes, noisy neighbors, library/driver updates and retry storms. Bisect the deploy diff and roll back if needed.

### Q: What causes semantic drift in embedding search and how do you detect it? {scenario}
*Asked at: Cohere*

Semantic drift appears when new content, terminology or model/embedding updates shift the vector space so old queries retrieve poorer results. Detect by tracking retrieval metrics on a fixed golden query set, monitoring embedding distribution shift and similarity score distributions, and re-embedding on model changes.

### Q: Design permission-aware retrieval: users must never see content they can't access in the source system. {design}
*Asked at: Microsoft, Databricks, Glean, Palantir*

Store ACLs with each chunk, resolve the caller's identity and groups at query time, and apply the filter inside the vector/keyword query (pre-filtering) so unauthorized items are never retrieved. Sync permission changes quickly, never rely on the LLM to enforce access, and test with leak probes.

### Q: Design memory for a long-running agent: what do you store, where, and how do you retrieve it? {design}
*Asked at: Anthropic*

Use short-term memory (conversation context), working notes/scratchpad, long-term episodic and semantic memory in a vector/relational store with metadata, summaries of old interactions, and retrieval by relevance, recency and importance. Add forgetting/expiry and privacy controls.

### Q: How do you make an agent's actions reversible, or at least auditable, in a production system? {scenario}
*Asked at: Palantir*

Prefer reversible operations (soft delete, drafts, staging), log every action with inputs, outputs and identity, keep checkpoints/snapshots and compensating actions (undo), use idempotency keys, require approval for irreversible steps and allow audit trails to be replayed.

### Q: Design human-in-the-loop approval for an agent that takes consequential actions. {design}
*Asked at: OpenAI, Palantir*

Classify actions by risk, auto-run low-risk, request approval for consequential ones with a clear preview (what, why, effect), allow edit/approve/reject, timeouts and delegated approvers, record the decision, and execute only the approved payload.

### Q: Walk me through RLHF end to end: reward model, policy optimisation, KL penalty. {scenario}
Steps: SFT model; collect human preference comparisons; train a reward model (Bradley-Terry) to score responses; optimize the policy with PPO to maximize reward minus a KL penalty to the reference model (prevents reward hacking and drift); iterate with fresh data.

### Q: Prompting, RAG or fine-tuning: give me your decision framework with cost and latency attached. {scenario}
*Asked at: OpenAI, Mistral AI, Cohere, Microsoft, Databricks, Glean*

Start with prompting (cheapest, fastest). Add RAG for fresh, private or large knowledge with citations. Fine-tune for consistent style/format, specialized skills, latency/cost savings with smaller models. Cost: prompting has token costs per call; RAG adds retrieval and longer prompts; fine-tuning has upfront training and ops cost but cheaper inference.

### Q: Design an LLM-as-judge evaluation. What are its known biases and how do you correct for them? {design}
*Asked at: Perplexity*

Write rubrics, use pairwise comparison with randomized order, require reasoning before the score, calibrate with human labels, and use strong judge models. Biases: position, verbosity, self-preference, formatting. Correct by swapping order, length normalization, multiple judges and measuring agreement with humans.

### Q: How do you detect and measure hallucinations in a production RAG system? {scenario}
*Asked at: Anthropic, OpenAI, Cursor*

Use groundedness checks (claim-by-claim entailment against retrieved context), citation validation, LLM judges, sampling of production traffic for human review, user feedback signals, and metrics like unsupported-claim rate. Track by topic and set alert thresholds.

### Q: Design the regression gate that decides whether a prompt or model change ships. {design}
*Asked at: Anthropic*

Maintain a versioned golden dataset and rubric; on each change run offline evals comparing to baseline with thresholds for quality, safety, latency and cost, check regressions per slice, then shadow or canary in production. Block the release if any critical gate fails.

### Q: What observability does a production LLM system need: traces, spans, costs, feedback? {scenario}
Capture end-to-end traces with spans per step (retrieval, prompts, model calls, tools), token counts and cost, latency by stage, model and prompt versions, user feedback, error rates, guardrail triggers, and sampled inputs/outputs with PII controls. Add dashboards and alerts.

### Q: How do you manage prompt versioning and rollbacks in production? {scenario}
Store prompts in version control or a registry with IDs, tie each release to eval results, deploy via config flags, canary new versions, log the prompt version in each trace, and keep one-click rollback to the last good version.

### Q: Design online evaluation: what do you log, what do you sample, and what do you A/B? {design}
*Asked at: Perplexity*

Log requests, retrieved context, outputs, latency, cost and feedback with sampling; run automatic judges on a sample; collect human review for edge cases; A/B test prompts/models with metrics like task success, edits, retention and guardrail metrics, with proper sample size.

### Q: What is prompt injection (direct and indirect), and what is your layered defence? {scenario}
*Asked at: Anthropic, OpenAI, Microsoft, Sierra*

Direct injection: the user's input overrides instructions. Indirect injection: malicious instructions hidden in retrieved web pages, emails or files. Layered defense: separate trusted instructions from untrusted data, least-privilege tools, human confirmation for sensitive actions, input/output classifiers, sandboxing, egress controls and monitoring.

### Q: Walk me through the OWASP Top 10 for LLM applications and which ones actually bite in practice. {scenario}
The OWASP LLM Top 10 includes prompt injection, insecure output handling, training data poisoning, model denial of service, supply chain, sensitive information disclosure, insecure plugin design, excessive agency, overreliance and model theft. In practice the most frequent are prompt injection, excessive agency, data leakage and insecure output handling.

### Q: Design guardrails for a consumer-facing assistant. Input filters, output filters, or both? {design}
*Asked at: Sierra, Character.AI*

Use both: input filters (policy classifiers, injection detection, PII), a system prompt with policies, output filters (toxicity, leakage, factual checks), tool permissions, rate limits, human escalation, and monitoring. Tune thresholds to balance false positives and user experience.

### Q: Design a red-teaming programme for a model you are about to release. {design}
Define threat models and policies, assemble internal and external experts, use manual and automated attacks (jailbreaks, injections, misuse, bio/cyber domains), track findings with severity, fix and retest, document residual risk and set release gates; repeat after each model update.

### Q: Design barge-in / interruption handling for a voice agent. {design}
*Asked at: ElevenLabs*

Run VAD on the incoming audio even while the agent speaks; on user speech, stop TTS playback, flush audio buffers, cancel the LLM/TTS generation, truncate the assistant's message to what was actually spoken, and distinguish real interruptions from backchannel ("uh-huh") and echo.

### Q: How do you handle code-switching and accents in a production ASR system? {scenario}
*Asked at: Sarvam AI, Abridge*

Train on code-switched and accented data, use multilingual models with language ID per segment, custom vocabularies, text normalization for mixed scripts, evaluate by accent/language pair, and collect corrections as feedback.

### Q: Design a diarisation system and explain how you attribute roles, not just clusters. {design}
*Asked at: Abridge*

Cluster speaker embeddings (diarization) over the audio with ASR timing, then map clusters to roles (clinician vs patient) using context cues (who asks questions, vocabulary, enrollment of known voices, channel) or an LLM over the transcript, with confidence checks.

### Q: How would you build multimodal retrieval over images, video and text in one index? {design}
Embed images, video frames and text into a shared space (CLIP/SigLIP style) or use per-modality encoders with a fusion/reranking step, index with metadata (timestamps, source), support text and image queries, and rerank with a multimodal model.

### Q: Design a code assistant: repo indexing, context assembly, edit application, evaluation. {design}
*Asked at: Cursor*

Index the repo (syntax-aware chunks, symbols, embeddings, Merkle tree for freshness), retrieve context by hybrid search plus recent edits and imports, assemble a prompt with relevant files, apply edits with a fast diff/apply step, verify with tests and linters, and evaluate with acceptance rate and test pass rates.

### Q: Design a customer-support agent that can take real actions, with escalation to humans. {design}
*Asked at: Consumer-Scale ML Companies, Sierra*

Gateway for chat/voice, retrieval over policies/KB, an agent with tools (order lookup, refunds) enforced in backend code with permission and limits, confirmations, handoff to humans with summaries, logging and evaluation with simulated users and QA review.

### Q: Design semantic search over a large product catalogue. {design}
*Asked at: Character.AI*

Index titles, descriptions, attributes and images with hybrid search (BM25 + embeddings), query understanding (spell, intent, filters), ranking with business signals (popularity, price, availability) and personalization, evaluate with relevance judgments and click metrics.

### Q: Design a content-moderation system combining classifiers and LLMs. {design}
*Asked at: Meta*

Pipeline: fast classifiers for obvious cases at scale, an LLM for nuanced/borderline content with policy prompts, human review queue for uncertain items, appeals, feedback loops to retrain, and metrics (precision/recall per policy, latency, reviewer load).

### Q: Design a document-intelligence pipeline: scanned PDFs in, structured fields out, at 10M documents. {design}
*Asked at: Palantir*

Ingest scans, OCR/layout model, classify document types, extract fields with a VLM/LLM using schemas, validate with rules and cross-field checks, confidence-based routing to human review, store results with provenance; scale with queues, batching and monitoring.

### Q: Design a meeting assistant: recording, diarisation, summary, action items, integrations. {design}
*Asked at: Microsoft*

Capture audio, stream ASR with diarization, summarize with an LLM in chunks (map-reduce), extract action items with owners and dates, link to calendar/tools via integrations, allow edits, handle consent, privacy and retention, and evaluate faithfulness.

### Q: Design an LLM gateway: routing across providers, failover, caching, budgets and rate limits. {design}
*Asked at: Perplexity, Palantir*

A gateway with a unified API, routing by cost/latency/capability, failover and retries across providers, semantic and exact caching, per-tenant budgets and rate limits, auth, logging and observability, guardrails, and prompt/version management.

### Q: Design the serving stack for a consumer chat assistant at hundreds of millions of users. {design}
*Asked at: Anthropic, OpenAI, Google DeepMind, Meta, xAI*

Global load balancers, edge auth and rate limits, a router to model pools, autoscaled GPU inference fleets with continuous batching and prefix caching, KV cache management, streaming responses, queueing and priority tiers, multi-region redundancy, observability and cost controls.
