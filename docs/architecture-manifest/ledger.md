# Ledger rules

These rules apply to refunds.

1. Ledger writes must include a `ledger.Refund` id.
2. Ledger writes must keep the original charge id.
3. Ledger writes must not delete posted refund rows.
