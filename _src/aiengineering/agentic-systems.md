---
track: aiengineering
slug: agentic-systems
title: AI Agents and Agentic Systems
mono: Agents
prefix: AG
order: 4
summary: Agents, tools, MCP, memory, orchestration and multi-agent systems.
---
## Beginner

### Q: What is an AI agent, and how does it differ from a simple LLM call? {theory}
A plain LLM call maps one input to one output. An agent wraps an LLM in a loop with tools, memory and a goal: it plans, acts (calls tools), observes results and repeats until done.

**Real-world:** Plain call: "summarize this text". Agent: "find why checkout failed, query logs, open the PR, and suggest a fix".

```mermaid
flowchart LR
  G[Goal] --> M[LLM plans] --> T[Call tool] --> O[Observe result] --> C{Done?}
  C -->|no| M
  C -->|yes| F[Final answer]
```

### Q: What is the difference between an AI agent and a chatbot? {theory}
A chatbot mainly converses and answers within a session. An agent takes actions in external systems (APIs, files, browsers), pursues multi-step goals with some autonomy, and uses memory and planning.

### Q: What is the difference between an AI agent and Agentic AI? {theory}
An AI agent is a single system that performs a task with tools. Agentic AI is the broader paradigm of autonomous, goal-driven, often multi-agent systems that plan, coordinate and adapt over long workflows.

### Q: What is Agentic AI, and how is it different from Generative AI? {theory}
Generative AI produces content in response to a prompt. Agentic AI uses generative models to decide and act toward goals, calling tools, checking results and iterating with limited human input.

### Q: What is the Plan-and-Execute agent pattern? {theory}
Plan-and-Execute first creates a full plan, then executes each step (possibly with a cheaper model), replanning if a step fails. It is more predictable and efficient than step-by-step ReAct for long tasks.

### Q: What is tool use (function calling) in LLMs, and how does it enable agents? {theory}
Function calling lets the model output a structured request to call a named function with JSON arguments; your code runs it and returns the result. This lets the LLM fetch data and take actions beyond text generation.

### Q: What is the difference between structured output and function calling? {theory}
Structured output forces the model's final answer to match a schema. Function calling lets the model choose to invoke external tools mid-conversation with arguments. One shapes the response; the other triggers actions.

### Q: What is the difference between single-agent and multi-agent systems? {theory}
A single agent has one loop and context; multi-agent systems use several specialized agents (planner, researcher, coder, reviewer) that communicate. Multi-agent helps with parallel, specialized work but adds cost and coordination complexity.

### Q: When do multi-agent systems break down, and when is a single agent the better choice? {theory}
Multi-agent systems break down with high coordination overhead, error compounding, duplicated work, shared-context confusion and cost. Prefer a single agent when the task is sequential, tightly coupled, or fits one context.

### Q: What is Model Context Protocol (MCP), and how does it standardize tool integration? {theory}
MCP (Model Context Protocol) is an open standard where MCP servers expose tools, resources and prompts, and any MCP client (Claude, IDEs) can connect to them. It replaces custom integrations per app with one protocol.

**Real-world:** One Postgres MCP server works in many AI clients without rewriting.

### Q: What is the difference between MCP and an API? {theory}
An API is a specific service interface designed for developers with its own format. MCP is a uniform protocol layer that wraps APIs so AI clients can discover and use them with the same mechanism.

### Q: What is the A2A (Agent-to-Agent) Protocol, and how is it different from MCP? {theory}
A2A (Agent-to-Agent, from Google) lets independent agents discover each other (agent cards), delegate tasks and exchange results. MCP connects an agent to tools and data; A2A connects agents to other agents.

### Q: What are AI SubAgents? {theory}
SubAgents are specialized agents spawned by a main agent for focused subtasks, each with its own context, prompt and tools. They keep the main context clean, run in parallel and return only a condensed result.

**Real-world:** A coding agent spawns a research subagent to read 50 files and return a 10-line summary.

### Q: What are the different types of agent memory (short-term, long-term, episodic)? {theory}
Short-term memory is the active context window. Long-term memory persists across sessions (facts, preferences). Episodic memory stores past events/trajectories and how they went. Semantic memory holds general facts; procedural memory holds how-to skills.

### Q: What is an agent loop, and how does it decide when to stop? {theory}
The agent loop: call the model, if it requests tools run them, append results, repeat. It stops when the model returns a final answer, a goal check passes, or limits (max steps, tokens, time, cost) are hit.

### Q: What are Agent Skills? {theory}
Agent Skills are packaged folders of instructions, scripts and resources (a SKILL.md plus files) that an agent loads on demand when relevant. They add reusable expertise without bloating the base context.

**Real-world:** A "create-invoice" skill with template and script loaded only when asked.

### Q: What are the security risks of agentic systems, and how do you mitigate them? {theory}
Risks: prompt injection, data exfiltration, excessive permissions, destructive actions, tool misuse, runaway cost, supply-chain risk in plugins. Mitigate with least privilege, sandboxing, approvals, allowlists, logging, spend limits and output filtering.

### Q: What is the difference between reactive and proactive agents? {theory}
Reactive agents respond to events or user requests. Proactive agents monitor context and initiate actions on their own (alerts, follow-ups), which needs stronger guardrails and user trust.

### Q: What is the human-in-the-loop pattern for agents, and when is it needed? {theory}
Human-in-the-loop inserts approval or review before sensitive steps (payments, deletes, external emails) or when confidence is low. Use it for irreversible, high-risk or regulated actions.

### Q: What is agent reflection, and how does it improve agent performance? {theory}
Reflection lets an agent critique its own output or trajectory and revise (Reflexion, self-critique). It improves quality on coding, writing and reasoning at the cost of more tokens, and works best when feedback is concrete (tests, errors).

### Q: What is the difference between code-generating agents and tool-calling agents? {theory}
Tool-calling agents choose from predefined tools. Code-generating agents write and run code (e.g., Python) to solve tasks, which is more flexible and composable but needs strict sandboxing.

### Q: What is agent orchestration, and how do you implement it? {theory}
Orchestration coordinates which agent or tool runs when: a supervisor/router agent, a graph/state machine, or a workflow engine, handling handoffs, parallelism, retries and shared state.

### Q: What is Sakana Fugu, and how does it orchestrate a team of AI models? {theory}
Sakana Fugu is a multi-agent orchestration system delivered as one OpenAI-compatible model API. Its coordinator LLM breaks a task down, assigns roles (thinker, worker, verifier) to a pool of frontier models, checks their work and synthesizes the final answer, so users get multi-model results from a single endpoint.

### Q: What is the difference between LangChain, LangGraph, and LangSmith? {theory}
LangChain: components and integrations to build LLM apps. LangGraph: orchestration of stateful, cyclic agent workflows. LangSmith: observability, tracing, evaluation and prompt management platform.

### Q: What is OKF (Open Knowledge Format)? {theory}
OKF (Open Knowledge Format, from Google Cloud, June 2026) is an open spec for packaging organizational knowledge as a directory of Markdown files with YAML frontmatter, one concept per file and cross-linked like a wiki. Agents can read it from any tool, it can be version-controlled, and it records provenance and freshness. It complements RAG and MCP rather than replacing them.

## Intermediate

### Q: AI Agent Memory {theory}
Agent memory covers what the agent keeps: short-term (current context), long-term (vector/DB facts, preferences), episodic (past experiences/trajectories), semantic (knowledge) and procedural (learned skills/instructions). It is written, retrieved and summarized so the agent stays consistent across sessions.

### Q: Harness Engineering in AI {theory}
Harness engineering is designing everything around the model: tools, prompts, context management, permissions, sandbox, hooks, retries, evaluation and feedback loops. A good harness turns a capable model into a dependable system.

### Q: What matters more for an agentic coding tool like Claude Code: the model or the harness? {theory}
Both matter, but the harness often decides real-world results. A strong model in a poor harness (bad tools, context bloat, no verification) fails; a well-built harness with good file tools, test runs, planning and context compaction gets far more from the same model.

**Real-world:** Same model scores very differently across coding agents with different scaffolding.

### Q: Explain the ReAct (Reasoning + Acting) agent architecture. {theory}
ReAct agents alternate reasoning and tool actions in a loop (Thought -> Action -> Observation) until they can answer. It is simple, flexible and transparent but can wander or loop without limits.

### Q: How do you design and define tools for an AI agent? {theory}
Give each tool a clear name, one purpose, a precise description with when to use/not use it, typed parameters with examples, helpful error messages, and idempotent safe behavior. Keep the tool count small and responses concise.

### Q: How does an agent decide when to call a tool versus answering from its own knowledge? {theory}
The model decides from tool descriptions, the question and its confidence. Improve this by clear descriptions, instructions like "use the search tool for anything after 2024", and evals on tool-choice accuracy.

### Q: How does MCP differ from traditional function calling? {theory}
Function calling is a model capability inside one app: you define tool schemas per request. MCP is a standard protocol for discovering and invoking tools across processes and vendors, with servers you can reuse and share.

### Q: How do you handle agent failures and implement error recovery? {theory}
Use retries with backoff, timeouts, validation of tool outputs, fallbacks to alternate tools or models, checkpointing for resume, clear error messages fed back to the model, step limits, and escalation to a human.

### Q: How does context compaction work? {theory}
When context nears the limit, the agent summarizes older turns and tool outputs into a compact note, keeps key decisions, file paths and open tasks, drops raw noise, and continues with the summary plus recent messages.

### Q: Loop Engineering {theory}
Loop engineering is designing the agent's iteration cycle: how it plans, acts, verifies and decides to continue or stop, including exit criteria, retry policy, verification steps (tests, linters) and budgets. Reliable agents get most of their quality from a good loop.

### Q: Graph Engineering {theory}
Graph engineering models an agent workflow as a graph of nodes (steps, agents, tools) and edges (conditions), with shared state, branching, loops and checkpoints (as in LangGraph). It makes control flow explicit, debuggable and resumable.

### Q: How AI Agents Communicate? {theory}
Agents communicate through shared message threads, handoffs, shared state/memory, tool/API calls, MCP for tools, and A2A or message queues for agent-to-agent tasks. Structured messages (JSON) reduce ambiguity.

### Q: How do you evaluate and test AI agents? {theory}
Evaluate task success rate, tool-call correctness, trajectory quality, cost, latency, safety violations and recovery from errors. Use end-to-end scenario tests, simulated environments, LLM judges and human review, and trace every step.

### Q: How do you manage token consumption and cost in long-running agent workflows? {theory}
Set token and step budgets, compact context, cache prompts, use smaller models for easy steps, limit tool output size, stop early on success, and track cost per task.

### Q: How do you implement guardrails for AI agents to prevent harmful actions? {theory}
Guardrails: input and output classifiers, tool allowlists and argument validation, permission scopes, rate and spend limits, sandboxing, policy checks before actions, and human approval for risky operations.

### Q: How do you handle multi-modal inputs and outputs in agentic systems? {theory}
Use multimodal models, pass images/audio as inputs, add tools for OCR, transcription or image generation, store media references instead of raw bytes in context, and validate outputs per modality.

### Q: How do you implement state management in complex agent workflows? {theory}
Keep an explicit state object (messages, plan, tool results, status) in a store, checkpoint after each step, make steps idempotent, support resume and replay, and separate durable state from the prompt window.

### Q: How do you build a customer support agent with escalation logic? {theory}
Classify intent, answer from a knowledge base with RAG, call tools (order lookup, refund), track confidence and sentiment, and escalate to a human on low confidence, policy exceptions, repeated failure or an angry customer, passing the full context.

### Q: How do you build a code execution agent safely using sandboxed environments? {theory}
Run generated code in an isolated sandbox (container/microVM like gVisor or Firecracker) with no secrets, restricted network, CPU/memory/time limits, read-only mounts, and capture stdout/stderr to return to the agent.

### Q: How do Computer-Use Agents work? {theory}
Computer-use agents take screenshots, a vision-language model decides the next action (click coordinates, type, scroll), a harness executes it on a real or virtual desktop, and the loop repeats with a new screenshot. They need sandboxing and approvals.

### Q: How do Browser Agents work? {theory}
Browser agents read pages through DOM/accessibility trees or screenshots, then act with click/type/navigate commands, looping until the goal is met. They handle logins, forms and research, but must guard against prompt injection on web pages.

### Q: How does LangChain work? {theory}
LangChain is a framework of building blocks (models, prompts, chains, tools, retrievers, memory, output parsers) to compose LLM apps and agents with integrations to many providers and vector stores.

### Q: How does LangGraph work? {theory}
LangGraph models agent workflows as stateful graphs: nodes (LLM calls, tools), edges (conditional routing), shared state, loops, checkpoints, persistence and human-in-the-loop interrupts. It suits long-running, controllable agents.

## Scenarios and design

### Q: Your agent reads untrusted content (emails, web pages, documents) and can call tools. How do you prevent indirect prompt injection and data exfiltration? {scenario}
Treat all external content as untrusted data. Isolate it from instructions, strip or flag instructions in it, restrict tools after reading untrusted content, block outbound data to unknown domains, require approval for sensitive actions, and monitor for exfiltration patterns.

**Real-world:** Email-reading agent should not be able to send mail to arbitrary addresses after reading an email.

### Q: Your AI agent is stuck in an infinite loop. How do you detect and break the cycle? {scenario}
Detect repeated identical actions, cycles in state, or no progress; enforce max steps and timeouts; add loop-breaking prompts (try a different approach); escalate to a human; and log traces to find the cause.

### Q: Your AI agent gets conflicting answers from different tools. How does it reconcile them? {scenario}
Add source reliability and timestamps, ask the agent to compare and explain discrepancies, call a third tool to verify, prefer authoritative systems of record, and surface uncertainty to the user.

### Q: Your AI agent burns too many tokens per task. How do you reduce token consumption? {scenario}
Reduce prompt size, compact history, return concise tool outputs, cache static context, use cheaper models for subtasks, stop early, and avoid redundant tool calls.

### Q: Your AI agent keeps exceeding its budget per task. How do you enforce budget limits? {scenario}
Track cost per step, enforce hard token/dollar budgets in the harness, stop or ask for approval when approaching limits, and use cheaper models and caching.

### Q: Your AI agent hallucinates tool capabilities and passes wrong inputs. How do you fix it? {scenario}
Provide exact tool schemas with examples, validate arguments before executing, return clear errors for the model to correct, use constrained decoding, reduce tool count, and add few-shot tool-use examples.

### Q: Your AI agent deleted a production database. How do you prevent irreversible actions? {scenario}
Use least-privilege credentials (read-only by default), require human approval for destructive operations, dry-run/preview modes, soft deletes and backups, separate production access, and sandboxed environments. Never let an agent hold production admin rights.

**Real-world:** A coding agent should get a dev database, not production credentials.

### Q: Your AI agent has many tools, but keeps picking the wrong one. How do you improve tool selection? {scenario}
Fewer, well-named tools, clearer descriptions with when to use and when not, tool search/retrieval that loads only relevant tools, grouping into sub-agents, routing, and evals measuring tool-selection accuracy.

### Q: Your AI agent takes too long to complete a task. How do you speed it up? {scenario}
Parallelize independent tool calls and subagents, cache results, use faster models for simple steps, trim context, stream progress, precompute common data, and limit planning overhead.

### Q: Your long-running agent drifts after hours and confidently works on the wrong thing. How do you diagnose and fix it? {scenario}
Drift comes from context rot, forgotten goals, and compounding errors. Diagnose with traces and goal-alignment checks; fix by restating the goal and plan periodically, using a persistent task list or notes file, compaction with pinned objectives, checkpoint reviews, and verifier steps.

### Q: Your LLM selects the right tool but extracts the wrong parameters. How do you fix parameter extraction? {scenario}
Improve the parameter schema (types, enums, descriptions, examples), ask for missing parameters instead of guessing, validate and re-prompt on errors, use constrained decoding, and pass needed context explicitly.
