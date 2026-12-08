package toplinks

import (
	"faa-example/links/internal/features/toplinks/internal/db"

	"go.uber.org/fx"
)

// Module shows the app only the handler: the action and the query stay private to the feature.
var Module = fx.Module("top-links",
	fx.Provide(fx.Private, db.NewTopLinksQuery, newTopLinks),
	fx.Provide(newHandler),
)
