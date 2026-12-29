---
track: aiengineering
slug: fine-tuning
title: Fine-Tuning and Model Adaptation
mono: LoRA
prefix: FT
order: 5
summary: SFT, LoRA, RLHF, DPO, distillation and when to fine-tune.
---
## Beginner

### Q: What is fine-tuning, and when should you fine-tune an LLM? {theory}
Fine-tuning continues training a pre-trained model on your task data to change its behavior, style or skills. Fine-tune when prompting and RAG can't deliver consistent format/tone, you need a smaller cheaper model, or you have lots of quality examples.

**Real-world:** Training a small model to always output your company's ticket-classification JSON.

```mermaid
flowchart LR
  B[Base model] --> S[SFT] --> P[Preference tuning: DPO or RLHF] --> A[Aligned model]
  B -.->|LoRA adapters| S
```

### Q: What is LoRA (Low-Rank Adaptation), and how does it work? {theory}
LoRA freezes the base weights and learns two small low-rank matrices A and B so the update is W + BA (rank r, e.g., 8-64). Only A and B train, so memory is tiny and adapters (MBs) can be swapped per task or customer.

### Q: What is QLoRA, and how does it enable fine-tuning on consumer hardware? {theory}
QLoRA loads the base model in 4-bit (NF4), keeps LoRA adapters in higher precision, and uses paged optimizers and double quantization. A 65B model can then be fine-tuned on a single 48GB GPU and a 7B on a consumer 12-24GB card.

### Q: What is adapter-based fine-tuning? {theory}
Adapters insert small bottleneck layers (down-project, non-linearity, up-project) inside each Transformer block and train only them. They are modular and swappable but add a little inference latency, unlike LoRA which can be merged into the weights.

### Q: What is a reward model, and how is it trained? {theory}
A reward model is an LLM with a scalar head trained on human preference pairs (chosen vs rejected) using a Bradley-Terry loss so the chosen answer scores higher. It then scores new responses during RL.

### Q: What is Deep RL from Human Preferences, the paper that started RLHF? {theory}
Christiano et al. (2017, OpenAI/DeepMind) showed that an agent can learn complex behaviors from human comparisons of trajectory pairs instead of a handwritten reward function. That idea, applied to language models, became RLHF.

### Q: What is instruction tuning, and why is it important for chat models? {theory}
Instruction tuning fine-tunes the model on (instruction, response) pairs across many tasks so it follows natural-language requests rather than just continuing text. It turns a base model into a usable chat assistant.

### Q: What is catastrophic forgetting, and how do you prevent it during fine-tuning? {theory}
Catastrophic forgetting is losing old abilities when training on new data. Reduce it with LoRA/PEFT, low learning rates, fewer epochs, replay (mix general data), regularization (KL, EWC), or model merging.

### Q: When should you choose fine-tuning over RAG over prompt engineering? {theory}
Start with prompt engineering (cheapest). Add RAG when the model needs fresh/private knowledge. Fine-tune when you need consistent style, format or behavior, lower latency/cost via a smaller model, or domain skills that prompts can't deliver. They often combine.

### Q: What is synthetic data generation, and how do you use it for fine-tuning? {theory}
Use a strong LLM to generate or augment training examples (instructions, answers, reasoning), then filter with rules, verifiers and human spot checks. It helps when real data is scarce, but watch for bias, errors, license terms and model collapse.

### Q: What is continual pre-training, and when would you use it? {theory}
Continual pre-training further trains a base model on large unlabeled domain or language data (medical papers, legal texts, a new language) before SFT. Use it when the domain differs a lot from general web text.

### Q: What is model merging, and how do methods like SLERP, TIES, and DARE work? {theory}
Model merging combines several fine-tuned models' weights without training. SLERP interpolates two models along a sphere; TIES trims small changes, aligns signs and merges only agreeing parameters; DARE randomly drops delta weights and rescales before merging to reduce interference.

### Q: What is the difference between SFT (Supervised Fine-Tuning) and alignment training? {theory}
SFT teaches the model what to say by imitating examples. Alignment training (RLHF, DPO, RLAIF) teaches preferences about better vs worse answers (helpful, harmless, honest) using comparison signals.

### Q: What is RLAIF (RL from AI Feedback), and how does it differ from RLHF? {theory}
RLAIF uses an AI model (guided by principles or a rubric) to generate preference labels instead of humans. It scales cheaply and consistently but inherits the labeler model's biases, so it's usually validated with human samples.

### Q: What is Constitutional AI, and how does it differ from RLHF? {theory}
Constitutional AI (Anthropic) has the model critique and revise its own outputs using a written set of principles (the constitution), then trains on AI-generated preferences (RLAIF). It reduces reliance on human labelers for harmlessness.

### Q: What is knowledge distillation for fine-tuning, and what are the legal considerations? {theory}
Distillation fine-tunes a small model on outputs of a larger one. Check provider terms of service (many forbid training competing models on their outputs), dataset licenses, and privacy of the data in prompts before using it commercially.

## Intermediate

### Q: Explain the difference between full fine-tuning and parameter-efficient fine-tuning (PEFT). {theory}
Full fine-tuning updates all weights (best quality, huge memory, one full copy per task). PEFT updates a tiny set of added parameters (LoRA, adapters, prompt tuning), cutting memory and storage by 10-1000x with near-equal quality.

### Q: How does fine-tuning work? {theory}
Feed input-output examples, compute loss (cross-entropy on target tokens), backpropagate gradients and update weights with an optimizer like AdamW at a small learning rate, repeating over epochs while validating on held-out data.

### Q: Explain Prefix Tuning and Prompt Tuning. How are they different from LoRA? {theory}
Prompt/prefix tuning learn "virtual tokens" (continuous vectors) prepended to the input (prompt tuning) or to every layer's keys/values (prefix tuning); the model stays frozen. They are very small but often weaker than LoRA, which modifies the weight matrices themselves.

### Q: Explain the difference between pre-training, supervised fine-tuning (SFT), and preference optimization (RLHF/DPO). {theory}
Pre-training learns language from trillions of tokens (next-token prediction). SFT teaches following instructions from curated examples. Preference optimization (RLHF/DPO) aligns outputs with human preferences such as helpfulness and safety.

### Q: What is RLHF (Reinforcement Learning from Human Feedback), and how is it used to align LLMs? {theory}
RLHF: collect human rankings of model answers, train a reward model, then optimize the LLM with RL (PPO) to maximize reward while a KL penalty keeps it close to the SFT model. It made models like ChatGPT helpful and safer.

### Q: What is the difference between a Process Reward Model (PRM) and an Outcome Reward Model (ORM)? {theory}
An ORM scores only the final answer (right or wrong). A PRM scores each reasoning step, giving denser feedback that finds where reasoning went wrong and helps search/verification, but needs costly step-level labels.

### Q: Why did DPO displace PPO-based RLHF at many labs? When is online RL still better? {theory}
DPO needs no reward model, RL loop or sampling, so it's simpler, cheaper and stable. Online RL (PPO/GRPO) is still better when you need exploration, verifiable rewards (math, code), or continually improving from fresh on-policy samples.

### Q: How do you prepare a dataset for fine-tuning an LLM? {theory}
Collect task-relevant data, clean and deduplicate, remove PII, format into consistent prompt/response (chat template), balance and diversify, split train/validation/test, and review a sample manually. Quality beats quantity: 1,000 great examples often beat 100,000 noisy ones.

### Q: How do you evaluate a fine-tuned model's performance? {theory}
Use held-out test sets with task metrics (accuracy, F1, exact match), LLM-judge or human review for quality, regression checks on general benchmarks, safety tests, and A/B tests against the base model with prompting.

### Q: What are the key hyperparameters for fine-tuning (learning rate, epochs, batch size, LoRA rank)? {theory}
Typical: learning rate 1e-5 to 2e-5 (full) or 1e-4 to 3e-4 (LoRA), 1-3 epochs, effective batch size 16-128 via gradient accumulation, LoRA rank 8-64 with alpha about 2x rank, warm-up and cosine decay. Tune using validation loss.

### Q: Do the GPU memory math for full fine-tuning a 7B model in bf16 with Adam. Now with LoRA and QLoRA. {theory}
Full FT 7B in bf16 with Adam: weights 14 GB + gradients 14 GB + Adam states (two FP32 copies, ~56 GB) + master weights ~28 GB = roughly 100+ GB plus activations, so multiple GPUs. LoRA: frozen weights 14 GB + tiny adapter and optimizer states (~1 GB) + activations = ~16-24 GB. QLoRA: 4-bit weights ~4 GB + adapters + activations = ~6-12 GB.

### Q: How do you fine-tune a model for a specific domain (legal, medical, finance)? {theory}
Continue pre-training on domain text if vocabulary is specialized, run SFT on expert-written Q&A, add RAG for sources, use domain evals with experts, add safety rules (e.g., no diagnosis), and keep a human review loop. Evaluate on domain benchmarks.

### Q: How do you merge multiple LoRA adapters? {theory}
Merge adapters by adding their scaled deltas into the base weights (weighted average), or use TIES/DARE to resolve conflicts, or serve multiple adapters dynamically (multi-LoRA serving). Test the merged model since interference can occur.

### Q: What is RLVR (Reinforcement Learning with Verifiable Rewards), and when does it beat a learned reward model? {theory}
RLVR trains with rewards computed automatically by checkers (unit tests, math answer match, format). It beats learned reward models where correctness is verifiable because it can't be easily gamed and scales without human labels (used for reasoning models).

### Q: You must choose between LoRA and full fine-tuning for a domain-specific assistant. How do you decide? {theory}
Choose LoRA by default: cheaper, fast, swappable, less forgetting. Choose full fine-tuning when you have lots of high-quality data, need deep shifts (new language/domain), and have the compute. Compare both on your eval set.

## Scenarios and design

### Q: Your fine-tuned LLM produces factually wrong outputs due to training data quality issues. How do you fix it? {scenario}
Audit and clean the data (dedupe, verify facts, remove contradictions), add source-verified examples, filter with an LLM judge/rules, use RAG for facts, retrain with smaller high-quality sets, and test with a fact-checking eval. Fine-tuning teaches style better than facts.

### Q: Your fine-tuned model memorized training data verbatim instead of learning patterns. How do you fix overfitting? {scenario}
Reduce epochs and learning rate, add more diverse data and deduplicate, use LoRA with lower rank or dropout, add weight decay, early stop on validation loss, and test for extraction of training text.

### Q: Your fine-tuned LLM forgot its general capabilities after domain-specific fine-tuning. How do you fix catastrophic forgetting? {scenario}
Mix general instruction data into training (replay), use LoRA, lower learning rate, fewer epochs, regularize toward the base model (KL), or merge the fine-tuned model with the base. Track general benchmarks during training.

### Q: Your RLHF preference data has low annotator agreement. How do you ensure data quality? {scenario}
Write clearer guidelines with examples, train and calibrate annotators, use multiple raters and measure agreement (Cohen's/Fleiss' kappa), adjudicate disagreements, drop ambiguous pairs, spot-check with experts and use gold questions. Low agreement often means the criteria are unclear.
