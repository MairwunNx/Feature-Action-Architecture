using LinkShortener.App;
using LinkShortener.Entities.Links;
using LinkShortener.Shared.Infra;

var builder = WebApplication.CreateBuilder(args);
var config = Config.Load(builder.Configuration);
builder.WebHost.UseUrls($"http://localhost:{config.Port}");
builder.Services.AddLinkShortener(config);

var app = builder.Build();
Link.Migrate(app.Services.GetRequiredService<Db>());
app.MapLinkShortener();
app.Run();
