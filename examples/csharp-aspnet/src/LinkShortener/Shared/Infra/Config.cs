namespace LinkShortener.Shared.Infra;

internal sealed record Config(int Port, string BaseUrl, string DbPath)
{
    public static Config Load(IConfiguration configuration) => new(
        configuration.GetValue("PORT", 3000),
        configuration["BASE_URL"] ?? "http://localhost:3000",
        configuration["DB_PATH"] ?? "links.sqlite");
}
