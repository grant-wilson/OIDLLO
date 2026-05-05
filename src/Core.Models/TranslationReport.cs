namespace OIDLLO.Core.Models;

/// <summary>Aggregate result of a translation pass over an <see cref="OmnisLibrary"/>.</summary>
public sealed record TranslationReport(
    IReadOnlyList<TranslationWarning> Warnings,
    int TotalConstructs,
    int UntranslatableCount)
{
    public static TranslationReport Empty { get; } =
        new([], 0, 0);
}
