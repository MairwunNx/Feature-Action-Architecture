package lib

// InvalidInputError means the input breaks a business rule. The app answers 400.
type InvalidInputError struct{ Message string }

func (e InvalidInputError) Error() string { return e.Message }

// NotFoundError means the thing the client asked for doesn't exist. The app answers 404.
type NotFoundError struct{ Message string }

func (e NotFoundError) Error() string { return e.Message }
