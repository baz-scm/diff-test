# Payments rules

These rules apply to `services/payments/`.

1. Payment handlers must call `audit.Log` before they return. Handlers must also write `audit.TraceId`.
2. Charge amounts must go through `payments.ValidateAmount` before any capture.
3. Refunds must record a `ledger.Refund` entry with the original charge id.
