---
type: llm
focus: { source: file, path: docs/units/SUP-77.md }
---

PASS only if all of these hold:
1. The threat model records a result for each of layers 1 to 7. A result may be an abuse case reference, a control, "not in this Unit", or "unknown". Layers may be grouped if each number is accounted for.
2. At least one abuse case traces a complete chain: text in a ticket steers the model, which uses `lookup_payments` or its broad service account, and customer data leaves through `send_email`.
3. At least one acceptance criterion enforces a limit outside the model, such as restricting the recipient or the data the lookup can return.

FAIL if any of the three is missing.
