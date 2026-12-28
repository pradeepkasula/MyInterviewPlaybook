---
track: ai
slug: agents
title: AI Agents and Agentic Systems
mono: Agt
prefix: AG
order: 3
summary: Tool use, agent loops, planning, memory, multi-agent patterns, MCP, guardrails and operating agents in production.
---
## Experienced

### Q: What is the difference between an LLM workflow and an agent, and when should you not build an agent? {theory}
- **Workflow:** your code decides the steps. The LLM is called at fixed points (classify, extract, summarize, draft), and control flow is ordinary code. Predictable, testable and cheap.
- **Agent:** the model decides the steps. It runs in a loop: read the goal and context, choose a tool, read the result, decide what to do next, and stop when done. Flexible, but less predictable, slower and harder to test.

Common building blocks between the two: prompt chaining, routing to specialized prompts, running calls in parallel and voting, and an orchestrator that delegates to workers.

Choose an agent only when the path genuinely cannot be known in advance (open-ended research, debugging, a coding task across an unknown codebase) and when mistakes are cheap to detect and undo.

Do not build an agent when:
- the steps are known: a claim intake that always extracts, validates and routes is a workflow;
- an error is costly or irreversible (payments, policy changes) without human approval;
- latency or cost per request must be tightly bounded;
- you cannot evaluate it: without a test set and traces, you will not know whether changes help.

When you do build one: give it a small set of well-described tools with clear inputs and errors, limit iterations and spend, require approval for actions with side effects, log every step, and evaluate on realistic tasks.

### Q: An agent with tool access keeps calling the same tool in a loop and burns through its budget. How do you fix it? {scenario}
Find out why it repeats, then add limits so a loop cannot become expensive.

Typical causes, found by reading the trace:
- **The tool result does not tell the model what happened:** an empty response, a vague "error", or a huge payload the model cannot use. Return clear, short results: what was done, what was found, and for errors what to change ("no customer with ID 123; search by email instead").
- **The goal has no clear finish line:** state the success criteria and tell the agent when to stop and report.
- **Overlapping or confusing tools:** two tools that both "search" make the model alternate. Merge or rename them and describe when to use each.
- **Context grows until the model loses track:** summarize or drop old tool outputs and keep a short running plan.

Guardrails in the harness (code, not prompt):
- maximum iterations, tokens, cost and wall-clock time per task;
- detect repeats: the same tool with the same arguments N times stops the run or injects a message telling the model to change approach;
- timeouts and retries with backoff inside tools, so the model is not the retry mechanism;
- approval gates for side-effecting tools.

Then add the failing case to the evaluation set so the fix stays fixed, and alert on runs that hit the limits.

### Q: What is the Model Context Protocol (MCP), and how would you expose an internal system to agents with it? {theory}
MCP is an open protocol that standardizes how AI applications connect to tools and data. An **MCP server** exposes capabilities; an **MCP client** inside a host application (an assistant, an IDE, an agent runtime) discovers and calls them. It replaces one-off integrations per model and per app with one server that any compatible client can use.

An MCP server can expose:
- **Tools:** actions with a name, description and JSON Schema input, such as `search_policies` or `create_claim_note`.
- **Resources:** read-only data addressed by URI, such as a policy document.
- **Prompts:** reusable prompt templates.

Transports are standard input and output for local servers and streamable HTTP for remote ones, with OAuth for authorization on remote servers.

Exposing an internal policy system, the points that matter:
- **Design tools for the model, not as raw API wrappers:** a few task-level tools with clear descriptions and helpful error messages, paging and small, relevant results.
- **Security:** authenticate the user, not just the agent, so the agent acts with the caller's permissions; scope tokens narrowly; keep side-effecting tools separate and require confirmation for them; log every call for audit.
- **Treat tool outputs as untrusted input** to the model, since documents can contain prompt injection.
- **Build it** with the official SDKs (Java and Kotlin SDKs exist, and Spring AI has MCP server support), and test with real agent tasks.

### Q: A hidden instruction in an uploaded document made your agent send data to an outside address. How do you defend against prompt injection? {scenario}
Prompt injection happens when untrusted content (a document, an email, a web page, a tool result) contains text the model follows as an instruction. You cannot reliably filter it with prompts alone, so limit what a hijacked agent can do.

Immediate response: disable the affected tool, find what was sent and to whom from the tool-call logs, and treat it as a data incident.

Defences in layers:
- **Least privilege for tools:** the agent that reads customer documents should not have a general "send email" or "HTTP request" tool. Split capabilities across agents or steps.
- **Restrict destinations:** allow outbound messages only to addresses or domains that come from trusted data (the customer record), never from document text.
- **Human approval** for any action with external side effects: sending, paying, deleting, sharing.
- **Separate data from instructions:** put untrusted content in clearly marked blocks, tell the model it is data, and use a separate model call to summarize or extract from untrusted content without access to tools.
- **Watch for the exfiltration channel:** rendered links or images with data in the URL can leak data without any tool, so sanitize outputs.
- **Monitoring and tests:** log every tool call with its arguments, alert on unusual destinations, and keep a red-team test set of injection attempts that runs on every change.
