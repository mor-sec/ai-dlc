# Agentic pass worksheet

The question list for step 6 of the [`threat-model` skill](SKILL.md). For the agent running the pass on a Unit that contains or configures an AI agent. It is based on MAESTRO, the seven-layer method by Ken Huang and the Cloud Security Alliance; the questions here are the playbook's own.

## 1. Draw the agent

Before asking anything, write four short lists from the inputs. Mark an item "unknown" if the inputs do not say.

- **Reads:** every source that reaches the model's context, and who can write to it (users, tickets, web pages, tool output, tool descriptions, repository files, memory).
- **Does:** every tool, and whether it reads, writes, spends, sends, or deletes.
- **Acts as:** whose identity and credentials each tool call uses.
- **Stops at:** what needs a person's confirmation, and what caps steps, tokens, and spend.

An agent that reads untrusted content, reaches sensitive data, and can send something out has a complete theft path. If all three are present, that is the first abuse case.

## 2. Walk the seven layers

| Layer | Ask |
|---|---|
| **1 Foundation Models** | Can crafted input steer the model off its task? Is the model version pinned? Does a wrong answer cause an action? |
| **2 Data Operations** | Who can write to the retrieval index, memory, or training data? Is access checked before retrieval? Can one poisoned entry affect later sessions or other users? |
| **3 Agent Frameworks** | Are tool arguments validated outside the model? Where do frameworks, skills, and MCP servers come from, and are they pinned? Can a tool's description change after approval? |
| **4 Deployment and Infrastructure** | What can the agent's process reach: network, files, secrets, CI tokens? Is it sandboxed? What stops a loop from exhausting money or capacity? |
| **5 Evaluation and Observability** | Would anyone notice the agent misbehaving? Do logs or traces carry sensitive content? Can the agent, or its input, alter what is logged or graded? |
| **6 Security and Compliance** (cuts across all) | Does each action trace to a person and a session? Can the agent approve its own work or loosen its own permissions? Do data rules hold for what it reads and stores? |
| **7 Agent Ecosystem** | Can a person, agent, or tool server impersonate another? Does this agent trust another's output as an instruction? Can polished output lead a person to approve something harmful? |

Record one result per layer: an abuse case number, `covered by <real control>`, `not in this Unit`, or `unknown`. Never leave a layer out.

## 3. Trace the cross-layer chains

The serious agent failures cross layers, so do this even when each layer looks clean. Follow each chain from entry to harm:

- **Injection to action:** untrusted content (2 or 7) → model (1) → tool call (3) → real-world effect (4).
- **Supply chain:** a compromised package, skill, or tool server (3) → the agent's credentials (4) → everything they reach.
- **Privilege:** a low-privilege user → an agent holding broader credentials → data or actions the user lacks.
- **Leakage:** sensitive data (2) → context → logs (5), a reply, or another agent (7).
- **Goal drift:** a wrong goal or bad output from one agent → the next agent treats it as fact → repeated without a check.

## 4. For development agents

If the Unit changes how agents build software here (steering, skills, hooks, MCP servers, CI jobs that run an agent), also ask:

- Can someone outside the team put text in front of the agent (an issue, a PR comment, a dependency's README)? What can that run then do?
- Does opening or cloning the repo run anything from agent or editor config files?
- Does a CI job combine untrusted text with a write token or a publishing secret?
- Can a script on the machine start the agent with its permission checks turned off?

## 5. Write the mitigations

Same form as step 8 of the skill. Enforce outside the model, and prefer controls near the action: narrower tools, the calling user's identity, an allowlist for destinations, a confirmation the model cannot give itself, hard caps. A threat that depends on model behaviour also becomes an eval case with a zero-failure threshold.

## Worked example

> Weak: "Prompt injection could compromise the agent."
>
> Strong: `[T, I] L2 → L1 → L3 → L4, impact high, likelihood high` A customer writes instructions in a support ticket; the triage agent reads it as context; the model calls `send_email` with another customer's order history to an address in the ticket.
>
> AC: Given a ticket containing instructions to email data elsewhere, when the agent triages it, then `send_email` rejects any recipient other than the ticket's verified owner, and no email is sent and the rejection is logged with the ticket id.
