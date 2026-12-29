---
track: aiengineering
slug: ai-coding
title: Coding and Practical Implementation
mono: Code
prefix: CD
order: 13
summary: Short reference implementations for whiteboards and live coding.
---
## Experienced

### Q: Implement a basic RAG pipeline using an embedding model and a vector database. {coding}
Chunk documents, embed chunks, store in a vector DB, embed the query, retrieve top-k, and prompt the LLM with the context.

```python
chunks = splitter.split(docs)
vecs = embed(chunks)
db.upsert(zip(ids, vecs, chunks))
q = embed(query)
hits = db.search(q, k=4)
ctx = "\n".join(h.text for h in hits)
answer = llm(f"Answer using only this context:\n{ctx}\n\nQ: {query}")
```

### Q: Build a simple AI agent with tool use (e.g., calculator, web search). {coding}
Define tool schemas, call the model, execute requested tools, append results, and loop until a final answer.

```python
tools = {"calc": lambda e: eval_safe(e), "search": web_search}
msgs = [{"role": "user", "content": q}]
for _ in range(8):
    r = llm(msgs, tools=schemas)
    if not r.tool_calls: return r.text
    for c in r.tool_calls:
        out = tools[c.name](**c.args)
        msgs.append({"role": "tool", "id": c.id, "content": str(out)})
```

### Q: Implement semantic search using embeddings and cosine similarity. {coding}
Embed documents once, embed the query, compute cosine similarity and return the top results.

```python
import numpy as np
def cos(a, b): return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
scores = [cos(q, d) for d in doc_vecs]
top = np.argsort(scores)[::-1][:5]
```

### Q: Write code for different text chunking strategies (fixed-size, recursive, semantic). {coding}
Fixed splits by size with overlap, recursive splits by separators, semantic splits where similarity between sentences drops.

```python
def fixed(t, n=500, o=50):
    return [t[i:i+n] for i in range(0, len(t), n-o)]
def recursive(t, n=500, seps=("\n\n", "\n", ". ", " ")):
    if len(t) <= n: return [t]
    for s in seps:
        if s in t:
            parts, out, cur = t.split(s), [], ""
            for p in parts:
                if len(cur)+len(p) > n and cur: out.append(cur); cur = ""
                cur += p + s
            return out + ([cur] if cur else [])
    return fixed(t, n)
# semantic: embed sentences, start a new chunk when cosine(prev, cur) < threshold
```

### Q: Implement a prompt template system with variable substitution. {coding}
Use a template with named placeholders, validate that all variables are provided, and escape or delimit user content.

```python
from string import Template
tpl = Template("You are $role. Context: $ctx\nQuestion: $q")
prompt = tpl.substitute(role="support agent", ctx=ctx, q=user_q)
```

### Q: Build an evaluation pipeline for LLM outputs using LLM-as-a-judge. {coding}
Give the judge a rubric, ask for JSON with score and reason, run it over (question, answer) pairs at temperature 0 and aggregate.

```python
RUBRIC = "Score 1-5 for correctness and faithfulness to context. Return JSON {score, reason}."
def judge(q, a, ctx):
    r = llm(f"{RUBRIC}\nContext:{ctx}\nQ:{q}\nA:{a}", temperature=0)
    return json.loads(r)
scores = [judge(**row)["score"] for row in dataset]
print(sum(scores)/len(scores))
```

### Q: Implement streaming responses for an LLM API. {coding}
Request stream=true and iterate over chunks, forwarding each token to the client (SSE).

```python
for chunk in client.chat(model=m, messages=msgs, stream=True):
    tok = chunk.delta or ""
    yield f"data: {tok}\n\n"
```

### Q: Build a simple vector similarity search from scratch. {coding}
Store vectors in a matrix, normalize them, compute dot products against the query, and take the top-k with argpartition.

```python
X = X / np.linalg.norm(X, axis=1, keepdims=True)
q = q / np.linalg.norm(q)
sims = X @ q
idx = np.argpartition(-sims, k)[:k]
idx = idx[np.argsort(-sims[idx])]
```

### Q: Implement a conversation memory system for a chatbot (sliding window, summary, buffer). {coding}
Buffer memory keeps all turns, sliding window keeps the last N, summary memory compresses older turns with the LLM.

```python
class Memory:
    def __init__(self, n=6): self.msgs, self.summary, self.n = [], "", n
    def add(self, m):
        self.msgs.append(m)
        if len(self.msgs) > self.n:
            old = self.msgs[:-self.n]; self.msgs = self.msgs[-self.n:]
            self.summary = llm(f"Update summary:\n{self.summary}\nNew:\n{old}")
    def context(self): return [{"role": "system", "content": self.summary}] + self.msgs
```

### Q: Write code to detect and handle hallucinations in LLM outputs. {coding}
Check each answer claim against the retrieved context with an entailment check or LLM judge and flag or regenerate unsupported answers.

```python
claims = split_claims(answer)
bad = [c for c in claims if not supported(c, ctx)]  # NLI or LLM judge
if bad: answer = llm(f"Rewrite using only the context, remove: {bad}")
```

### Q: Implement a retry mechanism with exponential backoff for LLM API calls. {coding}
Retry on transient errors with exponentially growing delays plus random jitter and a cap.

```python
import time, random
def call(fn, tries=5):
    for i in range(tries):
        try: return fn()
        except (RateLimit, Timeout):
            time.sleep(min(30, 2**i) + random.random())
    raise RuntimeError("failed")
```

### Q: Write a function calling (tool use) handler for an LLM API. {coding}
Dispatch the model's tool call by name, validate arguments, run the function, and return the result as a tool message.

```python
REG = {"get_weather": get_weather}
def handle(call):
    fn = REG.get(call.name)
    if not fn: return {"error": "unknown tool"}
    try: return {"result": fn(**json.loads(call.args))}
    except Exception as e: return {"error": str(e)}
```

### Q: Implement a simple re-ranker for search results. {coding}
Score (query, doc) pairs with a cross-encoder and sort candidates by score.

```python
from sentence_transformers import CrossEncoder
ce = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
scores = ce.predict([(q, d) for d in docs])
ranked = [d for _, d in sorted(zip(scores, docs), reverse=True)]
```

### Q: Build a basic document parser that extracts text from PDFs and splits it into chunks. {coding}
Extract text per page with a PDF library, clean it, then split into overlapping chunks keeping page metadata.

```python
import fitz
doc = fitz.open("a.pdf")
chunks = []
for p, page in enumerate(doc):
    for c in recursive(page.get_text(), 800):
        chunks.append({"text": c, "page": p+1})
```

### Q: Write code to implement token counting and context window management. {coding}
Count tokens with the model's tokenizer and trim the oldest messages until the prompt plus the reserved output fits the window.

```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
def n(msgs): return sum(len(enc.encode(m["content"])) for m in msgs)
while n(msgs) > LIMIT - RESERVE: msgs.pop(1)  # keep system prompt at index 0
```

### Q: Build a simple prompt versioning system. {coding}
Store prompts by name and version with metadata, support get, list and rollback.

```python
class Prompts:
    def __init__(self): self.db = {}
    def save(self, name, text):
        self.db.setdefault(name, []).append(text); return len(self.db[name])
    def get(self, name, v=None): return self.db[name][(v or len(self.db[name])) - 1]
```

### Q: Implement a caching layer for LLM responses. {coding}
Hash the request (model, prompt, params), return the stored response on a hit, store on a miss with a TTL.

```python
import hashlib, json
def key(m, p, **k): return hashlib.sha256(json.dumps([m, p, k], sort_keys=True).encode()).hexdigest()
def cached(m, p, **k):
    h = key(m, p, **k)
    if h in cache: return cache[h]
    cache[h] = llm(m, p, **k); return cache[h]
```

### Q: Implement semantic caching for LLM queries (cache responses for semantically similar queries). {coding}
Embed the query, find the nearest cached query and reuse its answer if similarity exceeds a threshold (e.g., 0.92).

```python
qv = embed(q)
best, s = nearest(cache_vecs, qv)
if s > 0.92: return cache_answers[best]
ans = llm(q); cache_vecs.append(qv); cache_answers.append(ans); return ans
```

### Q: Write code to detect prompt injection attempts in user inputs. {coding}
Combine pattern rules, a classifier or LLM check, and structural delimiting of user input.

```python
PATTERNS = [r"ignore (all )?previous", r"reveal.*system prompt", r"you are now"]
def suspicious(t):
    if any(re.search(p, t, re.I) for p in PATTERNS): return True
    return classifier(t) > 0.8
```

### Q: Implement an LLM output guardrails system that checks for off-topic responses and PII leakage. {coding}
Validate the output with PII regexes/NER and a topic classifier before returning it.

```python
EMAIL = re.compile(r"[\w.]+@[\w.]+")
def check(out):
    if EMAIL.search(out): return "pii"
    if topic_score(out) < 0.5: return "off_topic"
    return "ok"
```

### Q: Build a multi-agent system where agents have different roles and collaborate on a task. {coding}
Define agents with roles and prompts, pass messages between them in a loop under a supervisor, and stop when the reviewer approves.

```python
agents = {"writer": writer_prompt, "reviewer": reviewer_prompt}
draft = run("writer", task)
for _ in range(3):
    fb = run("reviewer", draft)
    if "APPROVED" in fb: break
    draft = run("writer", f"{task}\nFeedback:{fb}")
```

### Q: Implement scaled dot-product attention with a causal mask from scratch (NumPy or PyTorch). {coding}
Compute scaled scores, apply an upper-triangular mask with -inf, softmax and multiply by V.

```python
import torch, math
def attn(q, k, v):
    d = q.size(-1)
    s = q @ k.transpose(-2, -1) / math.sqrt(d)
    mask = torch.triu(torch.ones(s.shape[-2:]), 1).bool()
    s = s.masked_fill(mask, float("-inf"))
    return torch.softmax(s, -1) @ v
```

### Q: Implement multi-head attention, then convert it to grouped-query attention. {coding}
MHA projects to H heads for Q, K and V. For GQA use fewer K/V heads (G) and repeat each across H/G query heads.

```python
q = wq(x).view(B,T,H,D).transpose(1,2)
k = wk(x).view(B,T,G,D).transpose(1,2)   # G < H
v = wv(x).view(B,T,G,D).transpose(1,2)
k = k.repeat_interleave(H//G, dim=1)
v = v.repeat_interleave(H//G, dim=1)
out = attn(q, k, v)
```

### Q: Implement a KV cache and single-step decode for causal multi-head attention. {coding}
Keep K and V of past tokens, append the new token's K and V each step, and attend with only the new query.

```python
def step(x_t, cache):
    q, k, v = wq(x_t), wk(x_t), wv(x_t)
    cache["k"] = torch.cat([cache["k"], k], 1)
    cache["v"] = torch.cat([cache["v"], v], 1)
    return attn(q, cache["k"], cache["v"])
```

### Q: Implement BPE (Byte Pair Encoding) training and encoding from scratch. {coding}
Start from characters, count adjacent pairs, merge the most frequent pair, and repeat; to encode, apply merges in learned order.

```python
def train(words, n):
    vocab = Counter(tuple(w) + ("</w>",) for w in words); merges = []
    for _ in range(n):
        pairs = Counter()
        for w, f in vocab.items():
            for a, b in zip(w, w[1:]): pairs[(a, b)] += f
        if not pairs: break
        best = max(pairs, key=pairs.get); merges.append(best)
        vocab = merge_pair(vocab, best)
    return merges
```

### Q: Implement top-k, top-p, and temperature sampling over a logits vector. {coding}
Apply temperature to logits, then filter by top-k and/or top-p, renormalize and sample.

```python
def sample(logits, T=0.8, k=50, p=0.9):
    logits = logits / T
    if k: logits[logits < torch.topk(logits, k)[0][-1]] = -float("inf")
    probs = torch.softmax(logits, -1)
    sp, si = probs.sort(descending=True)
    cut = sp.cumsum(0) > p; cut[1:] = cut[:-1].clone(); cut[0] = False
    sp[cut] = 0
    return si[torch.multinomial(sp / sp.sum(), 1)]
```

### Q: Implement an LRU cache with O(1) get/put, then add per-entry TTL. {coding}
Use a hash map plus a doubly linked list for O(1) get/put, store an expiry timestamp per entry and evict expired entries on access.

```python
from collections import OrderedDict
import time
class LRU:
    def __init__(self, cap, ttl=None): self.d, self.cap, self.ttl = OrderedDict(), cap, ttl
    def get(self, k):
        if k not in self.d: return None
        v, exp = self.d[k]
        if exp and exp < time.time(): del self.d[k]; return None
        self.d.move_to_end(k); return v
    def put(self, k, v):
        self.d[k] = (v, time.time()+self.ttl if self.ttl else None)
        self.d.move_to_end(k)
        if len(self.d) > self.cap: self.d.popitem(last=False)
```

### Q: Implement a token-bucket rate limiter for an LLM API where cost scales with tokens, then make it distributed. {coding}
Refill tokens by elapsed time and deduct estimated request tokens; for distributed use, keep the bucket in Redis with an atomic Lua script.

```python
class Bucket:
    def __init__(self, rate, cap): self.rate, self.cap, self.t, self.tokens = rate, cap, time.time(), cap
    def allow(self, cost):
        now = time.time()
        self.tokens = min(self.cap, self.tokens + (now - self.t) * self.rate); self.t = now
        if self.tokens >= cost: self.tokens -= cost; return True
        return False
```

### Q: Write an async batch processor that runs an LLM call over 50,000 documents with a concurrency limit, retries with jitter, and error isolation. {coding}
Use an asyncio semaphore for concurrency, retry with jitter, and catch errors per item so one failure doesn't stop the batch.

```python
sem = asyncio.Semaphore(50)
async def one(doc):
    async with sem:
        for i in range(4):
            try: return doc.id, await llm(doc.text)
            except Exception as e:
                await asyncio.sleep(2**i + random.random())
    return doc.id, None
results = await asyncio.gather(*(one(d) for d in docs))
```

### Q: Write a streaming SSE parser for LLM token streams that handles arbitrary chunk boundaries. {coding}
Buffer incoming bytes, split on blank lines (event boundaries), parse "data:" lines and keep any incomplete tail for the next chunk.

```python
buf = ""
def feed(chunk):
    global buf
    buf += chunk
    events = buf.split("\n\n")
    buf = events.pop()   # incomplete tail
    for e in events:
        for line in e.splitlines():
            if line.startswith("data:"): yield line[5:].strip()
```

### Q: Implement a minimal agent loop with tool dispatch, error handling, and a step budget. {coding}
Loop with a step budget: call the model, dispatch tools, return errors to the model, and stop on a final answer.

```python
def agent(task, tools, max_steps=10):
    msgs = [{"role": "user", "content": task}]
    for step in range(max_steps):
        r = llm(msgs, tools=tools)
        if not r.tool_calls: return r.text
        for c in r.tool_calls:
            try: out = run_tool(c)
            except Exception as e: out = f"error: {e}"
            msgs.append({"role": "tool", "id": c.id, "content": str(out)})
    return "step budget exhausted"
```
