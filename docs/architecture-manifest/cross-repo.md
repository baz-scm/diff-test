# Cross repo rules

These rules apply to payments on another repository.

1. Cross-repo payment handlers must call `audit.Log`.
2. Cross-repo charges must call `payments.ValidateAmount`.
3. Cross-repo refunds must write `ledger.Refund`.
