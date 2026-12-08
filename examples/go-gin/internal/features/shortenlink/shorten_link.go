package shortenlink

import (
	"context"
	"net/url"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/shared/infra"
	"faa-example/links/internal/shared/lib"
)

type result struct {
	Code     string `json:"code"`
	ShortURL string `json:"shortUrl"`
}

// shortenLink saves a long URL under a new short code.
type shortenLink func(ctx context.Context, rawURL string) (result, error)

func newShortenLink(links link.Dal, newCode lib.NewCode, cfg infra.Config) shortenLink {
	return func(ctx context.Context, rawURL string) (result, error) {
		u, err := url.Parse(rawURL)
		if err != nil || (u.Scheme != "http" && u.Scheme != "https") || u.Host == "" {
			return result{}, lib.InvalidInputError{Message: "Only http and https links can be shortened"}
		}
		l, err := links.Create(ctx, newCode(), rawURL)
		if err != nil {
			return result{}, err
		}
		return result{Code: l.Code, ShortURL: cfg.BaseURL + "/" + l.Code}, nil
	}
}
