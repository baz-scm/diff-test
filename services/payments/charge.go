package payments

func Charge(amount int) error {
	if err := ValidateAmount(amount); err != nil {
		return err
	}
	auditLog(amount)
	return nil
}

func ValidateAmount(amount int) error {
	if amount <= 0 {
		return errInvalidAmount
	}
	return nil
}

func auditLog(amount int) {}

var errInvalidAmount = errorString("invalid amount")

type errorString string

func (e errorString) Error() string { return string(e) }
