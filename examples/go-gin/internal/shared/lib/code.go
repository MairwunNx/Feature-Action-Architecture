package lib

import "crypto/rand"

const alphabet = "abcdefghijkmnpqrstuvwxyz23456789"

// NewCode makes a short code. The shorten action takes it as a dependency, so a test can fix the code.
type NewCode func() string

// RandomCode makes a random 6-character code, such as "k3x9q2".
func RandomCode() string {
	b := make([]byte, 6)
	rand.Read(b)
	for i := range b {
		b[i] = alphabet[int(b[i])%len(alphabet)]
	}
	return string(b)
}
