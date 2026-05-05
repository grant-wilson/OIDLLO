namespace OIDLLO.Core.Models;

/// <summary>
/// An Omnis 7 report format object.
/// Captured as a stub for round-trip fidelity; marked untranslatable in code generation.
/// </summary>
public sealed record OmnisReport(
    string Name,
    IReadOnlyList<OmnisProcedure> Procedures);
