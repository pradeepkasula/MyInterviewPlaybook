---
track: aiengineering
slug: vector-databases
title: Vector Databases and Embeddings
mono: Vectors
prefix: VD
order: 6
summary: Embeddings, ANN indexes and vector search at scale.
---
## Beginner

### Q: What are embeddings in the context of AI engineering? {theory}
Embeddings are numeric vectors representing the meaning of text, images or audio so that similar items are close together. They power semantic search, RAG, recommendation and clustering.

```mermaid
flowchart LR
  T[Text or image] --> E[Embedding model] --> V[(ANN index: HNSW or IVF)]
  Q[Query] --> E2[Embed] --> V --> TOP[Top-k neighbours]
```

### Q: What is Contrastive Learning, and how is it used to train embedding models? {theory}
Contrastive learning pulls positive pairs (query and relevant passage) together and pushes negatives apart using a loss like InfoNCE. Hard negatives (similar but wrong) sharpen the model.

### Q: What is the difference between sparse and dense embeddings? {theory}
Dense embeddings are short, mostly non-zero vectors capturing meaning (e.g., 768 dims). Sparse embeddings are very high-dimensional with mostly zeros, each dimension a term (BM25, SPLADE), good for exact keywords. Hybrid uses both.

### Q: What are Matryoshka embeddings, and how does Matryoshka Representation Learning work? {theory}
Matryoshka embeddings train so that the first d dimensions of a vector are a good embedding by themselves; you can truncate 1024 dims to 256 with small quality loss. It lets you trade accuracy for storage and speed after training.

### Q: What is a vector database, and how does it differ from a traditional database? {theory}
A vector database stores embeddings with metadata and finds nearest neighbors quickly using ANN indexes. Traditional databases match exact values or ranges; vector DBs rank by semantic similarity.

### Q: What is embedding dimensionality, and how does it affect performance and cost? {theory}
Dimensionality is the vector length (384-3072). Higher dims can capture more nuance but cost more memory, storage and latency. Matryoshka truncation or PCA helps cut cost; often 512-1024 dims is enough.

### Q: What are multi-modal embeddings, and how are they generated? {theory}
Multi-modal embeddings map different modalities (text, images, audio) into one shared space, usually trained with contrastive learning on paired data (CLIP). That lets a text query retrieve images and vice versa.

### Q: What is quantization of embeddings, and how does it reduce storage costs? {theory}
Embedding quantization stores vectors in lower precision: float32 to int8 (4x smaller), or binary (32x smaller) with rescoring on full vectors for top results. It saves memory and speeds search with small recall loss.

### Q: What is the role of metadata in vector databases? {theory}
Metadata (source, date, tenant, type, ACL) enables filtering, access control, freshness ranking, grouping and citations. It makes retrieval precise and secure beyond pure similarity.

### Q: What is hybrid search (combining keyword search with vector search)? {theory}
Hybrid search combines BM25 keyword scores with vector similarity (merged with RRF or weighted scores), capturing both exact terms and meaning.

## Intermediate

### Q: Explain cosine similarity, dot product, and Euclidean distance for vector search. {theory}
Cosine similarity compares direction (ignores length), the standard for text. Dot product is cosine when vectors are normalized and is fastest. Euclidean measures straight-line distance. Use the metric the model was trained for.

### Q: How does Approximate Nearest Neighbor (ANN) search work? {theory}
ANN search trades a little accuracy for big speed gains by avoiding comparison to every vector: graph indexes (HNSW), clustering (IVF), hashing (LSH) or compression (PQ) narrow the search to promising candidates.

### Q: How does HNSW work? {theory}
HNSW builds a multi-layer graph of vectors: upper layers are sparse long-range links, lower layers dense. Search starts at the top, greedily hops toward the query, drops a layer, and refines at the bottom. Very fast with high recall but memory-hungry.

### Q: How does Product Quantization (PQ) work? {theory}
PQ splits each vector into sub-vectors, clusters each sub-space into 256 centroids, and stores only the centroid IDs (1 byte each). Distances are estimated using lookup tables, shrinking memory 10-60x with some accuracy loss.

### Q: Compare HNSW, IVF, and flat indexes. How do you pick one, and what does recall@k cost in latency? {theory}
Flat: exact brute force, best recall, slow at scale (use under ~1M). IVF: clusters, probes nearest clusters (fast, tunable, needs training). HNSW: best speed/recall, more RAM. Raising recall@k (efSearch/nprobe) increases latency; tune on your data to the recall target.

### Q: How does an Embedding Cache work? {theory}
An embedding cache stores embeddings for repeated texts (keyed by text hash and model version) so you skip recomputation. It saves cost and latency for frequent queries and re-ingestion.

### Q: How do you index and query multi-tenant data in a vector database? {theory}
Use a tenant ID in metadata with filtered search, separate namespaces/collections per tenant, or separate indexes for large tenants. Enforce filters server-side and test for cross-tenant leaks.

### Q: How do you benchmark and evaluate embedding model quality? {theory}
Use retrieval benchmarks (MTEB, BEIR) and your own labeled query-document set measuring recall@k, MRR and nDCG, plus latency and cost, and compare with downstream RAG answer quality.

### Q: How do you handle large-scale vector search with billions of vectors? {theory}
Shard across nodes, use IVF-PQ or DiskANN to keep most data on SSD, quantize, use hierarchical/two-stage retrieval, partition by metadata, and add caching and replicas. Monitor recall vs latency and cost.

### Q: How do you fine-tune an embedding model for a specific domain? {theory}
Build (query, positive passage) pairs from your data (clicks or LLM-generated questions), mine hard negatives, fine-tune with contrastive loss (e.g., sentence-transformers), and evaluate on held-out domain queries vs the base model.

## Scenarios and design

### Q: How do you choose the right embedding model for your use case? {scenario}
Test candidates on your own queries with recall@k/nDCG, check MTEB for reference, weigh dimension, cost, latency, language and domain coverage, and licensing/hosting. Your own evaluation set decides.

### Q: How do you handle embedding drift when the embedding model is updated? {scenario}
Vectors from different model versions are incompatible. Re-embed everything with the new model into a new index, run both side by side, shadow-test, then switch via alias; keep versions in metadata.

### Q: Your vector database for RAG is consuming too much memory. How do you reduce it? {scenario}
Quantize vectors (int8/binary/PQ), use Matryoshka or lower dimensions, move vectors to disk (DiskANN), choose less memory-hungry indexes, remove duplicates and stale chunks, and shard.

### Q: Your vector database cannot scale to millions of embeddings. How do you fix the bottleneck? {scenario}
Shard and add replicas, use an index suited for scale (HNSW with tuned parameters, IVF-PQ), batch ingestion, add caching, use pre-filtering, scale hardware, or move to a managed distributed vector DB.

### Q: Your new embedding model has different dimensions from the existing vectors in production. How do you handle the mismatch? {scenario}
You can't mix dimensions in one index. Build a new index with the new model, re-embed all documents (batch job), run dual-write/shadow traffic, compare quality, switch over and retire the old. Matryoshka-capable models can be truncated to match dimensions only if trained for it.

### Q: Your vector search returns irrelevant results despite high similarity scores. How do you fix it? {scenario}
High cosine similarity doesn't equal relevance. Add reranking, hybrid search, better chunking, metadata filters, fine-tune the embedding model, normalize and clean text, and calibrate score thresholds.

### Q: You deployed a new embedding model, and search quality crashed overnight. How do you handle embedding drift? {scenario}
Immediately roll back via index alias, compare old vs new on a golden query set, check that queries and documents use the same model and preprocessing, re-embed the corpus, and gate model changes behind offline eval and canary tests.

### Q: Your semantic search fails for short queries. How do you improve it? {scenario}
Short queries lack context. Use query expansion or rewriting with an LLM, HyDE, hybrid search with keywords, ask clarifying questions, add synonyms, and use embedding models trained for short queries.
