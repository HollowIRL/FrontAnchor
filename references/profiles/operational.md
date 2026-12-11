# Operational interfaces

## Records and recurring work

- Use the actual roles, record types, permissions, actions, and state transitions. Organize navigation by task or entity and keep frequent destinations within reach.
- Preserve relevant filters, sort, search, selection, and scroll position between a list and details where supported. Retain sensitive work context only for its intended session.
- Choose density by task frequency and decision needs. A compact queue can surface state and priority; a table supports attribute comparison; a detail panel supports inspection; a board fits an established staged workflow. Summaries and charts need a workload question they can answer. Preserve comparison and actions when reflowing dense records.
- Show active filters and search scope. Distinguish an empty collection from no matching results. Place frequent actions next to the affected records and distinguish destructive actions from routine work.
- For bulk actions, show how many records and which selection scope will be affected, including across filtered or paginated results.

## State and recovery requirements

- Distinguish loading, empty, unavailable, stale, unauthorized, and failed states as applicable. Use system evidence for availability, freshness, and success. Distinguish acceptance of an asynchronous request from completion.
- Preserve recoverable input after failure where feasible. Confirm actions when their impact or irreversibility warrants it. Offer undo only if the operation supports it.
- Enforce permissions in the application. Hiding a control only changes its visibility.

## Research focus

Look for real interfaces with comparable queues, record comparison, scheduling conflicts, or bulk selection. Observe the path from finding a record through acting and returning to work, including realistic failure states.

## Validation

- [ ] Complete the main workflow and a relevant recovery path. Verify search scope, bulk selection across pages, preserved list context, and actual action outcomes where applicable.
