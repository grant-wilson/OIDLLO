namespace OIDLLO.Core.Models;

/// <summary>
/// An interactive data-entry or display field placed on a window.
/// Field numbers are 1–500 and determine field/tab order.
/// </summary>
public sealed record OmnisField(
    int Number,
    OmnisFieldType FieldType,
    string? Name = null,
    string? RawType = null,
    OmnisBounds? Bounds = null,
    string? Label = null,
    string? MenuName = null);
