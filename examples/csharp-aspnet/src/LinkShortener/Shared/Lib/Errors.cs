namespace LinkShortener.Shared.Lib;

/// <summary>The input breaks a business rule. The app answers 400.</summary>
internal sealed class InvalidInput(string message) : Exception(message);

/// <summary>The thing the client asked for doesn’t exist. The app answers 404.</summary>
internal sealed class NotFound(string message) : Exception(message);
