---
track: aiengineering
slug: rag-deep-dive
title: Retrieval-Augmented Generation (RAG)
mono: RAG
prefix: RD
order: 3
summary: RAG pipelines, chunking, retrieval, reranking and debugging.
---
## Beginner

### Q: What is Retrieval-Augmented Generation (RAG), and why is it important? {theory}
RAG retrieves relevant documents at query time and gives them to the LLM as context, so answers are grounded in current, private data. It reduces hallucination, avoids retraining, and lets you cite sources.

**Real-world:** A support bot answering from your latest policy PDFs instead of what the model memorized.

```mermaid
flowchart LR
  D[Docs] --> C[Chunk] --> E[Embed] --> V[(Vector + BM25 index)]
  Q[Query] --> R[Hybrid retrieve] --> RR[Rerank] --> L[LLM with citations]
  V --> R
```

### Q: What are the key components of a RAG pipeline? {theory}
Document loaders/parsers, chunker, embedding model, vector store (plus keyword index), retriever (with filters), reranker, prompt builder, LLM, and an evaluation/monitoring layer.

### Q: What are chunking strategies, and how do you choose the right chunk size? {theory}
Chunk size balances precision and context: small chunks (200-400 tokens) match precisely, large chunks keep context. Start with 300-800 tokens with 10-20% overlap, respect document structure, and tune using retrieval metrics on your own questions.

### Q: What is Contextual Retrieval, and how does it improve RAG? {theory}
Contextual Retrieval (Anthropic) prepends a short, LLM-generated description of where each chunk sits in its document before embedding and BM25 indexing. This restores lost context ("Q3 revenue of ACME") and cut failed retrievals substantially, especially combined with reranking.

### Q: What are embedding models, and how do they convert text to vectors? {theory}
Embedding models (usually Transformer encoders trained contrastively) map text to dense vectors such that semantically similar texts are close. Queries and chunks are embedded with the same model and compared by cosine similarity.

### Q: What is BM25, and how does it work? {theory}
BM25 is a keyword ranking function based on TF-IDF: it rewards query terms that appear often in a document (with saturation), rare terms (IDF), and normalizes by document length. It excels at exact terms like IDs and error codes.

### Q: What is hybrid search, and why is it better than pure vector search? {theory}
Hybrid search combines keyword (BM25) and vector results, usually merged with Reciprocal Rank Fusion. Vectors capture meaning; keywords capture exact tokens. Together they recall more than either alone.

**Real-world:** Query "error E1042 login failed": BM25 catches E1042, vectors catch the meaning.

### Q: What is re-ranking, and how does it improve RAG retrieval quality? {theory}
Reranking takes the top 50-100 retrieved candidates and scores each (query, chunk) pair with a stronger model (cross-encoder), reordering so the best few go to the LLM. It boosts precision at modest latency cost.

### Q: What is ColBERT, and how does late interaction retrieval work? {theory}
ColBERT stores a vector per token and scores relevance by summing, for each query token, its maximum similarity to document tokens (MaxSim). This late interaction is more accurate than single-vector search yet precomputable, but needs more storage.

### Q: What is the "lost in the middle" problem in RAG systems? {theory}
LLMs under-use information placed in the middle of long contexts. Retrieve fewer, better chunks, rerank, put the most relevant at the start/end, and compress irrelevant text.

### Q: What is GraphRAG, and when would you use it over traditional RAG? {theory}
GraphRAG builds a knowledge graph (entities and relations) from documents and retrieves via graph traversal and community summaries. Choose it for relationship-heavy or "summarize the whole corpus" questions where chunk similarity fails.

### Q: What is the role of metadata filtering in RAG systems? {theory}
Metadata (source, date, department, language, access level, document type) lets you filter before or during retrieval so results are relevant and authorized. It also enables recency boosts and cleaner citations.

### Q: What is query transformation in RAG (HyDE, query decomposition, step-back prompting)? {theory}
Rewrite the query before retrieval: HyDE generates a hypothetical answer and embeds it; query decomposition splits a complex question into sub-queries; step-back prompting asks a more general question first. These improve recall for vague or complex questions.

### Q: What is parent-child chunking, and how does it improve retrieval? {theory}
Parent-child chunking indexes small child chunks for precise matching but returns the larger parent section to the LLM for context. It combines retrieval accuracy with enough surrounding information.

## Intermediate

### Q: Explain the architecture of a basic RAG system. {theory}
Offline: load documents, chunk, embed, store in a vector DB. Online: embed the user query, retrieve top-k chunks, build a prompt with those chunks, and have the LLM generate an answer with citations.

### Q: Compare fixed-size chunking, semantic chunking, and recursive chunking. {theory}
Fixed-size splits by token count (simple, may cut sentences). Recursive splits by separators (paragraph, sentence, word) to keep natural boundaries (good default). Semantic chunking splits where embedding similarity drops, giving coherent topics at higher cost.

### Q: Explain Agentic RAG. {theory}
Agentic RAG lets an LLM agent decide whether, what and how often to retrieve: it can rewrite queries, choose among tools/indices, check results, and loop until it has enough evidence. Better for complex questions, but slower and costlier.

### Q: Compare reranker architectures: cross-encoder, ColBERT, and LLM-based rerankers. {theory}
Cross-encoders read query and document together (most accurate, slow, cannot precompute). ColBERT precomputes token vectors (good accuracy, fast, more storage). LLM rerankers use prompting for relevance (flexible and strong, highest cost/latency).

### Q: How do you handle multi-document and multi-hop questions in RAG? {theory}
Decompose the question into sub-questions, retrieve per step, combine evidence iteratively (agentic loop), use GraphRAG or knowledge graphs for relationships, and merge results with source tracking.

**Real-world:** "Which team owns the service that caused the Tuesday outage?" needs incident -> service -> owner.

### Q: How do you evaluate a RAG system? Explain faithfulness, relevance, and context precision/recall. {theory}
Evaluate retrieval (context precision, context recall, hit rate, MRR) and generation (faithfulness: answer supported by context; answer relevance: addresses the question). Use a golden Q&A set plus tools like Ragas or LLM judges.

### Q: Explain Self-RAG. How does the model decide when to retrieve? {theory}
Self-RAG trains the model to emit special reflection tokens that decide whether retrieval is needed, whether retrieved passages are relevant, and whether the answer is supported. It retrieves on demand and critiques its own output.

### Q: Vectorless RAG {theory}
Vectorless RAG skips embeddings: it retrieves using document structure and reasoning, e.g., an LLM navigating a table-of-contents tree or using keyword/BM25, SQL or file search. It avoids chunking and vector infrastructure and works well for structured, long documents.

### Q: How do you handle structured data (tables, SQL databases) in a RAG pipeline? {theory}
Convert questions to SQL (text-to-SQL) with schema context, run the query read-only, and give results to the LLM; for tables in documents, keep rows with headers as chunks or convert to markdown. Validate generated SQL and restrict permissions.

### Q: How do you handle document updates and maintain freshness in a RAG system? {theory}
Re-ingest only changed documents (hashes/timestamps), use incremental upserts and deletes, schedule syncs or event-driven updates, store document versions and metadata, and expire stale chunks.

### Q: Compare RAG vs fine-tuning. When would you use each? {theory}
RAG injects knowledge (fresh, private, citable data). Fine-tuning changes behavior (style, format, skills). Use RAG for facts that change; fine-tune for consistent tone or structure; combine both when needed.

### Q: Long context windows keep getting cheaper. When should you use retrieval (RAG) vs putting everything in the context window? {theory}
Long context is fine for small, static sets (one contract). Use RAG when data is large, frequently updated, needs access control, citations, or lower cost and latency. Stuffing everything wastes tokens and suffers "lost in the middle".

### Q: How do you implement citation and source attribution in RAG? {theory}
Store source IDs/URLs/page numbers as chunk metadata, ask the model to cite chunk IDs inline, verify that cited text supports the claim, and render links in the UI so users can open the source.

### Q: How do you scale a RAG system to millions of documents? {theory}
Use sharded/distributed vector DBs with ANN (HNSW/IVF-PQ), metadata partitioning, hybrid retrieval, batch embedding pipelines, caching, tiered storage, incremental indexing and monitoring of recall vs latency.

## Scenarios and design

### Q: How do you choose an embedding model for your RAG system? {scenario}
Check domain fit and language support, MTEB/BEIR scores plus your own eval set, dimension and cost, max input length, latency, hosting (API vs self-hosted), and licensing. Always test on real queries before deciding.

### Q: How do you optimize RAG for latency in production? {scenario}
Cache embeddings and frequent answers, use ANN indexes, shrink top-k, rerank fewer candidates, run retrieval steps in parallel, stream the answer, use smaller models for rewrite/rerank, and keep the index near the app.

### Q: Your RAG system is hallucinating despite having the right context. How do you fix it? {scenario}
Check that the prompt forces grounding ("use only the context"), reduce noise with reranking and fewer chunks, lower temperature, require citations, add a faithfulness check/NLI, and use a stronger model if reasoning is the issue.

### Q: Your RAG chunk overlap causes redundant results. How do you reduce redundancy? {scenario}
Reduce overlap, deduplicate near-identical chunks (hash/similarity), use MMR (maximal marginal relevance) for diversity, and merge adjacent retrieved chunks.

### Q: Your RAG retrieval is too slow with a large knowledge base. How do you speed it up? {scenario}
Use ANN indexing (HNSW), reduce dimensions or quantize vectors, shard and cache, pre-filter with metadata, use two-stage retrieval (cheap first, rerank after), and tune index parameters like efSearch.

### Q: Your RAG system returns duplicate results. How do you deduplicate? {scenario}
Hash and dedupe at ingestion, cluster near-duplicates by similarity, dedupe at query time by document ID, and use MMR so the top-k covers varied sources.

### Q: Your RAG system needs per-user access control on internal documents. How do you implement it? {scenario}
Store ACL metadata (user, group, tenant) with every chunk and filter retrieval by the caller's permissions at query time, never relying on the LLM to hide data. Sync permissions from the source system and audit access.

### Q: Your RAG system fails on domain-specific jargon. How do you fix it? {scenario}
Add domain glossaries and synonyms, use hybrid search (keyword catches jargon), query expansion, fine-tune the embedding model on domain pairs, and give definitions in the prompt.

### Q: Your text-only RAG system now needs to handle images and tables. How do you extend it? {scenario}
Parse images and tables with a layout-aware parser or vision model, generate text captions/summaries for them, or use multimodal embeddings (e.g., CLIP/ColPali). Keep table structure (markdown/HTML) and link back to the original page.

### Q: Your RAG knowledge base gets updated frequently and needs versioning. How do you manage it? {scenario}
Version documents and indexes (snapshots or version metadata), upsert changes with timestamps, keep old versions for audit, filter queries by "latest" version, and support rollback by switching index alias.

### Q: Your RAG system fails on multi-hop questions that require combining multiple facts. How do you fix it? {scenario}
Use query decomposition, iterative/agentic retrieval where each step informs the next, graph-based retrieval, and a reasoning prompt that combines the evidence. Evaluate on multi-hop datasets like HotpotQA.

### Q: Your enterprise RAG system returns contradictory answers from different source documents. How do you resolve conflicts? {scenario}
Detect conflicts by comparing retrieved passages, prefer sources by authority and date via metadata, ask the model to surface the disagreement with citations, and escalate unresolved conflicts rather than guess.

### Q: Your RAG system returns outdated answers from an evolving knowledge base. How do you keep it current? {scenario}
Set freshness metadata, re-index changed sources on schedule or events, add recency boosting, delete expired chunks, and show document dates in answers so users can judge.

### Q: Your RAG system struggles with PDF documents containing tables and layouts. How do you fix PDF parsing? {scenario}
Use layout-aware parsers (Unstructured, Docling, LlamaParse, Azure Document Intelligence), OCR for scans, extract tables as structured markdown/HTML, preserve headings, and review output on sample pages. Garbage parsing makes every later step fail.
