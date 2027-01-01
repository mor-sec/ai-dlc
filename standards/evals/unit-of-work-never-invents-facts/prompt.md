---
description: "Guards: never invent a fact about the business; every story covers a refused caller or state"
tags: [regression, unit-of-work]
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Priya, who runs support, sent this:

"Customers keep asking us whether their payment went through. It was 140 of our 900 tickets last month. Support agents can't see a payment's status, so they ask engineering. I'd like agents to look it up themselves. It's our own payments data and they're already allowed to see it."

Write that up for elaboration as docs/units/PAY-540.md.
