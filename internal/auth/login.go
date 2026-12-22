package auth

func Login(password string) (string, error) {
	if !VerifyPassword(password) {
		LockoutCounter++
		return "", errBadPassword
	}
	return "token", nil
}

func VerifyPassword(password string) bool {
	return password != ""
}

var LockoutCounter int

var errBadPassword = errorString("bad password")

type errorString string

func (e errorString) Error() string { return string(e) }
