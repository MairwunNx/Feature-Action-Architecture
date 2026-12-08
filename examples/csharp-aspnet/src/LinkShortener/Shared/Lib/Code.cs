using System.Security.Cryptography;

namespace LinkShortener.Shared.Lib;

internal delegate string NewCode();

internal static class Code
{
    /// <summary>A random short code, such as “k3x9q2”.</summary>
    public static string New() => RandomNumberGenerator.GetString("abcdefghijkmnpqrstuvwxyz23456789", 6);
}
