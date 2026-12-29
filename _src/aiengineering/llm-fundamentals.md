---
track: aiengineering
slug: llm-fundamentals
title: LLM Fundamentals
mono: LLM
prefix: LM
order: 1
summary: How LLMs work: tokens, attention, decoding, training and architecture.
---
## Beginner

### Q: What are foundation models, and how have they changed AI engineering? {theory}
Foundation models are large models pre-trained once on broad data (text, code, images) and then adapted to many tasks via prompting, RAG or fine-tuning. They shifted AI engineering from training a model per task to choosing, prompting and wiring one general model into products.

**Real-world:** Instead of training a separate spam, sentiment and summary model, one GPT/Claude-class model does all three with different prompts.

```mermaid
flowchart LR
  A[Prompt] --> B[Tokenize + embed] --> C[Transformer blocks] --> D[Logits] --> E[Sample: temperature, top-p] --> F[Next token]
  F -->|append, repeat| C
```

### Q: What is a Large Language Model (LLM), and how does it work? {theory}
An LLM is a Transformer with billions of parameters trained to predict the next token on huge text corpora. At inference it reads the prompt, produces a probability distribution over the next token, samples one, appends it, and repeats until a stop condition.

**Real-world:** Autocomplete on your phone, scaled up millions of times, so it can write code and answer questions.

### Q: What is the Transformer architecture and how does it work? {theory}
The Transformer replaces recurrence with self-attention so every token can look at every other token in parallel. A stack of identical blocks (attention + feed-forward + residual + normalization) builds richer representations layer by layer.

**Real-world:** Parallel training on GPUs is why Transformers scaled where RNNs could not.

### Q: What are the key components of the Transformer architecture? {theory}
Token embeddings, positional information, multi-head self-attention, feed-forward network (FFN), residual connections, layer normalization, and a final output projection (softmax over vocabulary). Encoder-decoder models add cross-attention.

### Q: What is tokenization in LLMs? {theory}
Tokenization splits text into sub-word units (tokens) from a fixed vocabulary, which are mapped to integer IDs. It balances vocabulary size against sequence length and handles unseen words by breaking them into pieces.

**Real-world:** "unbelievable" -> "un", "believ", "able". Cost and context limits are counted in tokens, not words.

### Q: What is positional encoding, and why is it needed in Transformers? {theory}
Self-attention is order-blind, so the model needs explicit position information to know "dog bites man" differs from "man bites dog". Positional encodings (sinusoidal, learned, RoPE, ALiBi) inject token order.

### Q: What are embeddings? {theory}
Embeddings are dense numeric vectors representing tokens or text so that similar meanings are close in vector space. The model learns them during training; embedding models expose them for search and clustering.

**Real-world:** "refund" and "money back" land near each other, which powers semantic search.

### Q: What is self-attention, and how does it work in Transformers? {theory}
Self-attention lets every token compute a weighted mix of all other tokens in the same sequence, so context-dependent meaning emerges. Formula: softmax(QK^T / sqrt(d_k)) V.

**Real-world:** In "The bank of the river", attention links "bank" to "river" so it means shoreline, not money.

### Q: What is causal masking? {theory}
A causal mask blocks each token from attending to future tokens (sets those scores to -infinity before softmax). It enforces left-to-right generation so training matches inference and prevents cheating by peeking at the answer.

### Q: What are multi-head attention mechanisms? Why use multiple attention heads? {theory}
Multi-head attention runs several smaller attention operations in parallel, each with its own projections, and concatenates results. Different heads learn different relations (syntax, coreference, position) at the same cost as one big head.

### Q: What are Feed-Forward Networks in LLMs? {theory}
The FFN is a two-layer MLP applied to each token independently (expand ~4x, non-linearity, project back). It stores much of the model's factual knowledge and adds non-linear processing after attention mixes information across tokens.

### Q: What is SwiGLU, and why do modern LLMs use it? {theory}
SwiGLU is a gated FFN: output = (Swish(xW1) * xW3) W2. The gate lets the network filter information dynamically, giving better quality per parameter than ReLU/GELU FFNs; used in Llama, PaLM, Mistral.

### Q: What is Generative AI? {theory}
Generative AI creates new content (text, images, audio, code, video) by learning data distributions, as opposed to discriminative AI that classifies or predicts labels.

**Real-world:** Drafting an email, generating a product image, writing SQL from a plain-English request.

### Q: What is the context window in LLMs, and why does it matter? {theory}
The context window is the maximum number of tokens (prompt + output) the model can consider at once. It decides how much document, history and instruction you can provide, and affects cost and latency.

**Real-world:** A 200K window can hold roughly a 400-page book; a 4K window cannot hold one long contract.

### Q: What is temperature in the context of LLMs, and how does it affect output? {theory}
Temperature rescales logits before softmax. Low (0-0.3) makes output focused and deterministic; high (>1) flattens probabilities, giving diverse but riskier text.

**Real-world:** Use 0 for SQL generation or extraction; 0.7-1.0 for brainstorming or marketing copy.

### Q: What are logits, and how are they used in text generation? {theory}
Logits are the raw, unnormalized scores the model outputs for every token in the vocabulary. Softmax converts them to probabilities; sampling settings, logit bias and constrained decoding all operate on logits.

**Real-world:** Constrained JSON decoding masks logits of tokens that would break the schema.

### Q: What are stop tokens in LLMs, and how does an LLM know when to stop generating? {theory}
The model emits a special end-of-sequence token (EOS, e.g., endoftext or eot) when it predicts the response is complete; the serving layer stops generation upon seeing it or when max tokens is reached.

### Q: What is the difference between a stop token and a stop sequence? {theory}
A stop token is a single special vocabulary token the model was trained to emit. A stop sequence is a user-defined text string (like "\n\nUser:" or "###") checked by the serving layer, which halts generation when it appears.

**Real-world:** Stop sequences prevent an agent from hallucinating the next tool observation.

### Q: What are skip connections (residual connections) in Transformers? {theory}
A residual connection adds a layer's input to its output (y = x + F(x)). It lets gradients flow directly through deep stacks, stabilizes training of 100+ layer models and allows layers to learn small refinements.

### Q: What is KV cache, and how does it speed up inference? {theory}
During decoding, keys and values of previous tokens never change, so they are cached and reused instead of being recomputed. This turns per-token cost from O(n) recomputation into one new attention row, making generation far faster at the price of GPU memory.

### Q: What is model distillation, and how is it used with LLMs? {theory}
Distillation trains a small student model to mimic a large teacher's outputs (soft probabilities or generated reasoning), keeping much of the quality at a fraction of the cost and latency.

**Real-world:** DistilBERT, or a 7B model trained on a frontier model's reasoning traces to serve cheaply.

### Q: What is Mixture of Experts (MoE), and how does it work in models like Mixtral? {theory}
MoE replaces each FFN with many expert FFNs and a router that sends each token to the top-k (e.g., 2 of 8). Total parameters are large (knowledge capacity) but only a few are active per token, giving big-model quality at small-model compute. Mixtral 8x7B uses 8 experts with 2 active.

**Real-world:** Challenges: load balancing among experts and all experts still need to sit in memory.

### Q: What is the difference between dense and sparse models? {theory}
Dense models use all parameters for every token. Sparse models (e.g., MoE) activate only a subset per token, so compute per token is much lower than total parameter count. Sparse scales capacity cheaply but is more complex to train and serve.

### Q: What is Flash Attention? {theory}
Flash Attention computes exact attention in tiles that stay in fast on-chip SRAM, never materializing the full n x n score matrix in slow GPU memory. It is 2-4x faster and cuts memory from quadratic to linear with identical results.

### Q: What is Cross-Entropy Loss? {theory}
Cross-entropy loss measures how well predicted probabilities match the true next token: loss = -log(p of the correct token). Lower means the model assigns higher probability to the right answer; it is the standard LLM pre-training loss.

### Q: What is KL Divergence? {theory}
KL divergence measures how one probability distribution differs from another (not symmetric). Used in distillation (student vs teacher) and in RLHF/PPO/DPO to keep the tuned model close to the reference model.

### Q: What is perplexity in a language model? {theory}
Perplexity = exp(average cross-entropy); it is how "surprised" the model is by text, roughly the effective number of tokens it is choosing between. Lower is better, useful for comparing language models on the same data but not a measure of helpfulness.

### Q: What is Multi-Head Latent Attention (MLA), and how does it reduce the KV cache? {theory}
MLA (DeepSeek) compresses keys and values into a small latent vector per token and caches only that, reconstructing K/V when needed. It cuts KV cache by an order of magnitude while keeping quality closer to full MHA than GQA.

### Q: What is Mamba, and how does it compare to Transformers? {theory}
Mamba is a selective state space model: it processes sequences recurrently with input-dependent state updates, giving linear-time training/inference and constant memory per token. It is great for very long sequences, but pure Mamba is weaker at precise recall/copying, so hybrids (Jamba, Nemotron-H) mix Mamba and attention layers.

### Q: What is test-time compute, and how does it make LLMs give better answers? {theory}
Test-time compute means spending more computation during inference instead of only training: longer reasoning chains, sampling multiple answers and voting (self-consistency), tree search, or verifier-guided selection. Harder questions get more "thinking" and quality rises.

**Real-world:** Trade-off: higher latency and cost, so use it selectively.

### Q: What are Autoregressive Models? {theory}
Autoregressive models generate a sequence one element at a time, each conditioned on all previous elements: p(x) = product of p(x_t

**Real-world:** x_<t). GPT-style LLMs are autoregressive, which makes generation sequential and slower but very high quality.

### Q: What is Recursive Self-Improvement (RSI)? {theory}
RSI is the idea of an AI improving its own capabilities (writing better code, data, training recipes or agents), so each improvement speeds up the next. Today it exists in limited forms (self-generated training data, AI-assisted research and tuning) and raises safety and oversight questions.

### Q: What is model collapse, and why does training on AI-generated data cause it? {theory}
Model collapse happens when models are repeatedly trained on AI-generated data: rare patterns (tail of the distribution) vanish, errors compound and outputs become bland and less diverse. Prevent by keeping real human data, filtering and curating synthetic data, and mixing generations carefully.

## Intermediate

### Q: Inside ChatGPT: What Happens After You Hit Enter? {theory}
Your text is tokenized, embedded, passed through the Transformer layers (prefill), the first token is sampled, then tokens are generated one by one using the KV cache (decode) and streamed back through the API. Safety filters, system prompt, and conversation history are added around this core.

**Real-world:** Why you see a short pause, then words streaming: prefill first, then token-by-token decode.

### Q: Explain BPE (Byte Pair Encoding). {theory}
BPE starts with characters (or bytes) and repeatedly merges the most frequent adjacent pair into a new token until the vocabulary reaches a target size. Frequent words become single tokens; rare words split into pieces.

**Real-world:** Used by GPT models; byte-level BPE never fails on unknown characters or emojis.

### Q: Explain WordPiece and SentencePiece. {theory}
WordPiece (BERT) builds its vocabulary by merging pairs that maximize training-data likelihood, marking continuations with '##'. SentencePiece works directly on raw text (treating space as a symbol), is language-agnostic, and supports BPE or Unigram; used by Llama and T5.

**Real-world:** SentencePiece is handy for languages without spaces such as Japanese or Chinese.

### Q: Explain the Query(Q), Key(K), and Value(V) in attention. {theory}
Each token produces a Query (what I am looking for), a Key (what I contain) and a Value (what I give if selected). Attention scores = Q.K similarity, softmax turns them into weights, and the output is the weighted sum of Values.

**Real-world:** Like a library search: the query is your question, keys are book labels, values are book contents.

### Q: Why do we scale the dot product attention by √dₖ in the Transformer architecture? {theory}
Dot products grow with dimension d_k (variance ~ d_k), pushing softmax into saturated regions with tiny gradients. Dividing by sqrt(d_k) keeps scores in a stable range so training remains smooth.

### Q: Why is the first token slower than the rest in an LLM? {theory}
The first token requires prefill: processing the entire prompt in one pass (compute-heavy, attention over all tokens) and building the KV cache. Later tokens only process one token using cached keys/values. This is the "time to first token" vs "tokens per second" distinction.

### Q: Explain Top-p (nucleus) sampling and Top-k sampling. How do they differ? {theory}
Top-k samples only from the k most probable tokens. Top-p (nucleus) samples from the smallest set whose cumulative probability exceeds p. Top-p adapts to the distribution (few candidates when confident, more when uncertain), while top-k is fixed.

**Real-world:** Typical production setting: temperature 0.7, top-p 0.9.

### Q: What is the difference between open-source and closed-source LLMs? When would you choose one over the other? {theory}
Open models (Llama, Qwen, Mistral, DeepSeek) give control, privacy, on-prem hosting, fine-tuning and lower per-token cost at scale, but you run the infrastructure. Closed models (GPT, Claude, Gemini) usually lead in quality and are simple APIs but cost per token, with data leaving your boundary and vendor lock-in.

**Real-world:** Banks with data-residency rules often self-host open models; startups prototyping quickly use APIs.

### Q: What is the difference between encoder-only, decoder-only, and encoder-decoder Transformer architectures? {theory}
Encoder-only (BERT) reads the whole input bidirectionally: great for classification, embeddings. Decoder-only (GPT, Llama) is causal and generates text: today's default for LLMs. Encoder-decoder (T5, original Transformer) encodes input then generates output: strong for translation and summarization.

### Q: Estimate the KV cache memory needed to serve a large model. How does it constrain batch size and context length? {theory}
KV cache bytes per token = 2 (K and V) x layers x kv_heads x head_dim x bytes per value. Total = that x tokens x batch. For a 70B model with 80 layers, 8 KV heads, head_dim 128, FP16: ~0.33 MB/token, so a 32K-token request is ~10 GB, and 20 concurrent requests need ~200 GB. This memory, not compute, usually caps batch size and context length.

**Real-world:** Hence GQA, KV quantization and paged attention in production servers.

### Q: KV Cache Compression {theory}
KV cache compression reduces memory with quantization (INT8/FP8/4-bit), eviction of unimportant tokens (H2O, StreamingLLM), merging/pruning tokens, fewer KV heads (GQA/MLA), and offloading to CPU or disk. The goal is longer contexts and bigger batches with minimal quality loss.

### Q: How does DeepSeek-V4 work? {theory}
DeepSeek-V4 is an open-weight Mixture-of-Experts family (V4-Pro ~1.6T total / 49B active, V4-Flash ~284B / 13B active) built for 1M-token context. Key ideas: hybrid compressed sparse attention (CSA + HCA) that cuts KV cache to ~10% and per-token FLOPs to ~27% of V3.2 at 1M tokens, DeepSeekMoE, multi-token prediction, manifold-constrained hyper-connections (mHC) replacing plain residuals, and FP4/FP8 quantization.

**Real-world:** Interview angle: it shows long context is solved at architecture level, not only by serving tricks.

### Q: What is Grouped-Query Attention (GQA), and how does it differ from Multi-Head Attention (MHA)? {theory}
MHA gives every query head its own K and V. GQA groups query heads to share a smaller number of K/V heads (e.g., 64 query heads share 8). It shrinks the KV cache and speeds decoding with little quality loss; MQA is the extreme with one shared K/V head.

**Real-world:** Llama 3 and Mistral use GQA.

### Q: How does Sliding Window Attention work? {theory}
Each token attends only to the previous W tokens (a sliding window) instead of the full history. Cost becomes O(n x W) and cache stays bounded; information from far back still propagates indirectly through stacked layers.

**Real-world:** Used in Mistral 7B; often mixed with a few full-attention layers.

### Q: How do Attention Sinks work? {theory}
The first few tokens attract a large share of attention regardless of meaning ("sinks"). Keeping those sink tokens plus a recent window in the cache (StreamingLLM) lets models stream effectively unlimited text with stable output and fixed memory.

### Q: How does Linear Attention work? {theory}
Linear attention replaces softmax with a kernel feature map so attention can be re-ordered as phi(Q)(phi(K)^T V), giving O(n) cost and a fixed-size recurrent state. It is cheaper for long sequences but usually loses some recall precision.

### Q: How does Rotary Position Embedding (RoPE) work, and why is it preferred over learned positional embeddings? {theory}
RoPE rotates query and key vectors by an angle proportional to position, so their dot product depends on relative distance. It generalizes better than learned absolute embeddings, requires no extra parameters and extends to longer contexts with scaling tricks. Used by Llama, Qwen, Mistral.

### Q: How do LLMs extend their context window beyond the trained length (Position Interpolation, YaRN)? {theory}
Models trained at 4K-8K can be extended by rescaling positions: Position Interpolation squeezes new positions into the trained range; NTK-aware scaling and YaRN adjust frequencies per dimension, followed by a short fine-tune on long data. This gives 32K-1M windows cheaply.

### Q: Explain Layer Normalization {theory}
LayerNorm normalizes each token's features across the hidden dimension to mean 0 and variance 1, then applies a learned scale and shift. It stabilizes activations and speeds up training, independent of batch size.

### Q: Explain RMSNorm (Root Mean Square Layer Normalization) {theory}
RMSNorm drops mean-centering and divides only by the root mean square of the activations (times a learned scale). It is simpler and ~10-50% faster than LayerNorm with equal quality; used in Llama, Mistral and most modern LLMs.

### Q: Why do modern Transformers use Pre-LayerNorm (Pre-Norm) instead of Post-LayerNorm? {theory}
Pre-Norm normalizes before attention/FFN inside the residual branch, leaving a clean identity path for gradients. This makes very deep models train stably without careful warm-up. Post-Norm can give slightly better final quality but is fragile at depth.

### Q: What are scaling laws (Chinchilla), and how do they guide model size vs training data decisions? {theory}
Scaling laws show loss falls predictably with parameters, data and compute. Chinchilla found that for compute-optimal training, model size and training tokens should grow together (~20 tokens per parameter), so many earlier models were under-trained. In practice, teams now over-train smaller models for cheaper inference.

**Real-world:** Llama models are trained on far more than 20 tokens/param because inference cost dominates.

### Q: Transformers work on text, so can they also understand images? {theory}
Yes. A vision encoder (ViT) splits an image into patches and turns them into embeddings that are projected into the LLM's token space, so the Transformer processes image tokens like text tokens. Models like GPT-4o, Claude and LLaVA work this way.

### Q: Small Language Models (SLMs) {theory}
Small Language Models (0.5B-14B) are compact models that run on laptops, phones or a single GPU with low cost and latency. With good data and distillation they handle focused tasks well, and offer privacy and offline use.

**Real-world:** Phi, Gemma, Qwen-small, Llama-3B for on-device summarization or intent routing.

### Q: Large Reasoning Models (LRMs) {theory}
Large Reasoning Models are trained (usually with RL on verifiable rewards) to produce long internal chains of thought before answering, spending more compute at inference for math, code and planning. Examples: OpenAI o-series, DeepSeek-R1, Claude with extended thinking.

### Q: Jev and System One Models {theory}
Jev (from TypeSafe) is the first public "System One" model: instead of generating text, it makes fast structured decisions (route to a model, pick a tool, check if an answer is acceptable) and returns bounded choices or scores. System 1 = fast, intuitive decision; System 2 = slow, deliberate reasoning (normal LLMs). The idea is to use cheap System 1 models for routing and checks, and call System 2 models only when needed.

### Q: Explain the difference between autoregressive and masked language modeling. {theory}
Autoregressive (causal) LM predicts the next token from left context only, which suits generation. Masked LM (BERT) hides random tokens and predicts them using both left and right context, which suits understanding tasks (classification, embeddings) but not free-form generation.

### Q: Proximal Policy Optimization (PPO) {theory}
PPO is the RL algorithm classically used in RLHF. It updates the policy using a reward model's score while clipping the update ratio so the model cannot change too much per step, plus a KL penalty to the reference model. It needs a policy, a reference, a reward model and a value (critic) model, making it memory-heavy.

### Q: Direct Preference Optimization (DPO) {theory}
DPO skips the reward model and RL loop: it directly trains on pairs (preferred vs rejected answer) with a classification-style loss that raises the likelihood of preferred responses relative to a reference model. It is simpler, cheaper and more stable than PPO, though less flexible for online exploration.

**Real-world:** Common choice for aligning open models with preference data.

### Q: Group Relative Policy Optimization (GRPO) {theory}
GRPO (DeepSeek) removes the critic: for each prompt it samples a group of answers, scores them (e.g., with verifiable rewards), and uses each answer's reward relative to the group mean as the advantage. It is cheaper than PPO and well suited to reasoning training (DeepSeek-R1).

### Q: Recursive Language Models (RLMs) {theory}
RLMs let a model treat a long prompt as an external environment (e.g., a variable in a Python REPL). The model writes code to inspect slices and recursively calls itself on pieces, handling inputs far beyond its context window with quality comparable or better than compaction at similar cost.

**Real-world:** Research from MIT (Zhang, Kraska, Khattab).

### Q: Continual Learning in LLMs {theory}
Continual learning means updating a model with new knowledge/skills over time without retraining from scratch and without catastrophic forgetting of old abilities. Approaches: replay of old data, adapters/LoRA per domain, regularization, model merging, and retrieval/memory for facts that change.

### Q: How do Diffusion Language Models (DLMs) work? {theory}
Diffusion LMs start from a fully masked or noised sequence and iteratively denoise it, predicting many tokens in parallel over several refinement steps instead of left-to-right. This enables faster parallel generation and editing/infilling, but quality and tooling lag autoregressive LLMs.

### Q: How Does LLM Watermarking Work? {theory}
Watermarking embeds a statistical signal in generated text: at each step the vocabulary is pseudo-randomly split into "green" and "red" lists seeded by previous tokens, and green tokens get a small logit boost. A detector who knows the key counts green tokens and flags text if the rate is statistically high. Paraphrasing can weaken it.

### Q: How do RNNs and Transformers differ? {theory}
RNNs process tokens sequentially with a hidden state (slow to train, forget long-range info, vanishing gradients). Transformers use attention over all tokens in parallel (fast training, strong long-range modeling) but cost grows quadratically with length. Modern state-space models try to combine both.

## Scenarios and design

### Q: Walk me through what happens, step by step, in one forward pass of a decoder-only Transformer. {scenario}
Tokens become embeddings (+ position via RoPE); for each layer: normalize, compute Q/K/V, apply causal-masked attention, add residual, normalize, run FFN, add residual. After the last layer, a linear head gives logits for the next token, softmax gives probabilities, and a token is sampled.

**Real-world:** Prefill runs this for all prompt tokens at once; decode runs it for one new token at a time.

### Q: Compare greedy decoding, beam search, top-k, top-p, and temperature sampling. When does each fail? {scenario}
Greedy picks the argmax each step (repetitive, may miss better sequences). Beam search keeps N best paths (good for translation, bland and repetitive for chat). Top-k/top-p add randomness but can derail with a bad token. High temperature creates incoherence; low gives dull output. Choose by task: deterministic tasks use greedy/low temperature, creative tasks use top-p + moderate temperature.

### Q: Your LLM keeps ignoring your instructions. How do you make it follow structured output formats? {scenario}
Give a clear schema and examples, use native structured-output / JSON mode or function calling, apply constrained decoding (grammar or JSON schema), validate with Pydantic and retry with the error message, and keep temperature low. Put format rules at the end of the prompt and keep the prompt short and unambiguous.

### Q: Your LLM-powered tool hits the context window limit on long documents. How do you handle it? {scenario}
Chunk the document and summarize hierarchically (map-reduce), use RAG to pull only relevant parts, compress/compact history, or use a longer-context model. For whole-document reasoning, recursive approaches let the model inspect pieces programmatically.

**Real-world:** Contract review: extract clause-by-clause with retrieval, then synthesize.

### Q: Your LLM does not admit when it does not know the answer. How do you make it say "I don't know"? {scenario}
Explicitly allow abstention in the prompt, ground answers in retrieved context ("answer only from the context, else say you don't know"), require citations, add a confidence/verification step, use few-shot examples of refusals, and evaluate with unanswerable test questions.

### Q: Your LLM generates responses that are too verbose. How do you control response length? {scenario}
State length limits in the prompt ("max 3 sentences", "bullet list under 100 words"), set max_tokens, give a concise example, assign a style/role ("be terse") and use stop sequences. Measure average output tokens since verbosity directly drives cost.

### Q: Your LLM memorized proprietary training data and leaks it in responses. How do you prevent this? {scenario}
Deduplicate and scrub training data (remove PII, secrets), train with differential privacy or fewer epochs, add output filters/PII detectors, run extraction red-teaming, and avoid fine-tuning on sensitive data when retrieval with access control can serve it instead.

### Q: Your LLM coding assistant generates outdated code using deprecated libraries. How do you fix it? {scenario}
Models learn from old data. Provide current docs via RAG or in the prompt, pin library versions in the system prompt, give tool access (docs search, package index, run tests/linters), and add automated checks that flag deprecated APIs. Update by fine-tuning on recent code if needed.

**Real-world:** Coding agents run the compiler/tests to catch deprecated calls.

### Q: Your tokenizer splits important domain terms into meaningless subword pieces. How do you fix it? {scenario}
Add domain terms as new tokens (extend vocabulary and train embeddings), train a custom tokenizer on domain text, or continue pre-training. Short of that, use prompts with definitions and retrieval so the model understands the term even if it is fragmented.

**Real-world:** Drug names or part numbers split into 6 pieces waste tokens and hurt accuracy.

### Q: Your Transformer's KV cache grows too large during long sequence generation. How do you manage memory? {scenario}
Use GQA/MLA models, quantize the KV cache, apply paged attention (vLLM) to avoid fragmentation, sliding-window or eviction policies (sinks + recent tokens), prefix caching, offload to CPU, and summarize old context to cap length.

### Q: Your Transformer runs out of memory on long documents due to quadratic self-attention. How do you scale it? {scenario}
Use FlashAttention, sparse/sliding-window/linear attention, chunked processing with map-reduce or RAG, longer-context architectures (hybrids, Mamba), and sequence parallelism across GPUs. Often the right fix is not to feed the whole document at all.

### Q: Your distilled student model fails on the complex reasoning that the teacher model handled. How do you close the gap? {scenario}
Distill the reasoning, not just the answer: train on teacher chain-of-thought traces, use more and harder reasoning data, add rejection sampling with verification, apply on-policy distillation or RL after distillation, and route the hardest queries to the teacher.

### Q: After RLHF alignment, your LLM became safer but lost capability on hard tasks. How do you manage the alignment tax? {scenario}
Mix capability-preserving data during RLHF, add a KL penalty to stay near the base model, train separate reward signals for helpfulness and safety, use verifiable rewards for hard tasks, and regularly evaluate on capability benchmarks alongside safety ones. Safer prompts/guardrails can replace some alignment pressure.

### Q: Your RLHF-trained LLM is gaming the reward model instead of being genuinely helpful. How do you fix reward hacking? {scenario}
Use a stronger or ensemble of reward models, KL penalty to the reference policy, early stopping, refresh the reward model with fresh human preferences, add length normalization, and prefer verifiable rewards (tests, math checks) where possible. Inspect samples for exploits such as verbose answers or flattery.

### Q: Your chatbot loses context after 10 turns in a conversation. How do you maintain a long conversation context? {scenario}
Keep a rolling summary of old turns plus the last N verbatim, store key facts in long-term memory (vector store or key-value), retrieve relevant past turns, and put pinned instructions at the top. Track entities and user preferences explicitly.

### Q: Your chatbot fails when users switch topics mid-conversation. How do you handle topic switches? {scenario}
Detect intent shift (classifier or embedding distance), start a new topic thread or summary, drop irrelevant history from the prompt, and let the user return to the old thread via retrieval. Confirm ambiguity with a short clarifying question.

### Q: Your QA system always generates an answer even when no answer exists in the context. How do you detect unanswerable questions? {scenario}
Include an "unanswerable" option in prompts and training, score retrieval confidence and abstain below a threshold, use an NLI/entailment check between answer and context, and evaluate on datasets with unanswerable questions like SQuAD 2.0.

### Q: Your summarization system hallucinated facts not in the original article. How do you fix it? {scenario}
Ground the summary strictly in the text (extractive-first or constrained prompts), use chunked summarization with citations, run a factual-consistency check (NLI, QA-based or LLM judge) to flag unsupported claims, lower temperature, and fine-tune on faithful summaries.

### Q: Your text generation repeats phrases in long outputs. How do you fix repetition? {scenario}
Apply repetition/frequency/presence penalties, no_repeat_ngram_size, use top-p with moderate temperature, break long outputs into sections generated separately, and use a model trained with better long-form data. In RL tuning, add length and diversity checks.
