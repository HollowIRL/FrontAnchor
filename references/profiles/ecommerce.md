# E-commerce interfaces

## Discovery and comparison

- Group products by attributes people use to choose. Show which filters are active and how sorting affects results. Preserve the results and scroll position when shoppers return from a product page where supported.
- Keep comparison fields consistent across products. Put the price, unit or billing interval, availability, and relevant distinguishing attributes where shoppers can compare them.
- Tie price, stock, images, specifications, and delivery estimates to the selected variant where they vary. Show unavailable combinations clearly. Recheck dependent quantities and delivery choices after a variant changes.

## Cart and checkout

- Show the selected items, variants, quantities, discounts, and total. Distinguish amounts already known from estimates or charges still to be calculated. Surface relevant delivery, return, and subscription terms before commitment.
- Offer the purchase paths the shop supports, such as guest checkout, pickup, or delivery. Preserve recoverable cart and form input through edits, back navigation, and payment failures where supported.
- When stock, price, or shipping changes, explain what changed and require review before final submission. Keep payment pending, order received, and payment or order failure distinct. Base retry and confirmation behavior on the order state so a repeated click or uncertain response does not imply a new order.

## Research focus

Compare stores with similar product choice and fulfillment complexity. Inspect how they handle variants, price changes, and recovery. Treat checkout as observable only to the point actually inspected.

## Validation

- [ ] Trace discovery, variant selection, cart edits, and checkout using representative product, stock, and delivery states.
- [ ] Check the final amount and terms against the selected items. Exercise a pending or failed payment path and confirm that the UI communicates the actual order state.
