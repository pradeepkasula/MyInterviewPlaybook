---
track: ai
slug: rag
title: Retrieval-Augmented Generation
mono: RAG
prefix: RG
order: 2
summary: Chunking, embeddings, vector search, hybrid retrieval, reranking, grounding and evaluating RAG systems.
---
## Intermediate

### Q: Walk through a RAG pipeline. Which chunking choices matter most? {theory}
RAG answers questions from your own documents by retrieving relevant text and giving it to the model as context.

```mermaid
flowchart LR
  D[Documents] --> C[Chunk + metadata] --> E[Embed] --> V[(Vector index)]
  Q[User question] --> QE[Embed query] --> R[Retrieve top k: vector + keyword]
  V --> R --> RR[Rerank] --> P[Prompt with sources] --> L[LLM] --> A[Answer with citations]
```

1. **Ingest:** extract text (PDF, HTML, Word), clean it, split into chunks, and attach metadata (document, section, product, effective date, access rights).
2. **Embed and index:** turn each chunk into a vector with an embedding model and store it in a vector store (pgvector, OpenSearch, a managed vector database).
3. **Retrieve:** embed the question, fetch the nearest chunks, and usually combine with keyword search (BM25) for exact terms such as policy numbers and clause IDs.
4. **Rerank** the candidates with a cross-encoder or reranking model and keep the best few.
5. **Generate:** prompt the model to answer only from the provided sources and cite them.

Chunking choices that matter:
- **Split on structure** (headings, clauses, table rows) rather than fixed character counts, so a chunk holds one complete idea.
- **Size:** a few hundred tokens is a common start. Too small loses context; too large dilutes the match. Use a small overlap.
- **Carry context into the chunk:** prepend the document title and section path ("Health Plan Gold > Exclusions > Dental") so the chunk makes sense alone.
- **Keep metadata** for filtering (only the customer's plan, only the current version) and for access control.

Evaluate retrieval separately from generation: measure whether the right chunk appears in the top k for a set of real questions.

## Experienced

### Q: Your RAG assistant gives confident but wrong answers about insurance policy terms. How do you diagnose and fix it? {scenario}
First find which stage fails. Build a test set of 50 to 100 real questions with the correct answer and the source clause, then trace each failure.

**Retrieval failures** (the right clause was not in the context):
- Wrong or outdated document version retrieved: filter by product, plan and effective date in metadata; remove superseded versions from the index.
- Exact terms missed by vector search ("Rider 7B", clause numbers): add hybrid keyword search.
- Chunks split a clause from its exceptions: re-chunk on document structure and include section headings.
- Relevant chunk ranked low: add a reranker and retrieve more candidates before reranking.

**Generation failures** (the clause was there but the answer was wrong):
- Prompt the model to answer only from the sources, quote the clause, cite the document and section, and say "I can't find this in the policy" when the sources do not cover it.
- Put the most relevant sources first and keep the context short.
- Use structured output (answer, citations, confidence) and check that each citation exists in the retrieved text.

**Guardrails for a regulated domain:** route coverage decisions and low-confidence answers to a human, show the cited clause to the user, log question, sources and answer for audit, and run the evaluation set in CI on every change to prompts, models, chunking or the index. Track groundedness (answer supported by sources) and retrieval recall as metrics over time.
