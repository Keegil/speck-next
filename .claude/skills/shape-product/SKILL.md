---
name: shape-product
description: Use for product briefs, deciding who to serve first, choosing what to build or leave out, and revising product direction. Skip routine implementation even if product.md is missing.
---

# Define the product direction

Turn the request into enough shared understanding to make the next useful decision. The result may be a short brief, a revised product promise, or a recommendation to stop.

## Start with what is already known

Read the user's request and relevant existing decisions, product behavior, and records. Separate settled choices from assumptions and consequential unknowns. Preserve unrelated agreed behavior; make intended removals explicit.

Use the owner's stated scope and budget. A personal tool need not become a business, and a product need not use AI. Ask one or two questions at a time only when the answer changes the user outcome, risk, or order. Give a recommendation and explain the consequence of the choice.

## Resolve the uncertainty that matters

- Describe who needs what result, in what situation, and what the first useful version lets them accomplish. Use a concrete example to expose ambiguous promises.
- Let relevant current alternatives, standards, and first principles inform product form. Surface weak assumptions and familiar patterns that unnecessarily burden users. When agreed ambition calls for it, rethink the form from the job and current capabilities; preserve settled direction and scope.
- Name what must hold across the product. Turn a broad promise into a situation that distinguishes success from a convincing miss. For example, can a first-time visitor find the right entrance in a full program without reading every event? Keep the source and the behavior together. Label consequential guesses until the owner or evidence settles them.
- Explain what in the design produces durable properties and how a consequential tradeoff affects them.
- Test uncertain claims against users, current alternatives, domain evidence, or a small working example. A differentiator must exist on the actual delivery path. When a cheap build would answer the question, run that experiment instead of extending the interview.
- Set a foundation's due point from its consequences: for example, access control before exposing private data to another user. Apply protections to the affected behavior, even in a small first version.

For unresolved audience, value, feel, or scope questions, select from [shaping questions](references/questions.md). For external comparisons or unfamiliar capabilities, use [research guidance](references/research.md). Load only the reference needed for the current decision.

## Leave a usable result

State the outcome, scope, constraints, assumptions and next action. Keep exploration in chat when that suffices. When a direction becomes durable, carry the chosen examples and their sources into the relevant parts of `product.md`. Leave discarded ideas out of the instructions. The repository-root `templates/product.md` is optional. Preserve exact wording when attributing a quote to the owner.

Stop when the requested decision is supported, or enough is known to build the next slice. Agreement in ordinary conversation suffices for owner choices. A substantive proposal still needs independent review before it is treated as accepted; contributing to the proposal does not count as that review.

Use `map-build` only if dependencies need ordering. A settled brief with a single useful slice can go straight to implementation.
