---
track: aiengineering
slug: company-big-tech
title: Company-wise: Big Tech AI Organizations
mono: BigTech
prefix: BT
order: 16
summary: Reported interview questions from Microsoft, Amazon (AWS), Apple, NVIDIA, Tesla, Consumer-Scale ML Companies.
---
## Beginner

### Q: What are the differences between L1 and L2 regularization in logistic regression? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

L1 (lasso) adds absolute weights, producing sparse solutions and built-in feature selection. L2 (ridge) adds squared weights, shrinking all weights smoothly and handling collinearity. L1 is not differentiable at zero; elastic net combines both.

### Q: What is Maximum Likelihood Estimation and how does it differ from Bayesian inference? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

MLE finds the parameters that maximize the likelihood of the observed data (a point estimate). Bayesian inference combines the likelihood with a prior to get a posterior distribution over parameters; MAP is the posterior mode. With lots of data they converge.

## Intermediate

### Q: A Copilot chat feature has a p95 budget of 3 seconds to first useful content. Where does the time go, and how do you cut it? {theory}
*Asked at: Microsoft (Inference, Serving and GPU Performance)*

Break the budget into network, auth/retrieval, prompt assembly, prefill, first-token decode and streaming. Cuts: stream partial content early, parallelize retrieval and tool calls, shorten prompts, cache prefixes, use a smaller model for routing or first drafts, warm connections and reduce queueing.

### Q: Estimate the annual serving cost of adding an LLM summary feature for 100 million weekly active users, and how you'd cut it by 10x. {theory}
*Asked at: Microsoft (Inference, Serving and GPU Performance)*

Cost = users x requests per week x tokens x price. Example: 100M users x 2 summaries/week x 2K tokens = 400B tokens/week; at a blended cost per million tokens this is millions per year. 10x savings: route to a small distilled model, cache summaries, summarize only on demand, shorten inputs, batch, quantize and apply prompt caching.

### Q: How would you evaluate a meeting-summarisation feature before shipping it to a hundred million users? {theory}
*Asked at: Microsoft (Evaluation and Observability)*

Offline: a golden set of meetings with human-written summaries, rubric scoring (faithfulness, coverage, action items), LLM judges calibrated with human labels, hallucination checks and speaker attribution tests. Then dogfood, staged rollout with feedback, and monitoring of edits and thumbs.

### Q: What is the closed-form solution of linear regression, and when do you use gradient descent instead? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Closed form: w = (X^T X)^{-1} X^T y (the normal equation). Use gradient descent when features are many (matrix inversion is O(d^3)), the data does not fit in memory, X^T X is singular/ill-conditioned or when you need online or regularized updates.

### Q: Write the loss function for logistic regression and prove it has a global minimum. {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Loss: L = -sum [y log p + (1-y) log(1-p)] with p = sigmoid(w.x). It is convex because the Hessian X^T D X (D = p(1-p)) is positive semi-definite, so any local minimum is global (unique if X has full rank; with separable data the minimum is approached at infinity).

### Q: How is KL divergence loss different from cross-entropy loss? And from contrastive loss? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

KL(P∥Q) measures divergence between distributions; cross-entropy = entropy + KL, so with fixed P they have the same gradients. Contrastive loss works on pairs/sets of examples, pulling positives together and pushing negatives apart in embedding space, rather than matching label distributions.

### Q: How do bagging and boosting differ? What is the computational difference between XGBoost and Random Forest? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Bagging trains models independently on bootstrap samples and averages them (reduces variance, parallelizable). Boosting trains models sequentially to fix prior errors (reduces bias, more sensitive to noise). Random Forest is parallel bagging of deep trees; XGBoost builds shallow trees sequentially with gradient and regularization.

### Q: Explain the bias-variance trade-off, cross-validation, and the curse of dimensionality. {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Bias-variance: bias is systematic error and variance is sensitivity to data; tune complexity to balance. Cross-validation splits data into folds to estimate generalization. Curse of dimensionality: in high dimensions data becomes sparse and distances less meaningful, so models need more data or dimensionality reduction.

### Q: How do GRU cells work, and how do they address the vanishing gradient problem? How does a BiLSTM work? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

A GRU has an update gate and a reset gate, letting it keep or overwrite memory; the additive path lets gradients flow, reducing vanishing gradients. A BiLSTM runs two LSTMs (forward and backward) and concatenates states to use past and future context.

### Q: What is Attention in machine learning models? What happens in a neural network if you remove all the hidden layers? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Attention lets a model weigh parts of the input by relevance to each output. Removing hidden layers turns the network into a linear (or generalized linear) model, which cannot learn nonlinear relationships.

### Q: Discuss precision, recall and F1: when would you prioritise one over the others? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Precision = TP/(TP+FP), recall = TP/(TP+FN), F1 is their harmonic mean. Prioritize precision when false positives are costly (spam filter), recall when misses are costly (disease screening, fraud), and F1 when you need balance on imbalanced data.

### Q: How do you handle data imbalance, collinearity, feature selection and regularization? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Imbalance: resampling, class weights, focal loss, threshold tuning, appropriate metrics (PR-AUC). Collinearity: remove or combine correlated features, use PCA or ridge. Feature selection: filters, L1, tree importance, recursive elimination. Regularization: L1/L2, dropout, early stopping.

### Q: Explain how you would design and evaluate an A/B test. What is a p-value and how do you interpret it here? {theory}
*Asked at: Amazon (AWS) (ML and DL Fundamentals)*

Define a hypothesis and one primary metric, compute sample size from effect size, power and variance, randomize users, run for full cycles, check guardrails and test with a t-test or z-test. A p-value is the probability of data at least this extreme if there is no true effect; it is not the probability the hypothesis is true.

### Q: Why did transformers displace RNNs for language modelling, and what exactly does the KV cache buy you at inference time? {theory}
*Asked at: Amazon (AWS) (LLM Internals and Architecture)*

Transformers train in parallel, capture long-range dependencies with attention and scale better, while RNNs are sequential and forget. The KV cache stores past keys/values so each new token needs only one attention step instead of recomputing the whole sequence.

### Q: A customer's Bedrock-hosted workload costs too much. Cut inference cost dramatically without unacceptable quality loss. {theory}
*Asked at: Amazon (AWS) (Inference, Serving and GPU Performance)*

Route simple requests to smaller models, enable prompt caching, shorten prompts and outputs, use batch inference for offline work, provisioned throughput for steady traffic, distill/fine-tune a smaller model, and cache repeated answers. Verify quality with evals before and after.

### Q: How would you decide an LLM-powered assistant is ready to launch to millions of customers? {theory}
*Asked at: Amazon (AWS) (Evaluation and Observability)*

Defined launch criteria: eval suites passing thresholds on quality, safety and latency, red-team results, load tests, monitoring and rollback, staged rollout with guardrail metrics, human escalation, and legal and privacy sign-off.

### Q: You need to run a ~3B-parameter language model on a phone with tight memory and power budgets. What changes versus serving the same model in a datacenter? {theory}
*Asked at: Apple (Inference, Serving and GPU Performance)*

Small memory and power force quantization (4-bit), small context, efficient runtimes on the NPU, KV cache reductions, short prompts, adapters instead of many models, thermal-aware scheduling, and fallback to the cloud for hard requests.

### Q: Estimate the KV-cache memory for a 3B on-device model at 4k context, and name the levers that shrink it. {theory}
*Asked at: Apple (Inference, Serving and GPU Performance)*

KV bytes per token = 2 x layers x kv_heads x head_dim x bytes. Example 3B: 28 layers, 8 KV heads, 128 dim, FP16: ~115 KB/token, so 4K tokens is ~0.47 GB. Levers: INT8/INT4 KV, GQA/MLA, shorter context, sliding window and eviction.

### Q: How would you improve an on-device model using signals from user devices without collecting user content? {theory}
*Asked at: Apple (Fine-Tuning, Post-Training and Alignment)*

Use on-device training or federated learning with secure aggregation and differential privacy, collect only aggregated feedback (accept/reject signals), use synthetic data and opt-in programs, and never upload raw content.

### Q: Here's a CUDA kernel that's 10x slower than expected. Without running it, what are the usual suspects, and how do you confirm each? {theory}
*Asked at: NVIDIA (Coding and Data Structures)*

Suspects: uncoalesced global memory accesses, bank conflicts, low occupancy, thread divergence, register spilling, excessive synchronization, poor data reuse, and launch overhead. Confirm with Nsight Compute (memory throughput, occupancy, warp stalls) and the roofline model.

### Q: Explain strategies to combat overfitting in tree-based classification models. {theory}
*Asked at: NVIDIA (ML and DL Fundamentals)*

Limit depth, minimum samples per leaf, pruning, ensembling (random forest with bagging), subsampling features and rows, early stopping in boosting, lower learning rate, regularization terms and cross-validation.

### Q: Summarize the differences and benefits of the Adam optimizer compared with other methods for neural-network image classification. {theory}
*Asked at: NVIDIA (ML and DL Fundamentals)*

Adam combines momentum with per-parameter adaptive learning rates (running averages of gradient and squared gradient with bias correction). It converges fast and needs little tuning, unlike SGD which can generalize better with careful tuning; AdamW fixes weight decay.

### Q: A network confuses pugs and pit bulls and some training labels are wrong. How do you modify the model and the data? {theory}
*Asked at: NVIDIA (ML and DL Fundamentals)*

Clean or relabel noisy labels (confident learning), use robust losses (label smoothing), gather more discriminative examples, increase resolution or fine-grained features, use class-weighting and augmentation, and evaluate with a clean validation set.

### Q: How do you evaluate a clustering model's effectiveness without pre-labelled groups? {theory}
*Asked at: NVIDIA (ML and DL Fundamentals)*

Use internal metrics: silhouette score, Davies-Bouldin and Calinski-Harabasz, stability under resampling, elbow method for k, and downstream task performance and human inspection of clusters.

### Q: What does TensorRT / TensorRT-LLM actually do to a model to make it faster, and when will it not help? {theory}
*Asked at: NVIDIA (Inference, Serving and GPU Performance)*

TensorRT-LLM compiles the model into an optimized engine: kernel fusion, FP8/INT4 quantization, optimized attention, in-flight batching, paged KV cache and tensor parallelism. It will not help when you are bottlenecked on network, tokenization, CPU preprocessing or unsupported ops, or the model is tiny.

### Q: How do you handle extreme class imbalance in rare-event detection (e.g. a child running into the road)? {theory}
*Asked at: Tesla (ML and DL Fundamentals)*

Oversample or synthesize rare events (simulation), mine hard cases from the fleet, use focal loss or class weights, evaluate with recall at fixed false-positive rates, and use scenario-based testing.

### Q: Explain how you would auto-label a fleet dataset and what quality controls you would put on it. {theory}
*Asked at: Tesla (ML and DL Fundamentals)*

Run a large offline model (multi-frame, future context) to generate labels, then verify with consistency checks across cameras/time, human review of uncertain samples, active learning, and measure label quality against a gold set.

### Q: Disengagement rate is a weak proxy. How would you actually measure whether an autonomy release is safer than the last one? {theory}
*Asked at: Tesla (Evaluation and Observability)*

Use miles per intervention at scale, scenario-based benchmarks, simulation with replay of fleet logs, shadow-mode comparison with human drivers, collision/near-miss rates normalized by exposure, and statistical tests with confidence intervals.

### Q: How would you fuse camera, radar and IMU inputs into a single perception stack, and where would you fuse them? {theory}
*Asked at: Tesla (Multimodal, Speech and Voice AI)*

Fuse at feature level where possible: camera gives semantics, radar gives velocity/range robust in weather, IMU gives ego-motion. Use timestamp synchronization, calibration, a BEV representation, and late fusion fallback for redundancy.

### Q: Explain position bias in ranking data and how you would debias training. {theory}
*Asked at: Consumer-Scale ML Companies (ML and DL Fundamentals)*

Items shown higher get more clicks regardless of relevance. Debias by logging position, using inverse propensity weighting, position as a feature at training (set to default at serving), randomization experiments and click models.

### Q: How do you design a feature store, and what causes training/serving skew? {theory}
*Asked at: Consumer-Scale ML Companies (ML and DL Fundamentals)*

A feature store holds one definition of features with an offline store (training, point-in-time correct) and online store (low-latency serving). Training/serving skew arises from different code paths, time leakage, stale features and missing values; avoid with shared transformations and monitoring.

## Experienced

### Q: Implement “top-k most frequent search queries” over a large query log, then tell me what breaks when the log becomes an unbounded stream across many machines. {coding}
*Asked at: Microsoft (Coding and Data Structures)*

Count queries in a hash map and use a min-heap of size k, or Counter.most_common(k) for the log. At unbounded scale exact counts do not fit: use a Count-Min Sketch or Space-Saving per machine, shard by key hash, merge sketches centrally, and use time windows for recency.

```python
import heapq
from collections import Counter
def topk(queries, k):
    c = Counter(queries)
    return heapq.nlargest(k, c.items(), key=lambda x: x[1])
```

### Q: Low-level design: sketch the classes and interfaces for the tool-calling layer of an agent host, where tools can come from native code, an OpenAPI spec, or an MCP server. {coding}
*Asked at: Microsoft (Coding and Data Structures)*

Define a Tool interface (name, description, JSON schema, invoke) with adapters: NativeTool (wraps a function), OpenApiTool (generates tools from the spec and makes HTTP calls) and McpTool (talks to an MCP server). A ToolRegistry handles discovery, validation, permissions, timeouts and error mapping; the agent loop only sees the interface.

```python
class Tool(ABC):
    name: str; schema: dict
    @abstractmethod
    def invoke(self, args): ...
class Registry:
    def __init__(self): self.t = {}
    def add(self, tool): self.t[tool.name] = tool
    def call(self, name, args): validate(args, self.t[name].schema); return self.t[name].invoke(args)
```

### Q: Find the top-K most frequent items in a high-volume event stream with bounded memory. {coding}
*Asked at: Amazon (AWS) (Coding and Data Structures)*

Use a Count-Min Sketch or Space-Saving algorithm with a heap of the top K; update per event in O(1), merge across shards, and trade accuracy for memory.

```python
class SpaceSaving:
    def __init__(self, k): self.k, self.c = k, {}
    def add(self, x):
        if x in self.c or len(self.c) < self.k: self.c[x] = self.c.get(x, 0) + 1
        else:
            m = min(self.c, key=self.c.get); n = self.c.pop(m); self.c[x] = n + 1
```

### Q: Divide two integers without using multiplication, division or modulo. Find the number of connected components in a graph. Check balanced parentheses. {coding}
*Asked at: Amazon (AWS) (Coding and Data Structures)*

Divide: repeated doubling with shifts and subtraction. Components: DFS/BFS or union-find. Balanced parentheses: stack with matching pairs.

```python
def balanced(s):
    pair, st = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in "([{": st.append(ch)
        elif ch in pair:
            if not st or st.pop() != pair[ch]: return False
    return not st
```

### Q: Implement the block manager for a paged KV cache: allocate, append, free, and copy-on-write prefix sharing. {coding}
*Asked at: NVIDIA (Coding and Data Structures)*

Fixed-size blocks in a pool, a free list, and a block table mapping sequences to blocks. Allocate on demand, append tokens filling the last block, free by decrementing ref counts, and copy-on-write when a shared prefix block is modified.

```python
class BlockMgr:
    def __init__(self, n): self.free, self.ref, self.table = list(range(n)), {}, {}
    def alloc(self, seq):
        b = self.free.pop(); self.ref[b] = 1; self.table.setdefault(seq, []).append(b); return b
    def fork(self, src, dst):
        self.table[dst] = list(self.table[src])
        for b in self.table[dst]: self.ref[b] += 1
    def cow(self, seq, i):
        b = self.table[seq][i]
        if self.ref[b] > 1:
            self.ref[b] -= 1; nb = self.free.pop(); self.ref[nb] = 1; self.table[seq][i] = nb; return nb
        return b
    def release(self, seq):
        for b in self.table.pop(seq):
            self.ref[b] -= 1
            if self.ref[b] == 0: self.free.append(b)
```

### Q: Implement non-maximum suppression. Then vectorise it. {coding}
*Asked at: Tesla (Coding and Data Structures)*

Sort boxes by score, repeatedly keep the best and remove boxes with IoU above a threshold. Vectorize IoU computation with numpy so each iteration compares one box with all remaining boxes.

```python
import numpy as np
def nms(b, s, thr=0.5):
    x1, y1, x2, y2 = b.T; area = (x2-x1)*(y2-y1); o = s.argsort()[::-1]; keep = []
    while o.size:
        i = o[0]; keep.append(i)
        xx1 = np.maximum(x1[i], x1[o[1:]]); yy1 = np.maximum(y1[i], y1[o[1:]])
        xx2 = np.minimum(x2[i], x2[o[1:]]); yy2 = np.minimum(y2[i], y2[o[1:]])
        inter = np.clip(xx2-xx1, 0, None) * np.clip(yy2-yy1, 0, None)
        iou = inter / (area[i] + area[o[1:]] - inter)
        o = o[1:][iou <= thr]
    return keep
```

### Q: Write an efficient ring buffer for high-rate sensor data with a fixed memory budget. {coding}
*Asked at: Tesla (Coding and Data Structures)*

Preallocate a fixed array with head and tail indexes, overwrite the oldest data when full, use power-of-two size with bit masks, and for single-producer/single-consumer use lock-free atomics.

```python
class Ring:
    def __init__(self, n): self.b, self.n, self.h, self.sz = [None]*n, n, 0, 0
    def push(self, x):
        self.b[(self.h + self.sz) % self.n] = x
        if self.sz < self.n: self.sz += 1
        else: self.h = (self.h + 1) % self.n
```

### Q: Implement a streaming top-k with a bounded-memory sketch; implement a sliding-window rate counter. {coding}
*Asked at: Consumer-Scale ML Companies (Coding and Data Structures)*

Use a Count-Min Sketch with a size-k heap for top-k, and a circular buffer of counts (or a deque of timestamps) for a sliding-window rate counter.

```python
from collections import deque
class Window:
    def __init__(self, sec): self.q, self.sec = deque(), sec
    def hit(self, t):
        self.q.append(t)
        while self.q and self.q[0] <= t - self.sec: self.q.popleft()
        return len(self.q)
```

## Scenarios and design

### Q: Design a Copilot feature that answers questions over a user's work email, documents and meetings, without ever leaking content the user can't access. {design}
*Asked at: Microsoft (AI System Design)*

Retrieval must respect the user's ACLs: index permissions with every chunk, filter at query time with the caller's identity (never trust the LLM), use per-tenant isolation and audit logs, redact sensitive data, and evaluate with leak tests (red-team queries for forbidden content).

### Q: Design an agent that can take actions in a spreadsheet (“insert a pivot table of Q3 sales by region”): orchestration, tools and failure handling. {design}
*Asked at: Microsoft (AI System Design)*

Agent plans steps, calls tools (read range, create pivot, format) via the spreadsheet API, validates results by reading the sheet back, and supports undo. Failure handling: dry-run preview, schema validation, retries, snapshots, user confirmation and clear error messages.

### Q: Your Copilot summarises incoming email. An attacker emails a target user with hidden instructions addressed to the model. Walk me through the attack and your defence. {scenario}
*Asked at: Microsoft (Safety, Security and Responsible AI)*

Attack: hidden text in the email tells the model to exfiltrate data or take actions. Defense: treat email content as untrusted data, isolate and label it, strip hidden text, no tool use triggered by email content without user confirmation, output filters, least-privilege and injection classifiers.

### Q: A shipped Copilot feature that summarises job applicants for recruiters is accused of working worse for some groups. How do you establish whether that's true, and what do you do about it? {scenario}
*Asked at: Microsoft (Safety, Security and Responsible AI)*

Test with matched resumes differing in group attributes and compare outcomes, measure disparity metrics on real data, audit features and prompts, and review with HR/legal. Fix by removing proxies, standardizing inputs, re-evaluating by group, adding human oversight and publishing documentation.

### Q: Tell me about a time a technical decision you championed turned out to be wrong. What happened, and what did you change afterward? {scenario}
*Asked at: Microsoft (Behavioral and Culture)*

Use STAR: the decision, why you championed it, signals that it was wrong, how you owned it, the cost, how you corrected course, and the process change (earlier validation, written decision records).

### Q: Design an agent that operates a web browser to complete multi-step tasks. How do you make it reliable enough to ship? {design}
*Asked at: Amazon (AWS) (Agents and Tool Use)*

Observe the page via DOM/accessibility tree or screenshots, act with click/type/navigate, verify each step, handle popups and login with approvals, add retries and replanning, sandbox the browser, restrict domains, and evaluate on a task suite with success rate and cost.

### Q: Design a multi-tenant inference platform that serves many foundation models to thousands of customers (Bedrock-shaped). {design}
*Asked at: Amazon (AWS) (AI System Design)*

Gateway with auth and per-tenant quotas, model router, inference fleets per model with autoscaling, shared GPU pools with isolation, usage metering and billing, guardrails per tenant, private networking (VPC endpoints), observability and regional redundancy.

### Q: How would you design a recommendation system to suggest books to users? How would you model a warehouse inventory problem? {design}
*Asked at: Amazon (AWS) (AI System Design)*

Books: collaborative filtering and content embeddings (genre, author, text), two-stage retrieval and ranking, cold-start via metadata, diversity and offline/online evaluation. Warehouse inventory: forecast demand per item, set reorder points and safety stock (newsvendor or stochastic optimization), consider lead times and costs.

### Q: Tell me about a time you disagreed with your team's technical direction. What did you do? (Have Backbone; Disagree and Commit) {scenario}
*Asked at: Amazon (AWS) (Behavioral and Culture)*

Use STAR: you voiced your concern with data and alternatives, listened to the other side, then committed fully to the decision when the team chose differently, and what the outcome was.

### Q: Tell me about your most significant failure. What happened, and what did you change afterward? {scenario}
*Asked at: Amazon (AWS) (Behavioral and Culture)*

Choose a real failure with real impact, take ownership, explain root cause, fix, and the mechanism you added so it cannot recur (tests, reviews, monitoring).

### Q: Tell me about a time you saw an opportunity to do something bigger than the initial scope. (Think Big) {scenario}
*Asked at: Amazon (AWS) (Behavioral and Culture)*

Describe how you noticed a larger opportunity beyond the assignment, validated it (data, customer interviews), proposed it, delivered incrementally and measured the larger impact.

### Q: Time-to-first-token for your on-device feature is 1.8 s. Walk me through diagnosing and fixing it. {scenario}
*Asked at: Apple (Inference, Serving and GPU Performance)*

Break down TTFT: model load, prompt tokenization, prefill compute, memory bandwidth, scheduler delays. Fixes: keep the model resident and warm, shorten prompts, prefix cache, quantize, use the NPU, chunk prefill, reduce context and precompute static prompt state.

### Q: Your on-device model must emit valid, schema-conforming tool calls. How do you guarantee validity rather than hope for it? {scenario}
*Asked at: Apple (Agents and Tool Use)*

Use constrained decoding (grammar or JSON schema) so only valid tokens are allowed, validate and repair outputs, give the schema in the prompt, fine-tune for the format and fall back to retry.

### Q: You have one on-device base model but a dozen features: summarization, rewriting, reply suggestions, tone adjustment. How do you specialise without shipping a dozen models? {scenario}
*Asked at: Apple (Fine-Tuning, Post-Training and Alignment)*

Use LoRA adapters per feature on a shared base model, loaded dynamically at runtime, with small adapter sizes (MBs). Quantize adapters too and share common prompts and evals per feature.

### Q: Design the routing layer that decides whether a user request is handled on-device, by a first-party server model, or by a third-party model. {design}
*Asked at: Apple (AI System Design)*

A router classifies the request by complexity, privacy sensitivity and capability needs: simple/private tasks go on-device, heavy tasks go to first-party private cloud, and open-ended world-knowledge tasks to third-party models with explicit user consent. Use a fast classifier, fallbacks and logging without content.

### Q: A user says “send Maya the photos from Saturday's hike.” Design the on-device path from that utterance to a structured app action with resolved parameters. {design}
*Asked at: Apple (AI System Design)*

ASR text -> intent classification -> entity extraction (Maya, photos, Saturday, hike) -> resolve contacts and date to a photo query (on-device photo index with date and scene) -> create structured action (share photos with Maya) -> confirm with the user -> execute via app intents.

### Q: You're shipping notification summarization to hundreds of millions of users in 30+ locales, and you cannot log user content. Design the evaluation and regression-detection story. {scenario}
*Asked at: Apple (Evaluation and Observability)*

Use synthetic and consented test sets per locale, human rater evaluation on opt-in data, LLM judges, on-device privacy-preserving metrics (aggregate counts, edit/dismiss rates with differential privacy), canary releases and regression tests with fixed prompts.

### Q: Tell me about a time you had to make progress with incomplete information: you couldn't be told the full context of what you were building. {scenario}
*Asked at: Apple (Behavioral and Culture)*

Use STAR: you made assumptions explicit, asked precise questions within allowed limits, built flexible interfaces, validated early with small deliverables and adapted when more context arrived.

### Q: A model runs fine in FP32 but produces garbage after conversion to FP16. Debug it. {scenario}
*Asked at: NVIDIA (Coding and Data Structures)*

Likely overflow/underflow (values above 65504, tiny gradients), unstable ops (softmax, layer norm, large activations). Debug by comparing layer outputs FP32 vs FP16, finding where NaN/Inf first appear, keeping sensitive ops in FP32, using BF16, scaling inputs and enabling mixed precision with loss scaling.

### Q: You want to serve a 70B-parameter model on a single 80 GB GPU. Walk me through whether it fits and what single-stream tokens/sec you'd expect. {scenario}
*Asked at: NVIDIA (Inference, Serving and GPU Performance)*

70B at FP16 needs ~140 GB, INT8 ~70 GB, INT4 ~35 GB. INT8 barely fits 80 GB with almost no room for KV cache, so INT4 is realistic. Decode is bandwidth-bound: H100 with 3.35 TB/s reading ~35 GB per token gives at most ~95 tokens/s theoretical, in practice 40-70 tokens/s single-stream.

### Q: Design the parallelism strategy for serving a 405B-parameter dense model. TP, PP, EP: what goes where and why? {design}
*Asked at: NVIDIA (Inference, Serving and GPU Performance)*

405B needs ~810 GB in FP16 (more than 8x80GB), so use FP8 (~405 GB) on 8xH100/H200 with tensor parallelism inside a node (fast NVLink), pipeline parallelism across nodes if more is needed (less communication), and expert parallelism only for MoE (not applicable to dense models).

### Q: Design a podcast search engine with transcript indexing. / Design a recommendation algorithm for type-ahead search. {design}
*Asked at: NVIDIA (AI System Design)*

Podcast search: audio -> ASR with speaker diarization -> chunk by topic with timestamps -> index in BM25 and embedding stores -> hybrid search and rerank -> jump to the timestamp. Type-ahead: prefix trie or n-gram index of popular queries with ML ranking on popularity, personalization and recency, served in under 50 ms.

### Q: A customer's LLM chatbot on 8 GPUs is “too slow and too expensive.” You have one week with them. What do you do? {scenario}
*Asked at: NVIDIA (Applied and Forward-Deployed Scenarios)*

Week plan: profile (GPU utilization, batching, latency breakdown), measure workload, apply quick wins (TensorRT-LLM or vLLM, continuous batching, FP8 quantization, prefix caching, shorter prompts), consider smaller or distilled models, add autoscaling, and re-measure cost per request.

### Q: Describe a time you dealt with conflicting priorities or stakeholder feedback. What would your current manager say about you? {scenario}
*Asked at: NVIDIA (Behavioral and Culture)*

Use STAR: how you clarified priorities with stakeholders, traded off scope, communicated clearly, and delivered. For the manager question, give an honest, specific strength and growth area.

### Q: How would you design the neural network architecture for multi-camera 3D object detection without lidar? {design}
*Asked at: Tesla (ML and DL Fundamentals)*

Shared backbone per camera, lift features to bird's-eye-view (BEV) with transformer cross-attention and camera geometry (BEVFormer-style), fuse across time for motion and occupancy, and use multi-task heads (3D boxes, depth, lanes). Train with auto-labeled data and depth supervision.

### Q: How would you detect and handle distribution shift between fleet data and your training set? {scenario}
*Asked at: Tesla (ML and DL Fundamentals)*

Compare fleet and training feature distributions (embeddings, KL/MMD), monitor model confidence and error rates by scenario, trigger data collection for novel conditions, retrain on new slices, and use shadow-mode evaluation.

### Q: The onboard compute budget is fixed. Walk me through quantizing and pruning a vision model without losing recall on small objects. {scenario}
*Asked at: Tesla (Inference, Serving and GPU Performance)*

Use QAT or calibrated INT8, structured pruning with fine-tuning, distillation from a larger model, and keep high-resolution features or specialized heads for small objects. Evaluate recall by object size and run latency tests on the actual chip.

### Q: Design the data engine: fleet triggers → upload → labelling → retraining → shadow-mode validation → release. {design}
*Asked at: Tesla (AI System Design)*

Fleet triggers identify interesting events -> upload to the cloud -> auto-labeling plus human review -> dataset versioning -> retraining -> offline evaluation on regression suites -> shadow mode in cars -> staged rollout -> monitoring and new triggers.

### Q: Tell me about the most technically demanding thing you have shipped, and what you would do differently. {scenario}
*Asked at: Tesla (Behavioral and Culture)*

Pick a real project, explain the constraints, key technical decisions, results, what failed, and what you would do differently (earlier testing, simpler design, better monitoring).

### Q: Your offline metric improved but the online A/B did not. Enumerate the reasons this happens and how you would tell them apart. {scenario}
*Asked at: Consumer-Scale ML Companies (ML and DL Fundamentals)*

Reasons: offline-online mismatch (training/serving skew), distribution shift, position bias and feedback loops, metrics not tied to business value, novelty effects, interference, insufficient power, bugs in logging or features. Distinguish by checking feature parity, counterfactual replay, segment analysis and A/A tests.

### Q: Design the ETA prediction system for a ride-hailing marketplace. What features, what model, how do you serve it in <100 ms? {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Features: distance, route, time, traffic, weather, driver history, real-time speed. Model: gradient boosting or deep model predicting residual over a routing engine, trained on historical trips, served with cached routes, precomputed features and low-latency feature store in under 100 ms. Monitor error by segment.

### Q: Design a personalised feed ranking system with a two-stage candidate generation and ranking architecture. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Candidate generation retrieves hundreds from large pools (embeddings, follows, trending), then a ranking model scores them with rich features and multi-objective predictions, followed by re-ranking for diversity and rules. Serve with caching and run A/B tests.

### Q: Design a content recommendation system for a streaming catalogue, including cold-start for new titles and new users. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Hybrid: collaborative filtering and embeddings for known users, content-based features (genre, cast, text) for new titles, popularity and exploration (bandits) for cold-start, onboarding preferences for new users, and evaluation with watch time and retention.

### Q: Design “people you may know” / job-recommendation ranking at a professional network's scale. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Graph-based candidate generation (mutual connections, embeddings), two-stage ranking predicting accept/apply probability, trust and spam filters, diversity, fairness considerations, precomputation and online serving at scale.

### Q: Design dynamic pricing / surge for a two-sided marketplace and describe the feedback loops that can go wrong. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Forecast supply and demand per area/time, set prices via optimization with elasticity estimates and caps, smooth changes. Failure loops: price spikes causing demand drop and supply chasing, gaming by drivers, fairness complaints and oscillation.

### Q: Design a visual search system: user uploads an image, you return visually similar in-catalogue items. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Image embeddings with a CNN/ViT (CLIP-style), store in an ANN index (HNSW/IVF), retrieve nearest neighbors, rerank with attributes and visuals (color, category), add object detection for cropping and evaluate with click-through and relevance judgments.

### Q: Design a fraud-detection system with heavy class imbalance and an adversarial opponent. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Use features from transactions, graph and device signals, gradient boosting plus anomaly detection, handle imbalance with weights and sampling, use precision at fixed recall and review capacity, update quickly because attackers adapt, and keep humans and rules in the loop.

### Q: Design an LLM-powered customer-support assistant on top of an existing help centre, with escalation to humans. {design}
*Asked at: Consumer-Scale ML Companies (AI System Design)*

Retrieve from the help center with hybrid search, answer with citations, classify intent and confidence, escalate to a human on low confidence or sensitive topics (billing, complaints) with context, measure deflection and CSAT, and keep guardrails.

### Q: How do you monitor a deployed ranking model for drift, and what triggers a retrain? {scenario}
*Asked at: Consumer-Scale ML Companies (Evaluation and Observability)*

Monitor input feature distributions (PSI/KS), prediction distribution, calibration and business metrics, delayed ground truth metrics, and alerts. Trigger retraining on sustained drift, performance drops, or scheduled refresh; validate before deployment.

### Q: Tell me about a model you shipped that made a measurable business difference, and one that did not. {scenario}
*Asked at: Consumer-Scale ML Companies (Behavioral and Culture)*

Tell one success with a metric (revenue, retention) and your role, and one failure with root cause (data issue, wrong metric, product mismatch) and the lesson learned.
