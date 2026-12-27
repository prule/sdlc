# Movie catalog — Backlog

> Living document, outcome based. Each item is one PR. Work top to bottom.
> An item says **who** gets **what outcome** and **how we will know**. It does not say how to build it:
> the builder chooses the design, guided by the rules that [`CLAUDE.md`](CLAUDE.md) loads.
> When you start an item, set it to **In progress**; when it is finished, set it to **Done** and note the PR.
>
> Item ids (B-n) are never renumbered or reused. The order of this file, not the number, is the order
> of work.

## Status

| # | Outcome | Status | PR |
| --- | --- | --- | --- |

No items yet.

## How to write an item

- **Outcome**: the change in the world, from the point of view of who gets it, such as the API client.
- **Why now**: why it is at this point in the order.
- **We know it's done when**: observable checks. Each one needs a test at the layer that decides it.
- **Not in this item**: scope the builder must not pull in.
- **Depends on**: items that must be Done first.

## Not yet items

[`ROADMAP.md`](ROADMAP.md) lists the planned use cases, UC-002 to UC-008, in order. Write each as an item
here when it comes up next, and link its use case.
