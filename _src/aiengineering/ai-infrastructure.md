---
track: aiengineering
slug: ai-infrastructure
title: AI Infrastructure and Scalability
mono: GPU
prefix: IN
order: 12
summary: GPUs, parallelism, quantization and inference speed-ups.
---
## Beginner

### Q: What is model parallelism vs data parallelism in distributed training? {theory}
Data parallelism replicates the model on each GPU and splits the batch; gradients are synchronized. Model parallelism splits the model itself across GPUs because it doesn't fit on one; common forms are tensor and pipeline parallelism. Large training combines them (3D parallelism).

```mermaid
flowchart LR
  D[Draft model proposes k tokens] --> V[Target verifies in one pass] --> A[Accept longest correct prefix] --> D
```

### Q: What is tensor parallelism, and how does it help serve large models? {theory}
Tensor parallelism splits individual weight matrices across GPUs (column/row splits) so each computes part of every layer, with all-reduce communication. It lets huge models fit and reduces per-GPU memory and latency, needing fast interconnects like NVLink.

### Q: What is pipeline parallelism? {theory}
Pipeline parallelism splits layers into stages on different GPUs and passes micro-batches through them like an assembly line. It reduces memory per GPU with less communication than tensor parallelism, but has pipeline bubbles that micro-batching reduces.

### Q: What is mixed precision training, and why is it used? {theory}
Mixed precision uses FP16/BF16 for most computation and FP32 for master weights/accumulation. It speeds up training, halves memory and uses tensor cores, with loss scaling (FP16) to prevent underflow.

### Q: What is gradient checkpointing, and how does it trade compute for memory? {theory}
Gradient checkpointing doesn't store all activations during the forward pass; it keeps some and recomputes the rest during backprop. It cuts activation memory sharply at the cost of ~30% more compute.

### Q: What is speculative decoding, and how does it speed up inference? {theory}
A small draft model proposes several tokens; the large model verifies them in one parallel pass and accepts the matching prefix. Output distribution stays identical, while latency drops 2-3x when the draft is often right.

### Q: What is N-gram Speculation in LLMs, and how does it speed up generation? {theory}
N-gram speculation drafts tokens by finding matching n-grams in the prompt or previous output and copying what followed. It needs no model and works well for summarization, code editing and RAG where output repeats input text.

### Q: What is Multi-Token Prediction (MTP), and how does it speed up inference? {theory}
MTP trains the model to predict several future tokens at once (extra heads). It gives denser training signal and at inference can draft multiple tokens verified in one step (self-speculative decoding), speeding generation (used in DeepSeek models).

### Q: What is KV cache, and how do you manage memory for it? {theory}
The KV cache stores keys and values of past tokens to avoid recomputation. Manage memory with paged allocation, GQA/MLA, KV quantization, eviction, prefix sharing and offloading, and size batch/context limits from it.

### Q: What is Paged Attention? {theory}
PagedAttention stores the KV cache in fixed-size blocks mapped like virtual memory pages, so memory isn't fragmented or over-reserved. It raises batch size, allows sharing prefixes between requests (vLLM) and improves throughput.

### Q: What is model quantization (INT8, INT4, FP16, BF16), and how does it affect quality? {theory}
Quantization lowers number precision: FP16/BF16 (half), INT8 (4x smaller than FP32, little loss), INT4 (8x smaller, small to moderate loss, needs good calibration). It cuts memory and increases speed; quality loss grows at lower bits.

### Q: What is the role of load balancing in AI serving infrastructure? {theory}
Load balancers distribute requests across replicas using least-loaded or KV/prefix-cache-aware routing, health checks and affinity for sessions, avoiding hot spots and failures.

### Q: What is model sharding, and when would you use it? {theory}
Model sharding splits weights across GPUs/nodes when a model doesn't fit in one device's memory (tensor/pipeline parallelism or FSDP). Use it for large models beyond single-GPU capacity.

### Q: What are the cost trade-offs between self-hosted and API-based AI inference? {theory}
API: no ops, pay per token, best models, fast start, but variable cost and data leaves your network. Self-hosted: fixed GPU cost cheaper at high steady utilization, control and privacy, but needs MLOps, capacity planning and may lag on quality. Break-even depends on utilization.

### Q: What is FSDP (Fully Sharded Data Parallel), and how does it differ from DeepSpeed ZeRO? {theory}
FSDP (PyTorch) and DeepSpeed ZeRO both shard parameters, gradients and optimizer states across GPUs to cut memory per GPU, gathering them when needed. ZeRO stages 1-3 are progressive sharding with extras like offload; FSDP is native PyTorch with similar sharding. They're conceptually equivalent with different APIs.

### Q: What are TTFT, TPOT, and throughput, and how do they trade against each other? {theory}
TTFT is time to first token (prefill + queue). TPOT is time per output token (decode speed, inter-token latency). Throughput is total tokens per second across users. Bigger batches increase throughput but raise TTFT and TPOT, so tune per SLO.

## Intermediate

### Q: LLM optimization techniques {theory}
Main techniques: quantization, pruning, distillation, FlashAttention, KV cache optimization (GQA, paging, quantization), continuous batching, speculative decoding, parallelism, operator fusion and compilation, caching and routing.

### Q: How do you select GPUs for LLM inference? {theory}
Pick by memory (model weights + KV cache must fit), memory bandwidth (decode speed), compute (prefill), interconnect (NVLink for multi-GPU), cost and availability. A100/H100/H200/B200 for large models, L4/L40S/A10 for small models.

**Real-world:** 70B in FP16 needs 140 GB: 2xH100 80GB; in INT4 about 35 GB fits one 48-80 GB GPU.

### Q: How does a GPU work for Deep Learning? {theory}
A GPU has thousands of cores organized in streaming multiprocessors that run thousands of threads in parallel, tensor cores for matrix multiplication, high-bandwidth memory (HBM) and fast on-chip SRAM. Deep learning is mostly matrix multiplication, which maps well to this parallelism.

### Q: How do CUDA Kernels work? {theory}
A CUDA kernel is a function launched on the GPU across a grid of thread blocks; each thread works on part of the data using shared memory and registers. Performance depends on memory coalescing, occupancy and avoiding divergence; fused kernels (FlashAttention) cut memory traffic.

### Q: How does a Google TPU work? {theory}
A TPU is Google's accelerator built around large systolic arrays that stream data through multiply-accumulate units, with high-bandwidth memory and fast inter-chip interconnect in pods. It's very efficient for large matrix workloads, programmed via XLA/JAX.

### Q: How does an LPU work? {theory}
An LPU (Groq) is a deterministic, compiler-scheduled processor with large on-chip SRAM and no external memory bottleneck on the critical path, giving very low and predictable latency for token generation, with model sharding across many chips.

### Q: Estimate the GPU memory needed to serve a 70B model (weights, KV cache, activations). Does it fit on a single 80 GB GPU? {theory}
Weights in FP16: 70B x 2 bytes = 140 GB. KV cache adds ~0.3 MB/token (with GQA), e.g., 10 GB for 32K tokens per request, plus a few GB of activations. It does not fit on one 80 GB GPU in FP16; use 2+ GPUs with tensor parallelism, or quantize to INT4 (~35 GB) which fits with room for cache.

### Q: Do the roofline math: how many tokens/sec can one H100 produce for a 70B model at batch size 1? {theory}
Decode at batch size 1 is memory-bandwidth-bound: tokens/s ~ bandwidth / bytes of weights read per token. H100 has ~3.35 TB/s; a 70B FP16 model reads 140 GB per token, so about 24 tokens/s theoretical on one GPU (if it fit); in FP8 (70 GB) about 48 tokens/s; real values are lower. Batching raises total throughput.

### Q: How does continuous batching improve LLM inference throughput? {theory}
Continuous (in-flight) batching adds new requests to the running batch and removes finished ones at every decode step, instead of waiting for a whole batch to finish. GPU utilization and throughput improve a lot.

### Q: How does Medusa (multi-head speculative decoding) work? {theory}
Medusa adds extra decoding heads to the base model, each predicting a token at a different future position, forming candidate continuations verified together with tree attention. No separate draft model is needed.

### Q: How does EAGLE (feature-level speculative decoding) work? {theory}
EAGLE drafts at the feature (hidden-state) level: a small head uses the model's last hidden features and the sampled token to predict the next features/tokens, giving a higher acceptance rate and 3x+ speedups with lossless output.

### Q: How does GGUF work? {theory}
GGUF is the file format of llama.cpp: a single file containing quantized tensors, metadata, tokenizer and hyperparameters, with many quantization types (Q4_K_M, Q8_0). It allows memory-mapped fast loading and running on CPU/GPU on consumer devices.

### Q: How do you optimize inference for edge and mobile deployment? {theory}
Use small or distilled models, aggressive quantization (4-bit), hardware runtimes (Core ML, TFLite, ONNX, llama.cpp, ExecuTorch), operator fusion, pruning, limited context, and offload hard tasks to the cloud.

### Q: How do you implement auto-scaling for AI workloads? {theory}
Scale on metrics like queue depth, GPU utilization or tokens/s (not just CPU), keep warm capacity, use predictive scaling for known peaks, scale-to-zero for batch, and handle slow model load times with pre-pulled images.

### Q: How do you manage GPU memory for serving multiple models? {theory}
Use GPU partitioning (MIG), pack models by size, share GPUs with multi-LoRA serving, load/unload on demand, quantize, use separate pools for large models, and monitor memory fragmentation.

### Q: How do you implement request queuing and priority scheduling for AI services? {theory}
Use queues with priorities (interactive before batch), deadlines, admission control, preemption, fair sharing across tenants, and separate pools for latency-critical traffic.

### Q: How do you handle cold start latency for serverless AI deployments? {theory}
Keep minimum warm instances, pre-load weights from fast storage, use smaller or quantized models, snapshot/restore, cache images, scale predictively, and avoid scale-to-zero for latency-critical paths.

### Q: How do you implement model caching to reduce redundant computations? {theory}
Cache KV prefixes, embeddings, and full or semantic responses, with proper keys (model/prompt version) and TTLs, to avoid recomputation and save cost.

### Q: What is the difference between synchronous and asynchronous inference, and when do you use each? {theory}
Synchronous: the client waits for the result (chat, interactive). Asynchronous: submit a job, get an ID, receive results via polling or callback (batch, long tasks, video generation). Use async for long jobs and to smooth traffic.

### Q: What is model routing at the infrastructure level, and how do you route requests based on complexity and cost? {theory}
Route using a classifier or embeddings to send simple requests to small cheap models and complex ones to larger models, with cost and latency budgets, escalation on low confidence, and monitoring of quality.

## Scenarios and design

### Q: How do you improve inference speed in production LLM deployments? {scenario}
Quantize, use continuous batching, KV cache and prefix caching, FlashAttention, speculative decoding, tensor parallelism, a fast engine (vLLM/TensorRT-LLM), smaller or distilled models, shorter prompts and outputs, and right-sized GPUs.

### Q: How do you monitor and profile LLM inference in production (TTFT, inter-token latency, GPU utilization)? {scenario}
Track TTFT, inter-token latency, queue time, tokens per second, batch size, KV cache usage, GPU utilization, memory and errors with Prometheus/Grafana and tracing; profile with Nsight or engine metrics to find bottlenecks.
