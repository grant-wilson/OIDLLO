namespace OIDLLO.Core.Models;

/// <summary>An Omnis 7 window format object.</summary>
public sealed record OmnisWindow(
    string Name,
    string? Title,
    OmnisBounds? Bounds,
    bool IsModal,
    bool IsPalette,
    IReadOnlyList<OmnisVariable> FormatVariables,
    IReadOnlyList<OmnisField> Fields,
    IReadOnlyList<OmnisBackgroundObject> BackgroundObjects,
    IReadOnlyList<OmnisProcedure> Procedures);
