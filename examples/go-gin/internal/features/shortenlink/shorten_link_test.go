package shortenlink

import (
	"context"
	"errors"
	"testing"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/shared/infra"
	"faa-example/links/internal/shared/lib"
)

type fakeLinks struct {
	link.Dal
	saved map[string]string
}

func (f *fakeLinks) Create(_ context.Context, code, url string) (link.Link, error) {
	f.saved[code] = url
	return link.Link{Code: code, URL: url}, nil
}

func newTestAction(links link.Dal) shortenLink {
	return newShortenLink(links, func() string { return "abc123" }, infra.Config{BaseURL: "https://s.example"})
}

func TestSavesTheURLUnderANewCode(t *testing.T) {
	links := &fakeLinks{saved: map[string]string{}}

	res, err := newTestAction(links)(context.Background(), "https://example.com/a/long/path")

	if err != nil || res != (result{Code: "abc123", ShortURL: "https://s.example/abc123"}) {
		t.Fatalf("got %+v, %v", res, err)
	}
	if links.saved["abc123"] != "https://example.com/a/long/path" {
		t.Fatalf("saved %v", links.saved)
	}
}

func TestRefusesAnythingButHTTPAndHTTPS(t *testing.T) {
	_, err := newTestAction(&fakeLinks{})(context.Background(), "javascript:alert(1)")

	if !errors.As(err, &lib.InvalidInputError{}) {
		t.Fatalf("got %v", err)
	}
}
