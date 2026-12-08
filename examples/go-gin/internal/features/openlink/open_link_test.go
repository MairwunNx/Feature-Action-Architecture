package openlink

import (
	"context"
	"errors"
	"testing"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/shared/lib"
)

type fakeLinks struct {
	link.Dal
	links map[string]*link.Link
}

func (f *fakeLinks) FindByCode(_ context.Context, code string) (*link.Link, error) {
	return f.links[code], nil
}

func (f *fakeLinks) AddClick(_ context.Context, code string) error {
	f.links[code].Clicks++
	return nil
}

func TestReturnsTheURLAndCountsTheClick(t *testing.T) {
	links := &fakeLinks{links: map[string]*link.Link{"abc123": {Code: "abc123", URL: "https://example.com/"}}}

	target, err := newOpenLink(links)(context.Background(), "abc123")

	if err != nil || target != "https://example.com/" {
		t.Fatalf("got %q, %v", target, err)
	}
	if clicks := links.links["abc123"].Clicks; clicks != 1 {
		t.Fatalf("clicks %d", clicks)
	}
}

func TestUnknownCodeIsNotFound(t *testing.T) {
	_, err := newOpenLink(&fakeLinks{links: map[string]*link.Link{}})(context.Background(), "nope")

	if !errors.As(err, &lib.NotFoundError{}) {
		t.Fatalf("got %v", err)
	}
}
