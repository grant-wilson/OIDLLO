namespace OIDLLO.Core.Models;

/// <summary>
/// An Omnis 7 menu format object.
/// Procedure 0 is the init/title procedure; procedures 1–20 are menu items;
/// procedures 21+ are general subprocedures.
/// A menu named "STARTUP" is auto-installed when the library opens.
/// </summary>
public sealed record OmnisMenu(
    string Name,
    bool IsStartup,
    IReadOnlyList<OmnisVariable> FormatVariables,
    IReadOnlyList<OmnisProcedure> Procedures,
    IReadOnlyList<OmnisMenuItem> MenuItems);
