package shortenlink

import "go.uber.org/fx"

// Module shows the app only the handler: the action stays private to the feature.
var Module = fx.Module("shorten-link",
	fx.Provide(fx.Private, newShortenLink),
	fx.Provide(newHandler),
)
