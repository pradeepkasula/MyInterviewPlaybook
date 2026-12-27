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
