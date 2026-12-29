---
track: aiengineering
slug: company-frontier-labs
title: Company-wise: Frontier AI Labs
mono: Labs
prefix: FL
order: 15
summary: Reported interview questions from Anthropic, OpenAI, Google DeepMind and Google AI, Meta (Superintelligence Labs, FAIR, Llama), xAI, Mistral AI....
---
## Beginner

### Q: What are the key components of a Transformer model and why does each matter? {theory}
*Asked at: Anthropic (LLM Internals and Architecture)*

Embeddings (meaning), positional encoding (order), multi-head attention (mixing information across tokens), FFN (per-token processing and knowledge), residuals and normalization (stable deep training), and the output head (next-token probabilities). Each solves one limitation: order, context, capacity, or trainability.

### Q: What do you see as the most pressing unsolved problem in AI alignment? {theory}
*Asked at: Anthropic (Safety, Security and Responsible AI)*

Reasonable answers: scalable oversight (supervising models smarter than us), reliable interpretability, preventing deceptive or misaligned goals, and robustness to distribution shift. Give your view with reasoning and acknowledge uncertainty.

### Q: What is the effect of adjusting an LLM's context window size? {theory}
*Asked at: OpenAI (LLM Internals and Architecture)*

Larger windows let the model use more context but increase memory (KV cache), latency and cost, and can dilute attention ("lost in the middle"). Smaller windows are cheaper and faster but lose information, so you need retrieval or summarization.

### Q: Define the bias-variance trade-off and discuss the relationship between the two. {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Bias is error from overly simple assumptions (underfitting); variance is sensitivity to training data (overfitting). Increasing model complexity lowers bias but raises variance; the goal is the sweet spot with lowest total error, found with validation, regularization and more data.

### Q: What are the assumptions of linear regression? {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Linearity, independence of errors, homoscedasticity (constant variance), normally distributed residuals (for inference), no perfect multicollinearity, and no endogeneity.

### Q: When would you choose Q-learning over policy gradients, and vice versa? {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Q-learning (value-based, off-policy) suits discrete actions and sample efficiency. Policy gradients suit continuous or large action spaces, stochastic policies and stable on-policy optimization (PPO). Often actor-critic combines both.

### Q: What is multi-token prediction (MTP) and why train with it? {theory}
*Asked at: DeepSeek (LLM Internals and Architecture)*

MTP trains the model to predict several future tokens at each position, giving denser training signal and better planning, and can be used at inference for speculative decoding to speed up generation.

## Intermediate

### Q: Build core business logic for a toy banking application: a spec that grows in four progressive levels against a black-box evaluator. {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Define clean interfaces (accounts, transactions) and keep state in one class so each new level only adds methods. Store money as integers, validate every operation, return typed errors, and add tests per level so earlier levels never break.

**Real-world:** Level 1 deposit/withdraw, level 2 transfers, level 3 scheduled payments, level 4 history/undo.

### Q: Create a task scheduler. {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Keep a min-heap ordered by run time with (time, id, task). A worker loop pops due tasks, runs them (thread pool or async), and re-pushes recurring ones. Handle cancellation, retries, priorities and thread safety with a lock and condition variable.

### Q: Build an OOP system for managing courses, grades and students. {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Model entities (Student, Course, Enrollment, Grade) with clear relationships, keep grades on the enrollment object, put logic (GPA, validation) in methods, use composition over inheritance, and expose a small service class for use cases.

### Q: Convert nested stack traces into discrete start and end events. {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Walk each stack trace with a stack: when a new frame appears emit a "start" event, and when it is no longer in the next sample emit "end". Compare consecutive samples, find the common prefix, end the frames beyond it, then start the new ones.

### Q: Build a rate limiter. Every ten minutes I add a requirement: per-tenant limits, burst allowances, then a sliding window. How do you keep the code from collapsing? {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Isolate the algorithm behind an interface (Limiter.allow(key, cost)) and compose policies: a base token bucket, then a per-tenant config map, then burst capacity as bucket size, then a sliding window as another strategy class. Tests for each requirement prevent regressions.

### Q: How would you parallelise this task? (Concurrency and data mutation come up repeatedly across rounds.) {theory}
*Asked at: Anthropic (Coding and Data Structures)*

Split into independent units, choose threads for I/O, processes for CPU work, or async for many network calls. Avoid shared mutable state: have workers return results and merge in one place, or use queues/locks where sharing is unavoidable. Always bound concurrency.

### Q: Explain attention-free transformer architectures and their trade-offs. {theory}
*Asked at: Anthropic (LLM Internals and Architecture)*

Attention-free models (Mamba/state-space, RWKV, linear attention) replace quadratic attention with recurrence or kernels: linear-time and constant memory per token, great for long sequences and fast decoding. Trade-off: weaker exact recall and in-context copying, so hybrids that keep a few attention layers are common.

### Q: Explain Constitutional AI. What does it buy you over vanilla RLHF, and what doesn't it solve? {theory}
*Asked at: Anthropic (Fine-Tuning, Post-Training and Alignment)*

Constitutional AI has the model critique and revise its outputs using written principles, then trains on AI-generated preferences (RLAIF). It reduces human labeling, makes values explicit and more scalable. It does not solve who writes the principles, ambiguity between principles, reward hacking or guarantee behavior in novel situations.

### Q: How do scaling laws influence the safety evaluation of large models? {theory}
*Asked at: Anthropic (Fine-Tuning, Post-Training and Alignment)*

Scaling laws show capabilities grow predictably with compute but some abilities appear suddenly, so safety evals must be run on every larger checkpoint, forecast dangerous capabilities before training, and set thresholds (responsible scaling policy) that trigger stronger safeguards.

### Q: How would you balance performance optimisation with model interpretability? {theory}
*Asked at: Anthropic (Safety, Security and Responsible AI)*

Interpretability tools (probes, SAEs) cost compute and often constrain architectures, while the most performant systems are complex. Balance by interpretability where stakes are high, monitoring with probes, simpler model heads for critical decisions, and treating interpretability as complementary to evaluations and guardrails.

### Q: Create a database ORM, step by step. {theory}
*Asked at: OpenAI (Coding and Data Structures)*

Start with a Model base class mapping a class to a table, add field definitions and type mapping, then save/get/filter methods producing parameterized SQL (never string concatenation), then relationships, a query builder and migrations. Build and test each step.

### Q: Code a trivial web crawler using Go. {theory}
*Asked at: OpenAI (Coding and Data Structures)*

Use goroutines with a bounded worker pool, a channel of URLs, a mutex-protected visited map, and sync.WaitGroup to wait for completion. Use net/http with timeouts and parse links with golang.org/x/net/html.

### Q: Implement a UI from a mockup with provided CSS and API. {theory}
*Asked at: OpenAI (Coding and Data Structures)*

Read the mockup carefully, build semantic HTML structure first, apply the provided CSS classes, fetch data from the API with loading and error states, handle empty states and accessibility, and keep components small.

### Q: Refactor bad code: here are ~120 lines of working but messy code with passing tests. Improve the architecture without breaking them. What do you change first? {theory}
*Asked at: OpenAI (Coding and Data Structures)*

First make sure tests are reliable, then make small safe refactors: rename for clarity, extract functions from long blocks, remove duplication, separate I/O from logic, and add tests around risky parts. Run tests after every step and commit incrementally.

### Q: Infection-spread simulation. {theory}
*Asked at: OpenAI (Coding and Data Structures)*

Model people as a grid or graph with a state (healthy, infected). Each step, infected nodes infect neighbors with probability p, track recovered state if needed, run multiple iterations and use BFS or vectorized updates for speed.

### Q: If the accuracy of a classifier is 1, what is the lower/upper bound on the loss function for a single training example? {theory}
*Asked at: OpenAI (ML and DL Fundamentals)*

Loss is non-negative, so the lower bound is 0. For cross-entropy with perfect accuracy the loss can still be positive (confident-but-not-certain predictions), so there is no finite upper bound in general; it approaches 0 only as the predicted probability of the correct class approaches 1 (accuracy only needs the correct class to be the argmax).

### Q: We have two models, 85% and 82% accuracy. Which do you pick? {theory}
*Asked at: OpenAI (ML and DL Fundamentals)*

It depends: check metrics beyond accuracy (precision/recall, class imbalance), statistical significance of the 3-point gap on a large enough test set, cost and latency, robustness, calibration and fairness. If the difference is within noise or the cheaper model meets requirements, choose the simpler one.

### Q: What is the relationship between cross-entropy, KL divergence and perplexity, and why is cross-entropy the training loss for language models? {theory}
*Asked at: OpenAI (LLM Internals and Architecture)*

Cross-entropy H(P,Q) = H(P) + KL(P∥Q), so minimizing it makes the model distribution match the data distribution. Perplexity = exp(cross-entropy). Cross-entropy is used because it is the maximum-likelihood objective with clean gradients for next-token prediction.

### Q: A customer says “the model got worse” after you upgraded model versions in their deployment. How do you verify and respond? {theory}
*Asked at: OpenAI (Evaluation and Observability)*

Reproduce with a fixed eval set run against both versions on the customer's real prompts, compare metrics and look at diffs, check prompt/format sensitivity and sampling settings, find categories that regressed, then fix (prompt adjustments, pin the old version, report to the model team) and communicate clearly.

### Q: How do you approach GenAI safety in consumer products? {theory}
*Asked at: OpenAI (Safety, Security and Responsible AI)*

Policy-driven safeguards: age-appropriate rules, content classifiers on inputs and outputs, red teaming, refusal behavior for harmful topics, mental-health escalation, abuse monitoring, user reporting, human review and measured launch gates.

### Q: Closest key: given a dictionary with letter keys and lists of letters as values, find the closest key. {theory}
*Asked at: Google DeepMind and Google AI (Coding and Data Structures)*

Clarify what "closest" means (e.g., alphabetical distance or overlap). Typically compute a score for each key (such as number of shared letters or edit distance to the query) and return the key with the best score, with deterministic tie-breaking.

### Q: Distinguish regularization from validation: when is each the right tool? {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Regularization (L1/L2, dropout) constrains the model to reduce overfitting during training. Validation estimates generalization and chooses hyperparameters or early stopping. Use both: regularize to control complexity and validate to tune it.

### Q: Derive the gradient of cross-entropy loss with softmax inputs, and explain why we fuse them numerically. {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

For softmax p_i = e^{z_i}/sum e^{z_j} and cross-entropy L = -sum y_i log p_i, the gradient is dL/dz_i = p_i - y_i. Fusing them (log-softmax) avoids computing p then log, which can underflow or overflow (log of ~0), and gives stable gradients via the log-sum-exp trick.

### Q: Explain the SVD and give two places it shows up in modern deep learning. {theory}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

SVD factorizes a matrix A = U S V^T. In deep learning: LoRA/low-rank compression of weight matrices, PCA/embedding analysis and spectral analysis of weights or gradients (also initialization and recommendation).

### Q: Build the evaluation harness for a new frontier model release. What does it need to do? {theory}
*Asked at: Google DeepMind and Google AI (Evaluation and Observability)*

A frozen versioned benchmark suite (capabilities, safety, long context, multilingual), automated scoring, human and LLM-judge evals, contamination checks, comparison against previous models, regression gating, dashboards and reproducibility with fixed prompts and seeds.

### Q: Do 1 million Seattle ride trips suffice to build an accurate ETA prediction model? How would you decide? {theory}
*Asked at: Google DeepMind and Google AI (Evaluation and Observability)*

Check coverage: do the trips span times of day, routes, weather and events? Learning curves show whether more data still helps, validate on time-based splits and compute error by segment. A million trips may be enough on average but weak on rare conditions.

### Q: Find the minimum window in S which will contain all the characters in T. {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Sliding window with two pointers and a counter of needed characters; expand right until all needed characters are covered, then shrink left while still valid, tracking the minimum window. O(

**Real-world:** S|+|T|).|CODE:from collections import Counter\ndef min_window(s, t):\n    need, miss, l, best = Counter(t), len(t), 0, (0, float("inf"))\n    for r, ch in enumerate(s):\n        if need[ch] > 0: miss -= 1\n        need[ch] -= 1\n        while miss == 0:\n            if r - l < best[1] - best[0]: best = (l, r)\n            need[s[l]] += 1\n            if need[s[l]] > 0: miss += 1\n            l += 1\n    return "" if best[1] == float("inf") else s[best[0]:best[1] + 1]

### Q: Convert a binary tree to a circular doubly linked list. {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Do an in-order traversal, linking each node to the previous one (prev.right = node, node.left = prev), then link head and tail to make it circular. O(n) time.

### Q: Alien dictionary: determine character ordering from a sorted word list. {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Build a graph from the first differing characters of adjacent words, then topologically sort (Kahn's BFS or DFS); detect cycles and invalid prefix cases.

### Q: K closest points to origin; top-k frequent elements; minimum number of conference rooms. {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

K closest points: max-heap of size k on distance (or quickselect). Top-k frequent: Counter + heap or bucket sort. Meeting rooms: sort start times and use a min-heap of end times, heap size is the answer.

### Q: Regular expression matching with '.' and '\*'. {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Dynamic programming: dp[i][j] = whether s[:i] matches p[:j]. For '*', either skip the preceding element (zero matches) or match one more character if it equals. O(mn).

### Q: Explain the architectural choices in a Llama-class model: why grouped-query attention, RoPE and SwiGLU instead of the vanilla 2017 Transformer? {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (LLM Internals and Architecture)*

GQA shrinks the KV cache and speeds decoding, RoPE encodes relative positions and extends well to long contexts, SwiGLU gives better quality per parameter, plus RMSNorm and pre-norm for stable and efficient training. Each change targets inference cost or quality at scale.

### Q: What breaks when you scale LLM training from 8 GPUs to thousands, and how do modern stacks deal with it? {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (LLM Internals and Architecture)*

Communication overhead, hardware failures, stragglers and memory limits. Solutions: 3D parallelism (data, tensor, pipeline) with FSDP/ZeRO, fast interconnects (NVLink/InfiniBand), overlapping communication and compute, frequent checkpointing with automatic restarts, and loss-spike monitoring.

### Q: You need to serve a Llama-class 70B+ model to hundreds of millions of assistant users. What does the serving stack look like and where does the money go? {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Inference, Serving and GPU Performance)*

Weights quantized (FP8/INT4) and sharded with tensor parallelism, continuous batching, paged KV cache with GQA, prefix caching, speculative decoding, tiered model routing, autoscaling and regional replicas. Most cost is GPU time, so utilization (batching, caching, routing easy queries to small models) is where money is saved.

### Q: How do modern multimodal models get image and video understanding into an LLM, and what changes for video specifically? {theory}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Multimodal, Speech and Voice AI)*

Vision encoder produces patch embeddings mapped by a projector into LLM token space. For video, sample frames (and audio), encode with temporal position information, compress tokens (pooling or merging) to control cost, and handle long-range temporal reasoning.

### Q: Build an in-memory key-value store with SET/GET/DELETE, then add transactions with BEGIN/COMMIT/ROLLBACK, including nested transactions. {theory}
*Asked at: xAI (Coding and Data Structures)*

Add a stack of transaction layers: BEGIN pushes a new dict, SET/DELETE write to the top layer (use a tombstone for deletes), GET searches from the top down, COMMIT merges the top into the one below, ROLLBACK pops it. Nested transactions fall out naturally.

### Q: Pair-programming: build a service that takes a user question, enriches it with data from a third-party API, and answers via a chat-model API. How do you structure it? {theory}
*Asked at: Mistral AI (Coding and Data Structures)*

Create a service layer: validate question, call the third-party API (with timeout/retry), build a prompt with the retrieved data, call the chat model, and return the answer. Separate clients behind interfaces, add caching, error handling, and tests with mocks.

### Q: Mistral 7B shipped with grouped-query attention and sliding-window attention. What does each buy you, and what does each cost? {theory}
*Asked at: Mistral AI (LLM Internals and Architecture)*

GQA reduces KV cache and speeds decoding at slight quality cost. Sliding-window attention limits attention to a window W, so memory and compute are bounded per token, with information flowing across layers; the cost is weaker direct long-range access.

### Q: Explain how a Mixtral-style sparse mixture-of-experts model works. Why does a ~47B-parameter model run at roughly the cost of a ~13B one? {theory}
*Asked at: Mistral AI (LLM Internals and Architecture)*

A router sends each token to top-2 of 8 expert FFNs, so only ~13B parameters are active per token while total capacity is ~47B. Compute per token matches a 13B model, but all experts must be in memory and routing/load balance add complexity.

### Q: Estimate the KV-cache memory for serving Mistral 7B, and design the rolling-buffer cache that sliding-window attention enables. {theory}
*Asked at: Mistral AI (Inference, Serving and GPU Performance)*

Per token KV = 2 x 32 layers x 8 KV heads x 128 x 2 bytes = ~131 KB (FP16); with a 4K window that is ~0.5 GB per sequence. The rolling buffer stores positions modulo W in a fixed-size ring so old entries are overwritten, keeping memory constant.

### Q: You need to quantize a model for a customer's hardware. How do you choose a scheme, and how do you prove quality hasn't regressed? {theory}
*Asked at: Mistral AI (Inference, Serving and GPU Performance)*

Choose by hardware support (INT8/FP8/INT4), memory target and latency; use PTQ methods such as AWQ or GPTQ with calibration data. Prove quality with task-specific evals and perplexity before/after, check edge cases, long context, and compare latency and memory gains.

### Q: Our flagship is a sparse MoE with ~10x more total than active parameters. Why is that architecture a good fit for private enterprise deployment, and where does it hurt? {theory}
*Asked at: Cohere (LLM Internals and Architecture)*

MoE gives high capacity per unit of compute, so strong quality is possible with lower serving cost, ideal when customers run on their own GPUs. It hurts through memory (all experts loaded), routing imbalance, harder batching and more complex deployment and fine-tuning.

### Q: How would you evaluate multilingual retrieval quality when employees query in French and Korean over mostly-English documents? {theory}
*Asked at: Cohere (RAG and Retrieval)*

Build a labeled cross-lingual test set (queries in French/Korean mapped to relevant English docs), measure recall@k and nDCG per language, compare with translated queries, use multilingual embeddings, and include native speakers for review.

### Q: DeepSeek-V3 uses auxiliary-loss-free load balancing. What was wrong with the auxiliary loss, and how does the bias trick work? {theory}
*Asked at: DeepSeek (LLM Internals and Architecture)*

Auxiliary loss forces balance but interferes with the main objective and hurts quality. DeepSeek adds a per-expert bias to routing scores used only for selection and adjusts it dynamically (down for overloaded experts, up for underloaded) with no gradient penalty.

### Q: Sketch how you would serve a 671B-parameter MoE model with low latency under GPU-memory constraints. {theory}
*Asked at: DeepSeek (Inference, Serving and GPU Performance)*

Use expert parallelism (experts across GPUs) with tensor parallelism for attention, FP8 weights, MLA for a small KV cache, prefill-decode disaggregation, optimized all-to-all communication, load-aware expert placement and speculative decoding with MTP.

### Q: R1-Zero was trained with RL and essentially no SFT first. What did that show, and why did full R1 add SFT back? {theory}
*Asked at: DeepSeek (Fine-Tuning, Post-Training and Alignment)*

R1-Zero showed reasoning can emerge from RL with verifiable rewards alone (longer chains, self-verification). It had poor readability, language mixing and instability, so full R1 used cold-start SFT, RL, and further SFT/RL stages to get readable, general and safe behavior.

### Q: FP8 training at 671B scale is hard. What actually breaks in low precision, and how do you make it stable? {theory}
*Asked at: DeepSeek (Fine-Tuning, Post-Training and Alignment)*

Underflow/overflow from narrow dynamic range, outlier activations and unstable accumulations. Stabilize with fine-grained (tile/block) scaling, higher-precision accumulation, keeping sensitive ops (norms, softmax, master weights, embeddings) in BF16/FP32, and monitoring loss against a BF16 baseline.

### Q: DualPipe overlaps computation and communication in training. Why is that overlap the whole game at this scale, and what is the trade-off? {theory}
*Asked at: DeepSeek (Fine-Tuning, Post-Training and Alignment)*

At large scale, communication between GPUs and pipeline bubbles waste compute. DualPipe overlaps forward/backward compute with all-to-all communication, raising utilization. The trade-off is greater complexity and higher memory (duplicate parameters/buffers).

### Q: Kimi's headline feature is very long context. When you push from 8K to hundreds of thousands of tokens, what actually breaks first, and why? {theory}
*Asked at: Moonshot AI (Kimi) (LLM Internals and Architecture)*

Attention cost and KV cache memory explode, and quality degrades: models struggle to retrieve information in the middle, position extrapolation fails and latency rises. Mitigation: efficient attention, KV compression, position scaling, long-context training data and retrieval.

### Q: Kimi K2 uses Multi-head Latent Attention (MLA). Explain what it does and how it compares to GQA for KV-cache reduction. {theory}
*Asked at: Moonshot AI (Kimi) (LLM Internals and Architecture)*

MLA projects K and V into a small shared latent vector per token and caches only that, rebuilding K/V when needed. It reduces KV cache by up to an order of magnitude, typically with better quality than GQA at the same cache size, but adds some compute and complexity.

### Q: Kimi K2 is a 1T-parameter MoE with ~32B active per token and hundreds of experts. Explain the routing and the systems cost of training it. {theory}
*Asked at: Moonshot AI (Kimi) (LLM Internals and Architecture)*

Routing selects top-k experts per token with load balancing. Systems costs: all-to-all communication, memory for all experts, load imbalance, expert parallel scheduling and large checkpointing. Only ~32B parameters compute per token, so FLOPs are manageable but communication dominates.

### Q: How do you take a model trained at 8K–32K and make it work at 128K or more? {theory}
*Asked at: Moonshot AI (Kimi) (LLM Internals and Architecture)*

Continue training on long sequences with position interpolation or YaRN, long-document data mix, progressive length extension (8K -> 32K -> 128K), efficient attention for training and evaluation with needle-in-a-haystack and real long-context tasks.

### Q: A chat assistant re-sends a long conversation history on every turn. How do you avoid recomputing all of it, and what are the pitfalls? {theory}
*Asked at: Moonshot AI (Kimi) (Inference, Serving and GPU Performance)*

Use prefix caching: store the KV cache of the conversation prefix and reuse it on the next turn. Pitfalls: cache memory pressure, eviction policy, exact-prefix matching (small changes invalidate), multi-tenant security isolation and consistent tokenization.

### Q: For a long-context assistant, when is a 1M-token context window the right tool, and when should you use retrieval instead? {theory}
*Asked at: Moonshot AI (Kimi) (RAG and Retrieval)*

Use the long window when a task needs reasoning over the whole document set and the data is small and static. Use retrieval when the corpus is large, updates often, needs citations/permissions or must stay cheap and fast.

### Q: Training a trillion-parameter model, attention logits can blow up and destabilise the run. What is going on, and how does something like MuonClip address it? {theory}
*Asked at: Moonshot AI (Kimi) (Fine-Tuning, Post-Training and Alignment)*

Attention logits can grow large, causing softmax saturation and instability. MuonClip combines the Muon optimizer with QK-clip, rescaling query/key weights when logits exceed a threshold, keeping them bounded without changing most of the training dynamics.

### Q: Kimi K1.5 scaled RL for reasoning without a process reward model or tree search. Why deliberately keep the RL recipe that simple? {theory}
*Asked at: Moonshot AI (Kimi) (Fine-Tuning, Post-Training and Alignment)*

A simpler recipe is easier to scale and debug and avoids reward model exploitation and search overhead. Long-context RL with a good rollout/verification setup can induce planning and reflection without complex machinery.

### Q: Kimi K2 targets agentic and coding tasks. How would you evaluate whether an agentic model is actually good, beyond a single benchmark number? {theory}
*Asked at: Moonshot AI (Kimi) (Evaluation and Observability)*

Evaluate on multiple benchmarks (SWE-bench, tool-use tests), run end-to-end tasks in realistic environments, check success rate over repeated runs, cost and steps, robustness to tool failures, safety and human review of trajectories.

### Q: GLM's original pre-training objective is autoregressive blank infilling. How does it differ from BERT and GPT, and why did the team argue it unifies understanding and generation? {theory}
*Asked at: Zhipu AI (GLM) (LLM Internals and Architecture)*

GLM masks spans and regenerates them autoregressively (blank infilling), with 2D positions and bidirectional context for the corrupted text. This lets one model do understanding (like BERT) and generation (like GPT), with variable span lengths used for different tasks.

### Q: GLM-4.5 is an MoE with 355B total but 32B active parameters. Explain the economics: what does that split buy you and what does it cost? {theory}
*Asked at: Zhipu AI (GLM) (LLM Internals and Architecture)*

MoE gives large total capacity with low per-token compute (32B active), improving quality per FLOP and cost per token. Costs: memory for 355B parameters, communication and routing complexity, and harder serving and fine-tuning.

### Q: What is Multi-Token Prediction (MTP), why add an MTP layer, and how does it help at inference time? {theory}
*Asked at: Zhipu AI (GLM) (LLM Internals and Architecture)*

MTP adds extra layers predicting tokens 2, 3, ... ahead during training for richer signal. At inference these heads can draft multiple tokens verified by the main model (speculative decoding), cutting latency.

### Q: GLM has been bilingual Chinese/English since GLM-130B. What changes in tokenization, data and evaluation when a model must serve both languages well? {theory}
*Asked at: Zhipu AI (GLM) (LLM Internals and Architecture)*

Tokenizer needs good Chinese and English coverage, data must be balanced and cleaned in both languages, instruction data must reflect cultural/linguistic differences, and evaluation needs benchmarks in both languages (C-Eval, MMLU) and checks for code-switching and safety.

### Q: AutoGLM and CogAgent operate real GUIs from screenshots over tens of steps. Design the agent: perception, action space, and error recovery for a 50-step task. {theory}
*Asked at: Zhipu AI (GLM) (Agents and Tool Use)*

Perception: screenshots plus UI tree/OCR. Action space: tap, type, scroll, back, wait. Add memory of past steps, a planner that breaks the task into subgoals, verification after each action, error recovery (retry, back up, replan) and safety confirmations for payments.

### Q: GLM-4.5 is a hybrid reasoning model with a thinking mode and a direct-response mode. How do you build one model that does both, and what are the training and serving implications? {theory}
*Asked at: Zhipu AI (GLM) (Fine-Tuning, Post-Training and Alignment)*

Train with data tagged for thinking vs direct answers (mode token or system prompt), RL for the reasoning mode and SFT for direct mode, then unify. Serving needs token budgets and routing: thinking mode is slower and more expensive, so decide per request.

### Q: Why does long-horizon agentic RL need a disaggregated, asynchronous design (as in the slime framework) rather than colocated-synchronous? {theory}
*Asked at: Zhipu AI (GLM) (Fine-Tuning, Post-Training and Alignment)*

Agent rollouts are long, variable-length and slow (tool calls), so synchronous colocated training wastes GPUs waiting for stragglers. Disaggregated async design separates rollout and training workers so the GPUs stay busy and environments scale independently.

### Q: GLM-4.5's post-training trains expert models per domain then unifies with self-distillation. Walk through why you would train specialists and then merge them. {theory}
*Asked at: Zhipu AI (GLM) (Fine-Tuning, Post-Training and Alignment)*

Specialists reach the best performance in each domain (coding, reasoning, chat) without interference. Then self-distillation or merging consolidates them into one model, keeping most gains while serving one model.

### Q: How would you evaluate an agentic coding model on SWE-bench and τ-bench style benchmarks without fooling yourself? {theory}
*Asked at: Zhipu AI (GLM) (Evaluation and Observability)*

Prevent contamination, use held-out tasks, fix harness differences, run multiple seeds, report pass@1 with the exact tool setup, check for test leakage and weak tests, and review trajectories manually for spurious passes.

### Q: Qwen uses byte-level BPE with a ~151K vocabulary, augmented for multilingual coverage and with digits split into single characters. Why those choices, and what are the trade-offs? {theory}
*Asked at: Alibaba (Qwen) (LLM Internals and Architecture)*

Byte-level BPE avoids unknown tokens and handles any script. A large vocabulary improves multilingual compression (fewer tokens per text) and splitting digits into single characters helps arithmetic and consistency. Trade-offs are larger embedding matrices and rare tokens being less trained.

### Q: Qwen3 unifies a thinking mode and a non-thinking mode in one model with a caller-settable thinking budget. How would you train that, and how would you serve it? {theory}
*Asked at: Alibaba (Qwen) (LLM Internals and Architecture)*

Train with examples in both modes, using special tags, and RL for thinking. At serving time a thinking budget caps reasoning tokens (force the end-of-thinking token when reached). This lets users trade latency for quality.

### Q: Qwen ships both dense and MoE models (30B with ~3B active; 235B with ~22B active). When would you pick the 30B-A3B MoE over a 32B dense? {theory}
*Asked at: Alibaba (Qwen) (LLM Internals and Architecture)*

The 30B-A3B MoE gives faster, cheaper inference (about 3B active parameters) with quality near larger models, good for high throughput and long contexts. The 32B dense model needs more compute but is simpler and uses less memory, is easier to fine-tune and quantize, and may be more stable.

### Q: Qwen2.5 extends context to 128K (and ~1M for Turbo) using YaRN plus Dual Chunk Attention, mostly training-free. Explain how, and why post-hoc extension is attractive. {theory}
*Asked at: Alibaba (Qwen) (LLM Internals and Architecture)*

YaRN rescales RoPE frequencies for longer positions and Dual Chunk Attention processes long sequences as chunks while keeping relative positions manageable. Post-hoc extension avoids the huge cost of training at full length.

### Q: Qwen3 uses strong-to-weak distillation, bootstrapping smaller models from flagship ones. How does that work and why is it cheaper? {theory}
*Asked at: Alibaba (Qwen) (Fine-Tuning, Post-Training and Alignment)*

The small model learns from the large model's outputs or logits (off-policy and on-policy distillation) rather than running the whole expensive pipeline itself. This yields much better small models with far less compute than RL from scratch.

### Q: Qwen's reasoning models train with RL using verifiable rewards on maths and code. Why is that preferred over PPO with a learned reward model for these domains? {theory}
*Asked at: Alibaba (Qwen) (Fine-Tuning, Post-Training and Alignment)*

Verifiable rewards (correct answer, tests pass) are objective, cheap and hard to game, whereas learned reward models can be exploited and are noisy. They enable scalable RL on reasoning.

### Q: Qwen ships open weights that top public leaderboards. As the release engineer, how do you make sure the benchmark numbers are trustworthy and not contaminated? {theory}
*Asked at: Alibaba (Qwen) (Evaluation and Observability)*

Hold out private test sets, check n-gram overlap and decontaminate training data, run evaluations with fixed prompts and seeds, publish the evaluation harness, use fresh and dynamic benchmarks and compare with independent runs.

### Q: Qwen2.5-VL uses a native dynamic-resolution ViT with window attention and multimodal RoPE. Why native resolution instead of fixed tiling, and what does MRoPE encode? {theory}
*Asked at: Alibaba (Qwen) (Multimodal, Speech and Voice AI)*

Native resolution avoids losing detail from resizing or tiling artifacts and handles any aspect ratio, with window attention keeping cost manageable. MRoPE encodes position across multiple axes (time, height, width) so the model understands spatial layout and video timing.

### Q: Why is tokenization the first bottleneck for Indian-language LLMs, and how does a low-fertility tokenizer change the economics? {theory}
*Asked at: Sarvam AI (LLM Internals and Architecture)*

Indic scripts fragment into many tokens (high fertility), which increases cost, latency and context use and degrades quality. A tokenizer with good coverage lowers cost per request and fits more content in the window.

### Q: How do you deploy a capable assistant on cost-sensitive or on-device hardware without a datacentre GPU? Walk through the efficiency toolkit. {theory}
*Asked at: Sarvam AI (Inference, Serving and GPU Performance)*

Quantization (4-bit), small or distilled models, MoE with small active parameters, efficient runtimes (llama.cpp, ExecuTorch), KV cache reduction, speculative decoding, caching and offloading heavy tasks to a server when available.

### Q: Sarvam-M ships hybrid think/non-think modes and was post-trained with SFT then RLVR. How would you build that, and why RLVR over vanilla RLHF? {theory}
*Asked at: Sarvam AI (Fine-Tuning, Post-Training and Alignment)*

Build with SFT on data containing both thinking and direct modes, then RLVR on verifiable tasks (math, code, format). RLVR uses objective rewards, avoids reward-model exploitation and improves reasoning more reliably than vanilla RLHF.

### Q: A regional government wants an assistant in a low-resource language with only a few thousand sentences of clean text. How do you adapt a model to it? {theory}
*Asked at: Sarvam AI (Fine-Tuning, Post-Training and Alignment)*

Use a multilingual base model, continue pre-training on the available text plus related-language data, translate high-quality data with verification, use LoRA SFT, native-speaker evaluation, vocabulary extension if needed and iterate with community feedback.

### Q: How would you evaluate an Indic LLM properly? Why is running translated English benchmarks not enough? {theory}
*Asked at: Sarvam AI (Evaluation and Observability)*

Build native benchmarks (culture, local knowledge, code-mixing, regional tasks), evaluate on translated sets only as a supplement, use native-speaker human evaluation, check tokenization fairness and test script variations. Translation loses cultural context and introduces artifacts.

### Q: Build a Voice Activity Detector from scratch. How do you make it robust for phone-quality Indian-language audio? {theory}
*Asked at: Sarvam AI (Multimodal, Speech and Voice AI)*

Use short-time energy and spectral features with a small neural model (CNN/GRU) trained on labeled speech/non-speech. For robustness, train with noise augmentation, 8 kHz telephony data and multilingual speech, and apply smoothing and hysteresis thresholds.

### Q: Whisper transcribes Hinglish poorly, often forcing output into one language or hallucinating. Why, and how would you build an ASR that handles code-mixed speech? {theory}
*Asked at: Sarvam AI (Multimodal, Speech and Voice AI)*

Whisper is trained mostly on monolingual segments and language identification at the start, so code-mixed speech confuses decoding. Fix with code-mixed training data, fine-tuning with mixed-script transcripts, a unified token vocabulary, language-agnostic decoding and custom text normalization.

### Q: Bulbul-style TTS has to speak code-mixed, mixed-script text naturally. What are the hard parts of text normalization and prosody for Indian-language TTS? {theory}
*Asked at: Sarvam AI (Multimodal, Speech and Voice AI)*

Challenges: script mixing and transliteration, number/date/currency normalization, abbreviations, language switching within sentences, pronunciation of borrowed words, and prosody and stress patterns per language. Solve with front-end normalizers, lexicons and multilingual training data.

## Experienced

### Q: Build an in-memory database: SET/GET/DELETE first, then filtered scans, then TTL with timestamps, then file compaction. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Start with a dict. Level 2 adds filtered scans (iterate and match prefix or predicate). Level 3 stores (value, expiry) and checks time lazily on read, plus a heap or periodic sweep for cleanup. Level 4 compacts an append-only log by keeping only the latest live record per key and rewriting the file atomically.

```python
class DB:
    def __init__(self): self.d = {}
    def set(self, k, v, ttl=None, now=0): self.d[k] = (v, now + ttl if ttl else None)
    def get(self, k, now=0):
        v = self.d.get(k)
        if not v or (v[1] and v[1] <= now): self.d.pop(k, None); return None
        return v[0]
    def scan(self, prefix): return [k for k in self.d if k.startswith(prefix)]
```

### Q: Given a helper method that crawls a URL, write a crawler over a domain: first synchronous, then make it async. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Synchronous: BFS with a visited set, only follow same-domain links, normalize URLs. Async: use asyncio with a semaphore for concurrency, a queue of URLs, and aiohttp; keep the visited set in the single event loop so no locks are needed. Respect robots.txt and rate limits.

```python
async def crawl(start, fetch, limit=20):
    seen, q, sem = {start}, asyncio.Queue(), asyncio.Semaphore(limit)
    await q.put(start)
    async def worker():
        while True:
            u = await q.get()
            async with sem: links = await fetch(u)
            for l in links:
                if same_domain(l) and l not in seen: seen.add(l); await q.put(l)
            q.task_done()
    ws = [asyncio.create_task(worker()) for _ in range(limit)]
    await q.join()
    for w in ws: w.cancel()
```

### Q: You need to run an LLM call over 50,000 documents. The API allows ~100 concurrent requests and occasionally returns 429s and timeouts. Write the Python. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Use an asyncio semaphore (~100), retry with exponential backoff plus jitter on 429/timeouts, honor Retry-After, isolate per-item failures, checkpoint results to disk so the job can resume, and log failures for a second pass.

```python
sem = asyncio.Semaphore(100)
async def one(doc):
    async with sem:
        for i in range(5):
            try: return await llm(doc)
            except (RateLimit, Timeout): await asyncio.sleep(2**i + random.random())
    return None
res = await asyncio.gather(*map(one, docs))
```

### Q: SQL: write a query to find the top five pairs of products most frequently purchased together. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Self-join order items on order_id with a.product < b.product, group by the pair and count orders, order by count descending, limit 5.

```python
SELECT a.product_id, b.product_id, COUNT(*) AS cnt
FROM order_items a JOIN order_items b
  ON a.order_id = b.order_id AND a.product_id < b.product_id
GROUP BY 1, 2 ORDER BY cnt DESC LIMIT 5;
```

### Q: SQL: determine whether any user has overlapping subscription date ranges. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Self-join subscriptions of the same user where the ranges overlap: a.start <= b.end AND b.start <= a.end and a.id < b.id. Any returned row means an overlap.

```python
SELECT DISTINCT a.user_id FROM subs a JOIN subs b
  ON a.user_id = b.user_id AND a.id < b.id
 AND a.start_date <= b.end_date AND b.start_date <= a.end_date;
```

### Q: SQL: return each employee's current salary after an ETL error inserted a new salary row every year. {coding}
*Asked at: Anthropic (Coding and Data Structures)*

Use a window function to take the latest salary row per employee (ROW_NUMBER over employee ordered by effective date descending) and keep rank 1.

```python
SELECT employee_id, salary FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY effective_date DESC) rn
  FROM salaries) t WHERE rn = 1;
```

### Q: Design and implement an in-memory key-value store supporting set, transactional begin, commit and abort. {coding}
*Asked at: OpenAI (Coding and Data Structures)*

Maintain a main dict plus a stack of transaction layers (each a dict of changes and deletions). Reads check layers from the top down; commit merges the top layer into the one below (or the main store); abort discards it.

```python
class KV:
    def __init__(self): self.d, self.tx = {}, []
    def begin(self): self.tx.append({})
    def set(self, k, v): (self.tx[-1] if self.tx else self.d)[k] = v
    def get(self, k):
        for t in reversed(self.tx):
            if k in t: return t[k]
        return self.d.get(k)
    def commit(self):
        t = self.tx.pop(); (self.tx[-1] if self.tx else self.d).update(t)
    def abort(self): self.tx.pop()
```

### Q: Write a Python function that displays the first n Fibonacci numbers. {coding}
*Asked at: OpenAI (Coding and Data Structures)*

Use a loop or generator to produce the first n values iteratively, tracking the previous two. Mention O(n) time and O(1) extra space.

```python
def fib(n):
    a, b, out = 0, 1, []
    for _ in range(n): out.append(a); a, b = b, a + b
    return out
```

### Q: Compute the KL divergence given different random variables. {coding}
*Asked at: OpenAI (ML and DL Fundamentals)*

KL(P∥Q) = sum over x of P(x) log(P(x)/Q(x)). Compute it for discrete distributions with care for zeros (add epsilon or skip where P is zero). It is zero only when P = Q and is not symmetric.

```python
import numpy as np
def kl(p, q): p, q = np.array(p), np.array(q); m = p > 0; return float(np.sum(p[m] * np.log(p[m] / q[m])))
```

### Q: How do you handle missing data in Pandas? {coding}
*Asked at: OpenAI (ML and DL Fundamentals)*

Check how much is missing and why (random or systematic). Use df.isna().sum(), drop rows or columns when small, impute with mean/median/mode or model-based methods, add a missing indicator, and fit imputers on training data only to avoid leakage.

```python
df.isna().mean()
df['age'] = df['age'].fillna(df['age'].median())
df = df.dropna(subset=['target'])
```

### Q: You are receiving an unbounded stream of event IDs. Return the k most frequent IDs seen so far, at any point, with bounded memory. {coding}
*Asked at: Google DeepMind and Google AI (Coding and Data Structures)*

Use a Count-Min Sketch plus a min-heap of size k (or the Space-Saving / Misra-Gries algorithm) to track approximate top-k with bounded memory; update the count for each event and keep the top-k candidates in the heap.

```python
def top_k(stream, k):
    # Misra-Gries style
    c = {}
    for x in stream:
        if x in c: c[x] += 1
        elif len(c) < k: c[x] = 1
        else:
            for key in list(c):
                c[key] -= 1
                if c[key] == 0: del c[key]
    return sorted(c, key=c.get, reverse=True)
```

### Q: Write a function to compute root-mean-square error given y_pred and y_true lists. {coding}
*Asked at: Google DeepMind and Google AI (Coding and Data Structures)*

RMSE = sqrt(mean((y_pred - y_true)^2)). Handle length mismatch and empty lists.

```python
import math
def rmse(p, t): return math.sqrt(sum((a-b)**2 for a, b in zip(p, t)) / len(t))
```

### Q: Parse bigrams: extract two-word phrases from strings for NLP feature engineering. {coding}
*Asked at: Google DeepMind and Google AI (Coding and Data Structures)*

Lowercase and tokenize, then pair each token with the next one; join with a space or tuple.

```python
def bigrams(s):
    w = s.lower().split()
    return [" ".join(p) for p in zip(w, w[1:])]
```

### Q: Given an array nums of n integers where n > 1, return an output array (product of array except self). {coding}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Compute prefix products then multiply by suffix products without division, in O(n) time and O(1) extra space.

```python
def product_except_self(a):
    n, out = len(a), [1] * len(a)
    p = 1
    for i in range(n): out[i] = p; p *= a[i]
    s = 1
    for i in range(n - 1, -1, -1): out[i] *= s; s *= a[i]
    return out
```

### Q: Serialize and deserialize a binary tree. {coding}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Use preorder traversal with null markers. Serialize to a comma-separated string; deserialize by consuming tokens recursively.

```python
def ser(n): return "#" if not n else f"{n.val},{ser(n.left)},{ser(n.right)}"
def des(s):
    it = iter(s.split(","))
    def go():
        v = next(it)
        if v == "#": return None
        n = Node(int(v)); n.left = go(); n.right = go(); return n
    return go()
```

### Q: Write an iterator class that lazily flattens an arbitrarily nested list of lists/integers: no generators, explicit state. {coding}
*Asked at: xAI (Coding and Data Structures)*

Keep an explicit stack of iterators and implement __next__ with loops instead of yield: on each call, look at the top iterator, descend into lists, return integers, pop exhausted iterators.

```python
class Flat:
    def __init__(self, x): self.st = [iter(x)]
    def __iter__(self): return self
    def __next__(self):
        while self.st:
            try: v = next(self.st[-1])
            except StopIteration: self.st.pop(); continue
            if isinstance(v, list): self.st.append(iter(v))
            else: return v
        raise StopIteration
```

### Q: Implement top-k MoE routing with a shared expert in PyTorch, and point out the efficiency and correctness traps. {coding}
*Asked at: DeepSeek (LLM Internals and Architecture)*

Compute router logits, select top-k experts, normalize weights, always add a shared expert output, and combine. Traps: load imbalance, dispatch efficiency (use sorted tokens and batched matmuls instead of loops), capacity and token dropping, numerical stability of softmax, and gradients for routing.

```python
def moe(x, router, experts, shared, k=2):
    w, idx = router(x).softmax(-1).topk(k, -1)
    w = w / w.sum(-1, keepdim=True)
    out = shared(x)
    for e, f in enumerate(experts):
        m = (idx == e)
        if m.any():
            rows = m.any(-1)
            out[rows] += f(x[rows]) * (w * m)[rows].sum(-1, keepdim=True)
    return out
```

### Q: Implement a top-k MoE router in PyTorch. Then contrast auxiliary-loss load balancing with a loss-free approach. {coding}
*Asked at: Zhipu AI (GLM) (LLM Internals and Architecture)*

Router: logits -> softmax -> top-k -> normalize. Auxiliary-loss balancing adds a penalty on uneven expert load and hurts quality slightly; loss-free methods adjust routing biases dynamically to even load without extra gradients.

```python
def route(x, Wg, k=2):
    p = (x @ Wg).softmax(-1)
    w, idx = p.topk(k, -1)
    return w / w.sum(-1, keepdim=True), idx
# aux loss: n_experts * sum(frac_tokens_e * mean_prob_e)
```

### Q: Qwen2.5-Coder trains with repository-level fill-in-the-middle using tokens like <|fim_prefix|>, <|fim_suffix|>, <|repo_name|>. Write the function that formats a repo-level FIM example, and explain why repo-level beats file-level. {coding}
*Asked at: Alibaba (Qwen) (Coding and Data Structures)*

Format: <repo_name>name, then each file with a path marker, and for the target file use <fim_prefix>...<fim_suffix>...<fim_middle>. Repo-level examples teach cross-file context (imports, APIs), which matches real usage better than isolated files.

```python
def fim(repo, files, tgt, cut1, cut2):
    ctx = "".join(f"<|file_sep|>{p}\n{c}" for p, c in files)
    pre, mid, suf = tgt[:cut1], tgt[cut1:cut2], tgt[cut2:]
    return f"<|repo_name|>{repo}\n{ctx}<|fim_prefix|>{pre}<|fim_suffix|>{suf}<|fim_middle|>{mid}"
```

### Q: Write code to measure a tokenizer's fertility across languages, and explain what you would do with the result. {coding}
*Asked at: Sarvam AI (Coding and Data Structures)*

Fertility = tokens per word. Tokenize a parallel corpus in each language and compute average tokens/word. High fertility means higher cost, shorter effective context and worse quality, so extend the vocabulary or train a new tokenizer.

```python
def fertility(tok, texts):
    toks = sum(len(tok.encode(t)) for t in texts)
    words = sum(len(t.split()) for t in texts)
    return toks / words
```

## Scenarios and design

### Q: Walk me through matrix manipulations relevant to LLM architectures. {scenario}
*Asked at: Anthropic (LLM Internals and Architecture)*

Core operations are matrix multiplications: Q = XWq, K = XWk, V = XWv; scores = QK^T (n x n); output = softmax(scores) V; then FFN as two large matmuls. Shapes: X is (n x d), W is (d x d), so cost is O(n d^2) for projections and O(n^2 d) for attention. Multi-head reshapes d into h heads of d/h.

### Q: Design a batched inference system where 100 requests take the same time as 1. {design}
*Asked at: Anthropic (Inference, Serving and GPU Performance)*

Use continuous batching: GPUs process many sequences per step at about the same cost as one because decoding is memory-bound (weights are read once per step regardless of batch size). Add paged KV cache, a scheduler that admits requests every step, and limits on max batch and memory.

### Q: Design the serving stack for a Claude-scale LLM API. Maximise GPU utilisation without wrecking p99 latency. {design}
*Asked at: Anthropic (Inference, Serving and GPU Performance)*

Components: gateway (auth, rate limits), router, scheduler with continuous batching and priorities, GPU workers (tensor parallelism, paged KV cache, prefix cache), autoscaling, and metrics. Protect p99 by capping batch size/tokens per step, chunked prefill, separate pools for long prompts, and admission control under load.

### Q: Design the tool surface for a coding agent: which tools exist, what their schemas look like, and how results come back. {design}
*Asked at: Anthropic (Agents and Tool Use)*

Small, orthogonal tools: read_file, search (grep/glob), edit_file (exact string replace), run_command (sandboxed), list_dir, and todo/plan. Each has a JSON schema with clear descriptions, returns concise text with error messages and truncation notes, and is idempotent or safe to retry.

### Q: Design the Claude chat service. {design}
*Asked at: Anthropic (AI System Design)*

Clients -> API gateway (auth, limits) -> chat service (conversation store, context assembly, safety checks) -> inference router -> GPU clusters with continuous batching -> streaming via SSE. Add caching, memory/summarization, tool use, logging, abuse monitoring and regional failover.

### Q: Design a system that enables a large language model to handle multiple questions in a single thread. {design}
*Asked at: Anthropic (AI System Design)*

Keep the whole thread in context (with compaction for long threads), tag each question with an ID, and either answer all in order in one structured response or split sub-questions into parallel calls and merge. Use structured output so answers map to questions.

### Q: Design a distributed search system for 1 billion documents at 1 million QPS. {design}
*Asked at: Anthropic (AI System Design)*

Shard the index across many nodes (by doc ID), each holding an ANN/inverted index in memory; a coordinator fans out, gathers top-k and merges. Add replicas for QPS (1M QPS needs hundreds of replicas), caching of hot queries, two-stage retrieval (cheap recall then rerank) and tiered storage.

### Q: Design APIs for developers to access Anthropic's models securely and efficiently. {design}
*Asked at: Anthropic (AI System Design)*

REST/streaming APIs with API keys or OAuth, scoped permissions, per-key rate limits and quotas, request IDs and idempotency, versioned endpoints, SDKs, usage metering, audit logs, TLS, input validation and abuse detection. Efficiency: streaming, batching, prompt caching and retries with backoff.

### Q: Design a file-sharing / distribution system. {design}
*Asked at: Anthropic (AI System Design)*

Upload to object storage via chunked/resumable pre-signed URLs, metadata DB for files and permissions, share links with ACLs and expiry, CDN for downloads, virus scan and dedupe by hash, async processing queues, and audit logs.

### Q: How would you design an experiment to test for a specific emergent capability or bias in a large language model? {design}
*Asked at: Anthropic (Evaluation and Observability)*

Define the capability precisely, build a held-out prompt set with controls, vary the factor under test (e.g., demographic attribute), run multiple samples, score with blinded raters or validated classifiers, use statistical tests with confidence intervals, and check for contamination and prompt sensitivity.

### Q: Your agent reads inbound email and can send replies and search internal docs. Walk me through the prompt-injection attack surface and your defences. {scenario}
*Asked at: Anthropic (Safety, Security and Responsible AI)*

Attack surface: malicious email text that instructs the agent (injection), data exfiltration via replies, tool abuse (searching sensitive docs). Defenses: treat email as untrusted data, least-privilege tools, no auto-send to new recipients, human approval for outbound mail, output filters, domain allowlists, logging and red-team tests.

### Q: How would you approach designing a system to ensure the safe deployment of AI models in production? {scenario}
*Asked at: Anthropic (Safety, Security and Responsible AI)*

Threat model, pre-deployment evals and red teaming, staged rollout with monitoring, usage policies, guardrails and rate limits, human oversight for high-risk actions, incident response and kill switch, and continuous post-deployment evaluation.

### Q: An enterprise customer says “Claude hallucinates too much” in their RAG-based knowledge assistant. You're the applied engineer on the account. What happens in the first 48 hours? {scenario}
*Asked at: Anthropic (Applied and Forward-Deployed Scenarios)*

First 48 hours: reproduce with real failing examples, classify errors (retrieval miss, bad chunking, ungrounded generation, outdated data), measure retrieval recall and faithfulness on a sample, fix quick wins (grounding prompt, citations, "say I don't know", reranking), set up an eval set and agree on targets, and report findings and a plan.

### Q: How would you make complex AI research findings accessible to a non-technical audience? {scenario}
*Asked at: Anthropic (Applied and Forward-Deployed Scenarios)*

Lead with the problem and the result, use plain language and analogies, one key idea per slide, visuals and examples, avoid jargon, state limitations honestly and give practical implications.

### Q: Walk me through a project you owned end to end. What were the key technical decisions? {scenario}
*Asked at: Anthropic (Behavioral and Culture)*

Use a structured story: context and goal, your role, 2-3 key decisions with alternatives and why, how you measured success, what went wrong and what you learned, and the measurable outcome.

### Q: Why Anthropic specifically, and where do you disagree with Anthropic? {scenario}
*Asked at: Anthropic (Behavioral and Culture)*

Show real reasons: the mission around safe AI, specific work (interpretability, Constitutional AI, responsible scaling), and fit with your skills. For disagreement, give a thoughtful, specific and respectful point (e.g., pace of deployment, trade-offs of openness) rather than flattery.

### Q: Tell me about a technical misjudgement that delayed a project. {scenario}
*Asked at: Anthropic (Behavioral and Culture)*

Pick a true example, own the mistake, explain the signals you missed, what it cost, how you recovered and the process changes (earlier prototypes, design reviews, estimates with buffers) you made after.

### Q: What are your thoughts on AI safety and the risks of advanced AI systems? {scenario}
*Asked at: Anthropic (Behavioral and Culture)*

Give a balanced view: AI offers large benefits but risks include misuse, misalignment, concentration of power and accidents. Support evals, interpretability, governance and careful deployment, while being humble about uncertainty.

### Q: Explain self-attention. What is its computational complexity, and what are your options when contexts get long? {scenario}
*Asked at: OpenAI (LLM Internals and Architecture)*

Self-attention lets each token weigh all others: softmax(QK^T/sqrt(d))V. Complexity is O(n^2 d) time and O(n^2) memory. For long contexts: FlashAttention, sparse or sliding-window attention, linear attention or state-space layers, GQA/MLA for KV cache, chunking and retrieval.

### Q: You are building a production agent that calls tools (function calling). What makes the loop reliable enough to ship? {scenario}
*Asked at: OpenAI (Agents and Tool Use)*

Schema validation and retries, timeouts, step budgets, idempotent tools, error messages the model can act on, least-privilege permissions, human approval for risky actions, logging/tracing, and an eval suite of end-to-end scenarios run on every change.

### Q: How would you build an LLM-powered enterprise search system? {design}
*Asked at: OpenAI (AI System Design)*

Connectors and incremental ingestion, permission-aware hybrid retrieval (BM25 + embeddings) with a reranker, LLM answers with citations, query understanding, caching, and evaluations for relevance and groundedness. ACLs must be enforced at retrieval time.

### Q: Design the serving stack for a ChatGPT-scale consumer assistant: hundreds of millions of weekly users, streaming chat, multiple model tiers. {design}
*Asked at: OpenAI (AI System Design)*

Edge/API gateway, request router with model tiers (small/fast to large reasoning), inference fleets with continuous batching and prefix caching, streaming via SSE, regional capacity, queues for burst traffic, safety filters, memory/context services and autoscaling with graceful degradation.

### Q: Design and build a webhook delivery system that reliably delivers events to customer-registered URLs. {design}
*Asked at: OpenAI (AI System Design)*

Write events to a durable queue, deliver via worker pools with HMAC signatures, retries with exponential backoff and a dead-letter queue, idempotency keys so consumers can dedupe, per-endpoint rate limiting and circuit breakers, delivery logs and replay.

### Q: Design a system to schedule jobs in a distributed environment. {design}
*Asked at: OpenAI (AI System Design)*

Store jobs in a database or queue with a next-run time; a scheduler elects a leader or uses sharded partitions, workers pull jobs with leases (visibility timeout), retry on failure, and ensure at-least-once execution with idempotent jobs. Add cron parsing, priorities and monitoring.

### Q: Design an in-memory database. / Design Slack. {design}
*Asked at: OpenAI (AI System Design)*

KV store: hash map, TTL, write-ahead log, snapshots, replication. Slack: WebSocket gateway, message service, channel/user stores, fan-out via pub/sub, message storage (sharded), search index, presence and notifications, file storage.

### Q: An enterprise customer reports that responses from your deployed system have gotten slow. Walk me through the diagnosis. {scenario}
*Asked at: OpenAI (Evaluation and Observability)*

Measure where time goes (network, queueing, prefill, decode), check recent changes (prompt length, traffic, model version), look at token counts, rate limits/retries, cache hit rate, GPU saturation and p95/p99 vs average, then fix the bottleneck (shorten prompts, stream, cache, scale, route).

### Q: How would you design safeguards for an AI system that can take actions on behalf of a user? {design}
*Asked at: OpenAI (Safety, Security and Responsible AI)*

Least-privilege permissions, explicit user confirmation for consequential actions, dry-run/preview, scoped tokens, audit logs, rate limits, sandboxing, injection defenses, reversible actions where possible and a kill switch.

### Q: An enterprise customer says: “We want AI to automate our claims processing.” You're the engineer in the room. What do the first two weeks look like? {scenario}
*Asked at: OpenAI (Applied and Forward-Deployed Scenarios)*

Weeks 1-2: discover the process and data (claims types, volumes, rules, systems), define success metrics (straight-through rate, accuracy, cost) and risk limits, collect examples, build a thin prototype for the simplest claim type with human review, set up evals, and agree on a rollout plan with compliance.

### Q: Do you have experience working with APIs? Are you used to working with C-suite executives? {scenario}
*Asked at: OpenAI (Applied and Forward-Deployed Scenarios)*

Answer honestly with examples: integrated APIs (auth, pagination, errors, webhooks) in production, and describe how you communicate with executives (outcomes first, risks, timelines, no jargon). If limited, show how you would learn quickly.

### Q: What is your favourite product and why? {scenario}
*Asked at: OpenAI (Behavioral and Culture)*

Pick a real product, say what problem it solves, what design decisions you admire, and one thing you would improve, showing product thinking and honesty.

### Q: Tell me about a time you made a mistake. {scenario}
*Asked at: OpenAI (Behavioral and Culture)*

Choose a real, moderate mistake, describe the impact, how you noticed, what you did to fix it, and the lasting process improvement. Avoid blaming others.

### Q: Tell me about a time you had a conflict with someone. How did you resolve it and what did you learn? {scenario}
*Asked at: OpenAI (Behavioral and Culture)*

Use STAR: a real disagreement, how you listened to understand their position, found shared goals, used data or a prototype, reached a decision, and what you learned about communication.

### Q: Tell me about a time you had conflicting priorities with stakeholders and how you secured alignment. {scenario}
*Asked at: OpenAI (Behavioral and Culture)*

Clarify goals with each stakeholder, make trade-offs explicit with impact and cost, propose a prioritization framework, get a decision from the owner, document it and communicate status.

### Q: What is the project you are most proud of? {scenario}
*Asked at: OpenAI (Behavioral and Culture)*

Pick a project with clear problem, your specific contribution, hard technical choices, measurable impact and what you learned. Be ready for deep follow-up questions on details.

### Q: On average, how many fair coin flips until you see two heads in a row? Walk me through it. {scenario}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Let E be the expected flips. Markov chain: E = 6. Derivation: E0 = 1 + 0.5 E1 + 0.5 E0; E1 = 1 + 0.5*0 + 0.5 E0, which solves to E0 = 6 flips.

### Q: You have a binary loan-approval classifier and limited access to feature weights. How do you explain a rejection? {scenario}
*Asked at: Google DeepMind and Google AI (ML and DL Fundamentals)*

Use feature attribution (SHAP, LIME), counterfactual explanations ("approved if income were X"), surrogate models, and reason codes from the top contributing features. Check fairness and avoid sensitive attributes, and give actionable reasons.

### Q: Your pretraining loss suddenly diverges at step 300k of a long run. Diagnose and fix it. {scenario}
*Asked at: Google DeepMind and Google AI (Fine-Tuning, Post-Training and Alignment)*

Likely causes: learning rate too high, bad data batch, numerical issues (FP16/BF16 overflow, attention logits), optimizer state problems. Fixes: roll back to the last checkpoint, skip the bad data, lower the LR or add warmup, clip gradients, use QK-norm or z-loss, check hardware errors.

### Q: Design the training setup for a model that doesn't fit on one accelerator, say 70B parameters on a pod. {design}
*Asked at: Google DeepMind and Google AI (Fine-Tuning, Post-Training and Alignment)*

Use 3D parallelism: tensor parallelism within a node, pipeline across nodes, data parallelism (FSDP/ZeRO) across replicas, plus mixed precision, activation checkpointing, optimizer sharding and frequent checkpoints. Pick micro-batch sizes to reduce pipeline bubbles and overlap communication.

### Q: Design the serving system for a multimodal assistant (text + image in, streaming text out) at hundreds of millions of users. {design}
*Asked at: Google DeepMind and Google AI (AI System Design)*

Clients -> gateway -> router; image encoder service (cached) -> LLM inference with continuous batching and prefix caching -> streaming tokens. Handle image size limits, modality-specific pre-processing, tiered models, safety filters, autoscaling and multi-region failover.

### Q: Design a personalised recommendation system for rental listings using demographics, property metadata, amenities, price, reviews and location. {design}
*Asked at: Google DeepMind and Google AI (AI System Design)*

Candidate generation with embeddings (users and listings, two-tower), ranking model using features (price, amenities, location, reviews), contextual features (season, past behavior), cold-start handling, diversity, re-ranking and A/B testing for bookings.

### Q: Design a classifier that predicts the optimal moment to insert a commercial break in a video. {design}
*Asked at: Google DeepMind and Google AI (AI System Design)*

Frame-level and audio features (scene change, silence, dialogue end) with a sequence model that predicts good break points, labeled by editors or engagement, evaluated by retention and viewer experience, with constraints such as minimum ad spacing.

### Q: How would you improve product search results, focusing on the fraction of relevant documents retrieved (recall)? {design}
*Asked at: Google DeepMind and Google AI (AI System Design)*

Improve recall with query expansion and spelling correction, synonyms, hybrid lexical + semantic retrieval, multiple retrievers, better indexing of attributes, fine-tuned embeddings and relevance feedback, and measure recall@k on labeled queries.

### Q: Justify using a neural network for a given problem: what do you need to know about the network, dataset, timeline and business context? {design}
*Asked at: Google DeepMind and Google AI (AI System Design)*

Ask whether simpler models (linear, trees) suffice, the amount and quality of data, nonlinear structure, latency and compute budget, interpretability needs, deadlines, maintenance cost and business value. Justify with a baseline comparison.

### Q: Tell me about a time you disagreed with a researcher or tech lead about priorities, and what happened. {scenario}
*Asked at: Google DeepMind and Google AI (Behavioral and Culture)*

Give a real story: your technical argument and data, listening to their constraints, finding a compromise or experiment to decide, and the outcome, showing respect and evidence-based disagreement.

### Q: Two-part warm-up: given a stream of user actions, return the k most engaged-with items. Then: why might your heap solution be the wrong choice in production? {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Coding and Data Structures)*

Count actions in a hash map and use a min-heap of size k (O(n log k)). In production a heap on an unbounded stream is wrong because counts are unbounded and state is not distributed: use a Count-Min Sketch / approximate heavy hitters, windowing for recency, and sharded aggregation.

### Q: Your ads CTR model shows a 2% offline AUC gain, but the online A/B is revenue-neutral with worse calibration. What is going on, and what do you do? {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (ML and DL Fundamentals)*

Offline AUC measures ranking quality, not calibration or business value. Causes: train/serve skew, feedback loops, position bias, calibration drift, interference between ads and auction effects. Check calibration curves, per-segment impact and logging bias, then retrain with calibration/debiasing and run longer A/B tests.

### Q: You're dropped into an unfamiliar multi-file codebase with a failing behaviour and an LLM assistant available. Walk me through how you'd fix it. {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Agents and Tool Use)*

Reproduce the failure with a test, give the assistant targeted context (the stack trace, relevant files via search), ask for hypotheses, inspect code paths, make a minimal fix, run tests and review the diff, and use the assistant as a pair, not an oracle.

### Q: Walk me through a post-training recipe to turn a pretrained base model into a personalised assistant. {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Fine-Tuning, Post-Training and Alignment)*

Continue pre-training if needed, SFT on instruction and persona data, preference optimization (DPO/RLHF) with user-preference signals, safety tuning, evals for helpfulness and safety, memory/personalization via retrieval, and iterative rollout with feedback.

### Q: Design the recommendation system for Instagram Reels. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Candidate generation (two-tower retrieval, trending, follows), ranking model predicting watch time, likes, shares (multi-task), re-ranking for diversity and integrity, real-time features, exploration, cold-start for new creators and online A/B tests with long-term retention metrics.

### Q: Design a personalised news-feed ranking system / the “next post” logic for Facebook's feed. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Candidate retrieval from friends, pages and groups, multi-task ranking of engagement signals, value model combining them, integrity and quality filters, diversity, and recency, with offline metrics (AUC/NDCG) and online A/B metrics like time spent and meaningful interactions.

### Q: Design a recommendation system for Facebook Ads, and an evaluation framework for ads ranking. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Two stages: retrieval then ranking with pCTR/pCVR models, calibration, an auction combining bid and quality score, budget pacing, and an evaluation framework: offline (AUC, log-loss, calibration), counterfactual evaluation, and online A/B with revenue and user-experience guardrails.

### Q: Design the ML components behind an Instagram Story feature. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Define the product goal, build candidate generation and ranking (engagement, creation likelihood), apply filters (privacy, integrity), run an evaluation plan and feedback loop, and plan for latency and cold-start.

### Q: Design an end-to-end classification pipeline for Marketplace listings. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Ingest listing text and images, a multimodal classifier (text + image embeddings) for category, prohibited item detection, attribute extraction, confidence thresholds with human review, active learning, monitoring and low latency at upload.

### Q: Design a language translation model / service. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (AI System Design)*

Encoder-decoder or LLM-based translation with a shared multilingual tokenizer, large parallel and back-translated data, quality evaluation (BLEU/COMET, human), serving with batching, caching, language detection, and fallbacks for low-resource languages.

### Q: How would you build the evaluation system for a Meta AI assistant before and after each model release? {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Evaluation and Observability)*

A versioned eval suite (capabilities, safety, helpfulness, latency), LLM-judges calibrated with human ratings, side-by-side comparisons, regression gates, red-team tests, slice analysis (languages, topics) and online A/B with guardrail metrics.

### Q: Design the harmful-content detection system for Facebook and Instagram uploads. {design}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Safety, Security and Responsible AI)*

Multi-stage: hash-matching for known violations, fast image/video/text classifiers for first pass, multimodal models for context, human review queues for uncertain cases, appeals, policy per region, latency constraints at upload, and metrics (precision/recall by category).

### Q: Give me an example of a project where you used data and machine learning. What obstacles did you hit? {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Behavioral and Culture)*

Pick a real example: the problem, the data (messy labels, imbalance, leakage), what you tried, evaluation approach, obstacles (data quality, drift), solutions and measurable result.

### Q: Tell me about a time you drove a significant result through ambiguity, and a time you were wrong. {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Behavioral and Culture)*

Use STAR: describe the ambiguous situation, how you made assumptions explicit, chose an approach, delivered measurable results, and a candid example where you were wrong, what evidence changed your mind and what you changed afterward.

### Q: Tell me about maintaining a production ML pipeline. Why Meta? {scenario}
*Asked at: Meta (Superintelligence Labs, FAIR, Llama) (Behavioral and Culture)*

Describe your pipeline ownership: data validation, retraining schedule, monitoring for drift, alerts, rollbacks and an incident you handled. For "Why Meta", mention the scale of impact and specific products or research that interest you.

### Q: Here is a scheduler class from a small LLM inference engine. One method, \_admit_requests, is a stub: no spec, no docstring, no tests. Walk me through your first thirty minutes. {scenario}
*Asked at: xAI (Coding and Data Structures)*

Spend the first minutes reading callers, state variables and tests to infer intent: how requests enter and leave the scheduler, memory/KV constraints, and the invariants (no overcommit, fairness). Then write down assumptions, ask the owner, add characterization tests and implement a minimal, well-tested version.

### Q: Estimate the KV-cache memory to serve a 70B-class model at 128k context. What do you do when it doesn't fit? {scenario}
*Asked at: xAI (Inference, Serving and GPU Performance)*

KV bytes per token = 2 x layers x kv_heads x head_dim x bytes. For a 70B with 80 layers, 8 KV heads, 128 head_dim, FP16: ~0.33 MB per token, so 128K tokens is ~42 GB per request. If it does not fit: quantize KV (FP8/INT4), use paged/offloaded cache, sliding-window or eviction, MLA/GQA, shard across GPUs, or reduce batch size.

### Q: Design a rate limiter for an LLM API where cost scales with tokens, not requests. {design}
*Asked at: xAI (Inference, Serving and GPU Performance)*

Meter tokens (estimated input plus max_tokens reserved, then reconcile with actual output), use a token bucket per key with refill at the allowed tokens/minute, queue or reject with 429 and Retry-After, and keep counters in Redis with atomic scripts for distributed limits.

### Q: You're training on tens of thousands of GPUs and hardware fails constantly. How do you keep goodput high? {scenario}
*Asked at: xAI (Fine-Tuning, Post-Training and Alignment)*

Frequent checkpointing (async, sharded), fast detection and automatic replacement of failed nodes, elastic restarts, spare capacity, health checks that quarantine bad GPUs, and monitoring MFU/goodput. Reduce restart time with checkpoints in fast storage and data-loader state saved.

### Q: Loss spikes mid-run on a large pretraining job. Walk me through your debugging process. {scenario}
*Asked at: xAI (Fine-Tuning, Post-Training and Alignment)*

Check loss/grad norm/LR logs for the exact step, inspect the data batch, check numerical precision (attention logits, softmax), try restarting from the previous checkpoint skipping the batch, add gradient clipping, lower LR or use QK-norm/z-loss, and check hardware and communication errors.

### Q: Design a deduplication pipeline for a web-scale pretraining corpus. It has to run as a streaming process. {design}
*Asked at: xAI (Fine-Tuning, Post-Training and Alignment)*

Normalize text, use MinHash/LSH for near-duplicates and exact hashes for exact duplicates, process in streaming shards with a distributed key-value or bloom filter for seen hashes, prioritize keeping higher-quality copies, and log dedupe stats.

### Q: Design the serving stack for a consumer chatbot with real-time search over a social-media firehose. {design}
*Asked at: xAI (AI System Design)*

Ingest firehose to a stream (Kafka), index recent posts in a real-time search index, retrieve and rank relevant posts per query, feed top results to the LLM with citations, cache trending queries, and keep latency low with streaming responses and safety filters.

### Q: You have four hours to build and demo a working AI-powered product. How do you spend them? {scenario}
*Asked at: xAI (Behavioral and Culture)*

Spend ~30 minutes defining a narrow use case and success demo, 2 hours building a thin vertical slice using hosted models and existing tools, 45 minutes polishing the UX and error handling, and 30 minutes preparing the demo script and fallback. Cut scope aggressively.

### Q: How does function calling actually work with an LLM, and how do you make it reliable enough for production agents? {scenario}
*Asked at: Mistral AI (Agents and Tool Use)*

The model outputs a structured call (name and JSON args) from tool schemas, the app executes it and returns the result, and the model continues. Reliability: precise schemas and descriptions, validation and retries, small tool sets, low temperature, error messages, and evals of tool choice and arguments.

### Q: After fine-tuning on a customer's task, target accuracy is up but the model got worse at everything else. What happened and what do you do? {scenario}
*Asked at: Mistral AI (Fine-Tuning, Post-Training and Alignment)*

Catastrophic forgetting. Fix with LoRA/PEFT, lower learning rate and fewer epochs, mix in general instruction data (replay), regularization toward the base model, and evaluate on general benchmarks during training or merge with the base weights.

### Q: Design an on-prem deployment of an open-weight model for a European bank that cannot send data to any external API. {design}
*Asked at: Mistral AI (AI System Design)*

On-prem Kubernetes cluster with GPUs, vLLM/TGI serving with quantized open weights, internal gateway with auth and audit logs, local vector DB and embedding models, no outbound traffic, secrets and encryption, monitoring, model update process via signed artifacts, and a compliance review.

### Q: Design a token-based rate limiter for a multi-tenant LLM API. Implement the core, then tell me what changes when it's distributed. {design}
*Asked at: Cohere (Coding and Data Structures)*

Implement a token bucket per tenant: refill by elapsed time, deduct estimated tokens, reject when empty. Distributed: keep buckets in Redis with atomic Lua scripts (or sharded counters), handle clock skew, burst allowances, fairness between tenants, and eventual consistency trade-offs.

### Q: You have an embedding model and a reranker. Why sell both? Design the two-stage retrieval pipeline and tell me when the reranker earns its latency. {scenario}
*Asked at: Cohere (RAG and Retrieval)*

Retrieval (embeddings) gives fast, broad recall over millions of documents; the reranker (cross-encoder) scores the top 50-100 candidates more accurately. The reranker earns its latency when the top-k precision matters, the queries are complex or the corpus is noisy.

### Q: An enterprise wants semantic search over ~100M documents but is balking at vector-index cost. Walk me through embedding compression options and the maths. {scenario}
*Asked at: Cohere (RAG and Retrieval)*

Options: smaller dimensions (Matryoshka), int8 or binary quantization (4-32x smaller), product quantization, disk-based indexes (DiskANN) and storing fewer chunks. Math: 100M x 1024 floats x 4 bytes = 400 GB; binary at 1024 bits = 12.5 GB. Rescore top candidates with full vectors to retain quality.

### Q: A customer 10x'd their indexed documents and reports answer quality “got noticeably worse.” Drive the investigation. {scenario}
*Asked at: Cohere (RAG and Retrieval)*

Check what changed: index growth, chunking, embedding drift, duplicates, retrieval recall@k drop, ANN parameters, noisy documents, and metadata filters. Measure on a fixed eval set, then fix with hybrid search, reranking, better filters, larger k plus rerank, or index tuning.

### Q: Design an agent that automates an enterprise workflow, say, drafting RFP responses from internal documents and a CRM. What does “enter-prise-grade” add? {design}
*Asked at: Cohere (Agents and Tool Use)*

Pipeline: parse the RFP, retrieve answers from approved documents and CRM data, draft with citations, review by humans, and learn from edits. Enterprise-grade adds SSO, permissions, audit logs, data residency, approvals, versioning and evaluation.

### Q: A bank wants the whole stack (model, RAG, agents) deployed air-gapped on their own GPUs. What actually changes versus your SaaS? {design}
*Asked at: Cohere (AI System Design)*

Everything must run inside the customer environment: no external API dependencies, offline model and package updates, self-hosted vector DB, monitoring, identity, and secrets; hardware sizing, upgrades, support processes and compliance documentation replace SaaS conveniences.

### Q: An enterprise customer wants to deploy your RAG system but has no labelled data. How do you evaluate it before and after launch? {scenario}
*Asked at: Cohere (Evaluation and Observability)*

Generate synthetic questions from documents (verified by humans), have domain experts label a small set, use LLM judges for faithfulness and relevance, measure retrieval metrics where possible, run shadow mode, then monitor user feedback and expand the golden set after launch.

### Q: Tell me about a time you owned an ambiguous problem end-to-end without much direction. {scenario}
*Asked at: Cohere (Behavioral and Culture)*

Use STAR: the ambiguous problem, how you defined scope and success, gathered information, made decisions and handled stakeholders, and the result and lessons.

### Q: Walk me through DeepSeekMoE. How is it different from a standard top-2 MoE like Mixtral? {scenario}
*Asked at: DeepSeek (LLM Internals and Architecture)*

DeepSeekMoE uses many fine-grained experts (more, smaller experts) so combinations are more flexible, plus shared experts that always run to capture common knowledge, reducing redundancy among routed experts. Standard top-2 MoE has fewer, bigger experts and no shared experts.

### Q: How do you build a training dataset without triggering model collapse when much of your data is synthetic? {scenario}
*Asked at: DeepSeek (Fine-Tuning, Post-Training and Alignment)*

Keep a base of real human data, filter synthetic data with verifiers and quality scores, ensure diversity (temperature, prompts, multiple teachers), limit the synthetic share, avoid recursive training on own outputs without filtering, and check for loss of tail behavior.

### Q: DeepSeek claims frontier-class results at a fraction of the usual training cost. If an interviewer asks “how is that even possible,” what is your structured answer? {scenario}
*Asked at: DeepSeek (Behavioral and Culture)*

Structured answer: efficient architecture (MoE with small active parameters, MLA, MTP), FP8 training, engineering for communication overlap and utilization, high-quality data and training recipe, cheaper hardware pricing assumptions, and note that reported costs often exclude research and ablations.

### Q: Walk me through why you would disaggregate prefill and decode onto separate machines, as Mooncake does. What does that buy you and what does it cost? {scenario}
*Asked at: Moonshot AI (Kimi) (Inference, Serving and GPU Performance)*

Prefill is compute-bound and decode is memory-bound, so separating them lets each use its optimal hardware and batching without interference, improving throughput and tail latency. The cost is KV cache transfer between machines, scheduling complexity and network bandwidth.

### Q: Design AutoGLM end to end: a cloud service letting users delegate multi-step phone tasks (“order my usual coffee”) to an autonomous agent. Architecture and failure modes. {design}
*Asked at: Zhipu AI (GLM) (AI System Design)*

Mobile client -> auth -> task service -> planner/agent running in cloud with virtual phone or device farm -> action loop (screenshot, decide, act) -> confirmation for sensitive actions. Failure modes: UI changes, login walls, CAPTCHAs, timeouts, partial completion, wrong purchases and privacy issues.

### Q: Alibaba open-sources Qwen under Apache 2.0 while running a commercial cloud business. Walk me through the strategy, and tell me about an ambiguous technical decision you owned end to end. {scenario}
*Asked at: Alibaba (Qwen) (Behavioral and Culture)*

Open weights build adoption, ecosystem and trust, drive demand for Alibaba Cloud services (hosting, fine-tuning, enterprise features) and attract talent. Then tell a STAR story of an ambiguous technical decision: options, trade-offs, decision, results.

### Q: Design cross-lingual RAG: the knowledge base is in English and Hindi, but users ask in Tamil, Telugu or transliterated Hinglish. {design}
*Asked at: Sarvam AI (RAG and Retrieval)*

Detect language and transliteration, normalize Hinglish to a common representation, use multilingual embeddings or translate queries to English, retrieve from English and Hindi documents, answer in the user's language with citations, and evaluate per language.

### Q: Design a real-time voice agent for a citizen helpline in Hindi and three regional languages, targeting sub-250 ms perceived latency over a phone line. {design}
*Asked at: Sarvam AI (AI System Design)*

Pipeline: telephony (SIP) -> streaming ASR -> LLM with RAG and tools -> streaming TTS, with VAD and barge-in, language ID, edge deployment for latency, filler phrases, fallbacks to human agents and a latency budget of about 250 ms per perceived turn.

### Q: A state agency wants to move a paper-and-call-centre welfare-scheme service onto a multilingual assistant, on-prem for data residency. How do you scope and ship it? {scenario}
*Asked at: Sarvam AI (Applied and Forward-Deployed Scenarios)*

Scope: map the services and languages, data residency requirements and volumes. Build an on-prem stack with ASR, LLM, TTS, RAG over scheme documents, human escalation and audit logs, pilot in one district, measure resolution rate and accuracy, then scale with training and monitoring.
