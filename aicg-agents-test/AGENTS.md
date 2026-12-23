# Payments service rules

- Every public function in `aicg-agents-test/` must log the request ID with each error.
- Never catch an exception and ignore it. Re-raise it or log it with the request ID.
