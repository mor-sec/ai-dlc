# STRIDE worksheet

The question list for step 5 of the [`threat-model` skill](SKILL.md). For the agent running the pass.

## The six questions

| | Threat | Property it breaks | Ask at each element and boundary |
|---|---|---|---|
| **S** | Spoofing | Authentication | Can a caller, service, or callback pretend to be someone else? |
| **T** | Tampering | Integrity | Can data, code, or a message be changed in transit, at rest, or between check and use? |
| **R** | Repudiation | Non-repudiation | Can someone act and later deny it, because no trustworthy record ties the act to them? |
| **I** | Information disclosure | Confidentiality | Can data reach someone who should not see it, including through errors, logs, or timing? |
| **D** | Denial of service | Availability | Can someone exhaust, lock, or block this, or run up its cost? |
| **E** | Elevation of privilege | Authorization | Can a caller do something their role does not allow, or reach another tenant's records? |

## Which questions apply where

| Element | S | T | R | I | D | E |
|---|---|---|---|---|---|---|
| External entity (user, provider, third-party system) | ✓ | | ✓ | | | |
| Process (service, handler, job, model call) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Data store (table, bucket, queue, index) | | ✓ | ask if it holds logs or audit records | ✓ | ✓ | |
| Data flow (request, event, file transfer) | | ✓ | | ✓ | ✓ | |

The chart prompts; it does not limit. A real threat outside it stays in. An AI agent can be a process, a data store, and an actor at once, so ask all six questions of it.

## Second-order check

A first threat often brings a second. For each one kept, ask what it lets the actor do next. An eavesdropped token (I) becomes a spoofed session (S), and an edited log (T) becomes a denied action (R). Tag the abuse case with every letter that applies.

## When the asset is personal data

STRIDE covers attackers, not lawful-looking misuse by the system itself. If the Unit handles PII, also ask whether it links records that were separate, identifies someone who was anonymous, collects or keeps more than the story needs, or leaves the person unaware or unable to object. These questions follow the LINDDUN privacy method. A yes is an abuse case, or an open question for the privacy owner.

## Worked example

> Weak: "An attacker could tamper with the payment."
>
> Strong: `[S, E] impact high, likelihood medium` A logged-in customer (entry: `POST /payments/{id}/retry`) sends another customer's payment id; the handler loads it without an ownership check; the stolen card token is charged.
>
> AC: Given a payment owned by customer A, when customer B requests a retry, then the response is 404, and no authorization is attempted and no event is published.
