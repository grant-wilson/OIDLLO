namespace OIDLLO.Core.Models;

/// <summary>
/// The root IR node — a fully-loaded Omnis 7 library including all its format objects,
/// library variables, and (after parsing) method parse trees.
/// </summary>
public sealed record OmnisLibrary(
    string Name,
    string? Version,
    IReadOnlyList<OmnisWindow> Windows,
    IReadOnlyList<OmnisMenu> Menus,
    IReadOnlyList<OmnisFileFormat> FileFormats,
    IReadOnlyList<OmnisReport> Reports,
    IReadOnlyList<OmnisSearchFormat> SearchFormats,
    IReadOnlyList<OmnisVariable> LibraryVariables);
