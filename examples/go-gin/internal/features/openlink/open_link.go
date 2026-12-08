package openlink

import (
	"context"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/shared/lib"
)

// openLink finds where a short code leads and counts the click.
type openLink func(ctx context.Context, code string) (string, error)

func newOpenLink(links link.Dal) openLink {
	return func(ctx context.Context, code string) (string, error) {
		l, err := links.FindByCode(ctx, code)
		if err != nil {
			return "", err
		}
		if l == nil {
			return "", lib.NotFoundError{Message: "No link " + code}
		}
		return l.URL, links.AddClick(ctx, code)
	}
}
