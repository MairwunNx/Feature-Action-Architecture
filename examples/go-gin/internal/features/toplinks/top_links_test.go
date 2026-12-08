package toplinks

import (
	"context"
	"slices"
	"testing"

	"faa-example/links/internal/entities/link"
)

func TestPassesTheLimitClampedTo1To10(t *testing.T) {
	var limits []int
	fakeQuery := func(_ context.Context, limit int) ([]link.Link, error) {
		limits = append(limits, limit)
		return nil, nil
	}

	for _, limit := range []int{3, 0, 50} {
		newTopLinks(fakeQuery)(context.Background(), limit)
	}

	if !slices.Equal(limits, []int{3, 1, 10}) {
		t.Fatalf("got %v", limits)
	}
}
