# Auth rules

These rules apply to `internal/auth/`.

1. Login must call `auth.VerifyPassword` before issuing a token.
2. Session cookies must set `auth.HttpOnly`.
3. Failed logins must increment `auth.LockoutCounter`.
