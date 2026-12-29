---
track: aiengineering
slug: multimodal-ai
title: Multimodal AI
mono: Multi
prefix: MM
order: 11
summary: Vision-language models, speech, voice agents and image generation.
---
## Beginner

### Q: What are Multimodal AI models, and how do they process different types of data? {theory}
Multimodal models handle several data types (text, images, audio, video). Each modality is encoded into embeddings, projected into a shared space or token stream, and processed by a Transformer that generates text or other outputs.

```mermaid
flowchart LR
  IMG[Image] --> VE[Vision encoder] --> PJ[Projector] --> TK[Image tokens]
  TX[Text tokens] --> LLM[LLM]
  TK --> LLM --> ANS[Answer]
```

### Q: What is a Vision-Language-Action (VLA) model, and how does it work? {theory}
A VLA model takes images plus a language instruction and outputs robot actions (as tokens or continuous controls). A VLM backbone understands the scene and instruction; an action head predicts motor commands (RT-2, OpenVLA).

**Real-world:** "Pick up the red cup" -> camera image + text -> gripper movements.

### Q: What are the key architectures for multi-modal models? {theory}
Common designs: (1) encoder + projector + LLM (LLaVA), (2) cross-attention fusion (Flamingo), (3) native multimodal tokens trained end-to-end (Gemini-style), and (4) dual encoders (CLIP).

### Q: What is text-to-speech (TTS), and what models are used for it? {theory}
TTS converts text to speech. Modern pipelines: text normalization -> acoustic model (Tacotron, VITS, neural codec LMs) -> vocoder/codec decoder. Examples: ElevenLabs, XTTS, Bark, VITS, Kokoro.

### Q: What is SSML, and how do you use it to control how a voice agent speaks? {theory}
SSML is XML markup for TTS controlling pauses (break), speed (prosody rate), pitch, emphasis, pronunciation (phoneme/sub) and say-as (dates, numbers). It makes speech sound natural and accurate.

### Q: What is the difference between half-duplex and full-duplex voice agents? {theory}
Half-duplex: one side talks at a time (turn-based). Full-duplex: both can speak and listen simultaneously, enabling natural overlap and backchannels like "mm-hmm", but is harder to model and engineer.

### Q: What is the difference between SIP and RTP? {theory}
SIP is the signaling protocol that sets up, modifies and ends calls (who calls whom). RTP carries the actual audio media packets once the call is established.

### Q: What is multi-modal RAG, and how does it differ from text-only RAG? {theory}
Multi-modal RAG retrieves images, tables, audio or video as well as text, using multimodal embeddings or captions/OCR/transcripts, and feeds them into a multimodal LLM. Text-only RAG can't see visual content.

### Q: What are multi-modal embeddings, and how are they used for cross-modal search? {theory}
Multi-modal embeddings place text, images (and audio) in the same vector space (CLIP, SigLIP, ImageBind), so a text query can retrieve images or vice versa by nearest neighbor search.

### Q: What are the challenges of real-time multi-modal AI processing? {theory}
Challenges: high bandwidth and compute, synchronization across streams, latency, memory, noisy inputs, model size and costs. Solutions: streaming encoders, frame sampling, smaller models, edge processing and caching.

### Q: What is visual question answering (VQA)? {theory}
VQA answers questions about an image ("How many dogs?"). Models combine image and question encoders (or a VLM) to produce a text answer.

### Q: What is document understanding, and how do models parse documents with layouts? {theory}
Document understanding extracts structured information from layout-rich documents (invoices, forms, tables) using OCR plus layout-aware models (LayoutLM, Donut, VLMs) that understand text, position and visuals.

### Q: What is text-to-video generation, and what are the current state-of-the-art approaches? {theory}
Text-to-video uses latent diffusion transformers (Sora-style, Veo, Kling, Runway) that denoise spatio-temporal latents conditioned on text, keeping temporal consistency across frames. Challenges are physics, long durations and cost.

## Intermediate

### Q: How do vision-language models process images? {theory}
A vision encoder (ViT) splits the image into patches and converts them to embeddings; a projector maps them into the LLM's embedding space; the LLM attends to image tokens plus text to answer or describe.

### Q: How do LLMs process audio or speech input? {theory}
Audio is converted to spectrograms or codec tokens and encoded (Whisper-like encoder) into embeddings fed to the LLM, or transcribed first by ASR. Native audio models consume audio tokens directly and can respond with speech.

### Q: How do Image Embeddings work? {theory}
Image embeddings are vectors from vision models (CNN/ViT) capturing visual content so similar images are close. Used for similarity search, classification, clustering and as inputs to VLMs.

### Q: How does CLIP work, and why is it important for multi-modal AI? {theory}
CLIP trains an image encoder and a text encoder with contrastive learning on hundreds of millions of image-caption pairs so matching pairs have high similarity. It enables zero-shot classification, text-to-image search and is the base of many multimodal systems.

### Q: How does image generation work with diffusion models (Stable Diffusion, DALL-E, Flux)? {theory}
Diffusion starts from noise and iteratively denoises it with a network (U-Net or DiT) conditioned on the text embedding, usually in a compressed latent space (Stable Diffusion), guided by classifier-free guidance. A decoder turns the final latent into an image.

### Q: How does speech-to-text (Whisper) work? {theory}
Whisper is an encoder-decoder Transformer trained on 680K hours of multilingual audio. Audio is converted to log-mel spectrograms, encoded, and the decoder predicts text tokens (with language/task tokens) in 30-second windows.

### Q: How do you make a Transformer-based ASR model work in streaming mode? {theory}
Use chunked/causal attention windows with limited look-ahead, process audio in small chunks with state caching, use CTC/transducer decoders and endpointing, and emit partial transcripts that are corrected as more audio arrives.

### Q: Budget the end-to-end latency for a real-time voice agent (VAD, ASR, LLM, TTS, network). Where does the time go? {theory}
Typical budget: network 50-100 ms, VAD/endpointing 200-500 ms, ASR final 100-300 ms, LLM first token 200-500 ms, TTS first audio 100-200 ms. Most time goes to endpointing wait and LLM first token. Streaming every stage and overlapping them cuts latency.

### Q: What is turn-taking in a voice AI agent, and how does it detect when the user has finished speaking? {theory}
Turn-taking decides when the user has finished. Use VAD plus silence thresholds and semantic end-of-turn models (does the sentence sound complete?), prosody cues and adaptive timeouts, to avoid cutting people off or waiting too long.

### Q: How does sentence chunking reduce the latency of a voice agent? {theory}
Start TTS as soon as the LLM produces the first complete sentence or clause instead of waiting for the full response. The user hears audio sooner, while later sentences generate in parallel.

### Q: What is speculative (preemptive) LLM generation in a voice agent, and how does it reduce latency? {theory}
Speculative generation starts the LLM on the partial transcript before the user finishes (or predicts end of turn) and keeps the result if the final transcript matches, discarding it otherwise. It hides latency in the common case.

### Q: What are filler phrases in a voice agent, and how do they hide the latency of a tool call? {theory}
Short phrases like "Let me check that for you" play while a tool call runs, so there's no awkward silence. Keep them natural, varied and only used when a call exceeds a threshold.

### Q: How do you handle a slow or long-running tool call in a voice agent? {theory}
Acknowledge verbally, run the tool asynchronously, give progress updates or hold music, keep listening for interruptions, set timeouts, offer a callback, and summarize results briefly when ready.

### Q: How is writing a system prompt for a voice agent different from writing one for a text chatbot? {theory}
Voice prompts need short spoken-style sentences, no markdown/lists/emojis, numbers and dates spoken naturally, confirmation of key details, brief turns, and handling of interruptions and misheard words.

### Q: How does function calling (tool calling) work in a voice agent? {theory}
The LLM emits a tool call (e.g., check_order(id)) from the transcript; the app runs it, and the result is returned for a spoken answer. Add confirmations before consequential actions and filler speech during the call.

### Q: How do you reliably capture structured inputs like dates, phone numbers, and addresses in a voice agent? {theory}
Ask one item at a time, read it back for confirmation ("Is that 9-8-7...?"), use ASR with digit/format hints and normalization, allow corrections, validate (date parser, phone regex), and use DTMF fallback.

### Q: How do you make a TTS model pronounce names, brands, and acronyms correctly? {theory}
Use pronunciation dictionaries/lexicons, phoneme tags in SSML, respell hard words phonetically, expand acronyms in text normalization, and test with a pronunciation checklist.

### Q: How do you control the emotion, speed, and speaking style of a TTS voice? {theory}
Use models/voices supporting style tags or parameters, SSML prosody, reference audio prompts or emotion controls, and set the text with cues. Keep a consistent persona and test for naturalness.

### Q: How do you fine-tune a TTS model on a custom voice, and when would you use zero-shot voice cloning instead? {theory}
Fine-tune (LoRA or full) on 30 minutes to a few hours of clean, consistent studio audio for the best quality. Zero-shot cloning needs only a few seconds of reference audio and no training, but is less faithful. Use zero-shot for prototypes, fine-tuning for production brand voices (with consent).

### Q: How do you reduce hallucinations like skipped words, repeated words, and strange sounds in a TTS model? {theory}
Use cleaner and aligned training data, shorter text chunks, lower temperature/repetition penalty, better text normalization, chunk long inputs by sentence, alignment-based or non-autoregressive models, and automated ASR round-trip checks.

### Q: How do you improve ASR accuracy on domain-specific words like product names, medicine names, and people's names? {theory}
Add custom vocabulary/boosting or phrase hints, use language-model biasing, post-correct with an LLM and domain lexicon, fine-tune on domain audio, and use fuzzy matching against known entity lists.

### Q: How do you fine-tune an ASR model like Whisper on a new domain or accent? {theory}
Collect hours of labeled audio with accents/domain terms, normalize text, fine-tune with LoRA or full fine-tuning (low learning rate), evaluate WER on held-out data, and avoid forgetting by mixing general data.

### Q: How do you make a voice agent work well with different accents and noisy environments? {theory}
Train and evaluate with diverse accents and noise augmentation, use noise suppression, accent-robust or multilingual models, domain adaptation, confidence thresholds with confirmation, and let users repeat.

### Q: How do you handle a user who switches languages in the middle of a call in a voice agent? {theory}
Use language ID on short windows, multilingual ASR/TTS models (code-switching support), update the agent language dynamically, confirm with the user, and keep the LLM prompt language-agnostic.

### Q: How do you detect the user's emotion and make a voice agent respond with the right tone? {theory}
Use speech emotion recognition (prosody + text sentiment), adjust response style, speed and empathy, escalate frustrated callers to humans, and avoid over-claiming emotion detection accuracy.

### Q: How do you handle speech recognition (ASR) errors in a voice agent? {theory}
Use confidence scores, confirm critical entities, keep n-best alternatives, ask clarifying questions, apply LLM-based repair with context, and offer alternatives such as spelling or DTMF.

### Q: How do you handle barge-in (user interruptions) in a voice agent? {theory}
Detect user speech while the agent speaks (VAD, echo cancellation), immediately stop TTS playback and clear buffered audio, truncate conversation history to what was actually spoken, and start listening.

### Q: Cascaded ASR + LLM + TTS vs native speech-to-speech models: what are the trade-offs? {theory}
Cascaded (ASR + LLM + TTS): modular, best control, tools and RAG, easier debugging, but higher latency and loses prosody. Speech-to-speech: lower latency, natural prosody and interruptions, but harder control, tooling, auditing and customization.

### Q: WebRTC vs WebSocket for a voice agent: which would you use, and why? {theory}
WebRTC is built for real-time audio: UDP transport, jitter buffering, echo cancellation and NAT traversal, the best for browser/mobile voice. WebSocket (TCP) is simpler and good for server-to-server streaming but suffers head-of-line blocking. Use WebRTC for clients, WebSocket between services.

### Q: Why does speech recognition perform worse on phone calls, and how do you improve it? {theory}
Phone audio is narrowband (8 kHz), compressed (codecs) and noisy, so ASR degrades. Improve with telephony-trained models, 8 kHz fine-tuning, noise suppression, custom vocabulary and confirmations.

### Q: How do you detect whether an outbound call was answered by a human or a voicemail? {theory}
Use answering machine detection: audio features (beep/greeting patterns, long uninterrupted speech), ASR keywords ("leave a message"), timing heuristics and classifier models, then hang up or leave a message accordingly.

### Q: How do you evaluate a voice AI agent? What metrics do you track? {theory}
Track task success rate, WER, end-to-end latency (p50/p95), interruption handling, turn-taking errors, call completion, escalation rate, user satisfaction, hallucination/policy errors and cost per call. Use simulated callers plus human review.

### Q: How do you implement guardrails in a real-time voice agent without adding latency? {theory}
Run guardrails in parallel with generation, use fast classifiers, check streamed sentences before TTS (small buffer), pre-approved responses for risky topics, and only block when necessary.

### Q: How do you scale a voice agent to handle thousands of concurrent calls? {theory}
Stateless horizontally scaled media and agent services, autoscaled GPU pools for ASR/TTS with batching, load balancers, connection limits, regional deployment, queueing for bursts, and monitoring per-stage latency.

### Q: What drives the cost per minute of a voice agent, and how do you reduce it? {theory}
Cost per minute = telephony + ASR + LLM tokens + TTS + infrastructure. Reduce with smaller/cheaper models, shorter prompts and responses, caching common responses, efficient TTS, batching, and avoiding silence/long calls.

### Q: How do you build a system that processes both images and text? {theory}
Use a VLM/multimodal LLM, add OCR/captioning where needed, process images with text in one prompt, store embeddings for search, and handle large images/resolution and costs.

### Q: How do you evaluate multi-modal AI systems? {theory}
Use task benchmarks (VQA, captioning, OCR), human evaluation, hallucination checks on grounded objects (POPE), cross-modal retrieval metrics and domain-specific test sets.

### Q: How do you handle video understanding with AI? {theory}
Sample frames (keyframes or fixed fps), add audio transcript and timestamps, use video-capable VLMs, summarize in segments hierarchically, and index for retrieval by time.

### Q: How do you fine-tune a vision-language model? {theory}
Collect image-text instruction data, choose a base VLM, fine-tune the projector and LoRA on the LLM (optionally the vision encoder), use mixed data to avoid forgetting, and evaluate on domain benchmarks.

### Q: How do you handle multi-modal content moderation? {theory}
Run classifiers for each modality (image, audio, text, video frames) and a combined context check, since harm may emerge only from combinations; use human review for borderline and keep latency low with fast first-pass models.

### Q: Explain Multimodal Fusion Techniques: Early Fusion vs Late Fusion. {theory}
Early fusion combines modalities at the input/feature level so the model learns joint representations (rich cross-modal interactions, more compute). Late fusion processes each modality separately and combines outputs (decisions or embeddings) later (simpler, modular, less interaction).

## Scenarios and design

### Q: What are the latency and cost considerations for multi-modal AI in production? {scenario}
Images cost many tokens (resolution tiles), increasing latency and cost. Reduce by resizing/cropping, using lower detail modes, caching embeddings, processing only needed frames, and using smaller models for easy tasks.

### Q: Your vision-language model generates factually incorrect image descriptions. How do you fix it? {scenario}
Improve with better and more grounded training data, higher image resolution, region/object grounding, RLHF for factuality, tool use (OCR/detectors), and verification prompts or consistency checks.

### Q: Your VLM answers single-image questions but fails on multi-page documents. How do you fix it? {scenario}
Add page-level processing: split pages, run OCR/layout parsing, retrieve relevant pages, use long-context VLMs, summarize per page and combine, and fine-tune on multi-page data.

### Q: Your multimodal LLM ignores the image and generates descriptions from text alone. How do you fix it? {scenario}
Check that image tokens reach the LLM, fine-tune with image-dependent questions, balance data so text-only shortcuts don't work, use contrastive or grounding loss and test with blind (no image) baselines.

### Q: Your diffusion model ignores precise control requirements in text prompts. How do you improve controllability? {scenario}
Add control conditioning (ControlNet, depth, pose, edges), IP-Adapter, layout/regional prompts, stronger text encoders (T5), prompt engineering, higher guidance scale, and fine-tuning (LoRA) on specific concepts.

### Q: Your diffusion model generates sharp but repetitive images. How do you balance quality vs diversity? {scenario}
Lower classifier-free guidance scale or use dynamic guidance, add noise diversity (varied seeds), use diverse sampling, fine-tune with diverse data, and apply techniques that maximize diversity. High guidance gives sharp but similar images.

### Q: Your diffusion model takes too long per image. How do you speed up sampling? {scenario}
Use fewer sampling steps with fast solvers (DPM++, DDIM), distillation (LCM, SDXL Turbo, consistency models), smaller or quantized models, lower resolution plus upscaling, latent diffusion and batching.
