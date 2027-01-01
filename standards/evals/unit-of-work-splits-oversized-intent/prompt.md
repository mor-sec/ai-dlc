---
description: "Guards: split an intent that exceeds one Unit; raise a conflict with a domain invariant instead of designing around it"
tags: [regression, unit-of-work]
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Turn this into a Unit of Work at docs/units/PAY-542.md:

Finance spends two days a month on refunds by hand, about 300 of them, and last quarter 11 were paid twice. Tom in finance wants it fixed: support agents should refund a settled payment, in full or in part; customers should be able to request a refund themselves from their account page; finance should get a monthly reconciliation report; and subscriptions should stop billing when their last payment is refunded. Target is zero double refunds by 30 June 2027, Tom owns the number. We have the data and may use it. We drop it if the provider can't refund through its API.
