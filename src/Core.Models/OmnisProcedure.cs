namespace OIDLLO.Core.Models;

/// <summary>
/// A numbered procedure within an Omnis 7 window, menu, report, or file format.
/// The number (0–500) is the canonical identifier within its parent format object.
/// SourceLines preserves the original Omnis 7 source lines verbatim, including
/// Parameter / Local variable / Format variable declaration commands.
/// </summary>
public sealed record OmnisProcedure(
    int Number,
    string Label,
    IReadOnlyList<string> SourceLines,
    IReadOnlyList<ParseError> ParseErrors,
    object? ParseTree = null);
