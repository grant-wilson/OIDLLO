namespace OIDLLO.Core.Models;

/// <summary>
/// A derived view of a menu procedure as a menu item.
/// Procedures 1–20 in a MenuFormat are menu items; empty Label = dividing line.
/// </summary>
public sealed record OmnisMenuItem(
    int Number,
    string Label,
    bool IsDivider,
    OmnisProcedure Procedure);
