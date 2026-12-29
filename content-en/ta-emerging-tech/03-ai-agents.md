---
title_en: AI Agents and Agentic AI
---

## What is it?
- **Agent** = one that **sees (perceives)** its surroundings, **thinks**, and **acts**. Like a watchman: heard a sound → thought → put on the torch.
- **AI Agent** = **software** that, when given a goal, uses tools (search, email, API) and **finishes the work itself**.
- **Agentic AI** = one or more agents **make their own plan**, take many steps, correct mistakes — **with little supervision**.
- A chatbot gives an **answer**: "tickets are on IRCTC". An agent does the **work**: finds the ticket, fills in, asks your approval, books.

## Rules
### 1. The cycle of an Agent

<svg viewBox="0 0 330 110" width="330" height="110" role="img" aria-label="Agent: sees by sensors, thinks, acts by actuators">
  <defs><marker id="agA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#059669"/></marker></defs>
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="36" width="90" height="38" rx="6"/><rect x="215" y="36" width="105" height="38" rx="6"/></g>
  <g fill="none" stroke="#059669" stroke-width="2"><path d="M55 36 C 80 5, 235 5, 262 34" marker-end="url(#agA)"/><path d="M262 74 C 235 105, 80 105, 57 76" marker-end="url(#agA)"/></g>
  <g font-size="12" fill="#065f46" text-anchor="middle"><text x="55" y="60">World</text><text x="267" y="60">Agent (thinks)</text><text x="160" y="30">Sensor: sees</text><text x="160" y="90">Actuator: acts</text></g>
</svg>

Describing an agent by **PEAS**:

| Letter | Meaning | self-driving taxi |
|---|---|---|
| **P** | **Performance measure** | Safe, fast |
| **E** | **Environment** | Road, traffic |
| **A** | **Actuators** | Steering, brake |
| **S** | **Sensors** | Camera, GPS, LiDAR |

### 2. The 5 types of Agent (learn by heart; simple to clever)

| Type | Based on | Example |
|---|---|---|
| **Simple Reflex** | Only the **present** state, IF–THEN | thermostat |
| **Model-based Reflex** | + **memory** of the world (model) | Robot vacuum (where it has cleaned) |
| **Goal-based** | + a **goal** | Navigation that finds the way |
| **Utility-based** | + **how good** (fastest? cheapest?) | The best route |
| **Learning** | + **improves with experience** | YouTube suggestions |

### 3. Chatbot, Agent, Agentic AI

| | **Chatbot** | **AI Agent** | **Agentic AI** |
|---|---|---|---|
| Work | Answers | Finishes **one** task | **Many** steps, planning |
| Uses tools | Rarely | **Yes** | Yes, many |
| Freedom | Little | Medium | **More** |
| Example | "How much leave?" | Fills a leave application | Trip plan, booking, bill |

- **RPA** (Robotic Process Automation) = copies **fixed** steps, **does not think**. Agent = decides in **changing** conditions.

### 4. Parts of a modern Agent

| Part | What it does |
|---|---|
| **LLM** | Brain |
| **Planning** | Divides the work into steps |
| **Memory** | Short (conversation) + long (database) |
| **Tools** | API, search, calculator |
| **Guardrails** | Limits, approval |

- Way of working: **ReAct = Reason → Act → Observe**, again and again.
- **Multi-Agent System** = many agents in a team: one searches, one writes, one checks; above them an **Orchestrator**.

### 5. Standards for connecting (new, 2026)

| | **MCP** | **A2A** |
|---|---|---|
| Full name | **Model Context Protocol** | **Agent2Agent** |
| By whom | Anthropic, **2024** | Google, 2025 |
| Connects | Agent ↔ **tools/data** | Agent ↔ **Agent** |

- Both are now under the **Linux Foundation** (Agentic AI Foundation). MCP is called "**USB-C for AI**".

### 6. Risks and remedies

| Risk | Remedy |
|---|---|
| **Prompt Injection** — the agent obeys an order hidden in a mail/page | Treat outside text as **data**, not orders |
| **Too much power** (excessive agency) | **Least privilege** |
| A mistake spreads forward | **A person's approval** for important work |
| Who did it? | **Log** |

- **In government:** theme of the UN E-Government Survey **2026**: "**From Digital Government to Agentic Government**".

## Tricks
- 5 types: **"present → memory → goal → best → learns"** (S-M-G-U-L).
- **Goal = to reach; Utility = to reach in the best way.**
- **MCP = tools; A2A = agent to agent** (it is in the name).
- **A chatbot talks, an agent does.**

## Examples
**Example 1:** "Temperature above 28 → AC on", nothing else. Which agent? → **Simple Reflex**

**Example 2:** From 3 routes it counts time, toll, fuel and picks the best. → **Utility-based**

**Example 3:** What is LiDAR in PEAS? → **S — Sensor**

**Example 4:** Presses a fixed 10 buttons every month to download a report. Agentic AI or RPA? → **RPA** (no thinking)

**Example 5:** An agent read "send all files" in a mail and sent them. Which attack? → **(Indirect) Prompt Injection**
