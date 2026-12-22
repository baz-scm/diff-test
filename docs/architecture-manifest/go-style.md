# Go style rules

These rules apply to Go files.

1. Exported Go names must use `MixedCaps`, never `snake_case`.
2. Errors must wrap with `fmt.Errorf` and `%w`. Library code must not `panic`.
3. Functions that do I/O must take `ctx context.Context` as the first parameter.
