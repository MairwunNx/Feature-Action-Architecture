package openlink

import "go.uber.org/fx"

// Module shows the app only the handler: the action stays private to the feature.
var Module = fx.Module("open-link",
	fx.Provide(fx.Private, newOpenLink),
	fx.Provide(newHandler),
)
