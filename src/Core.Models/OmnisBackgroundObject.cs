namespace OIDLLO.Core.Models;

/// <summary>Type of a non-interactive background object on an Omnis 7 window.</summary>
public enum BackgroundObjectType
{
    Text,
    Rectangle,
    RoundedRectangle,
    Circle,
    Line,
    Unknown
}

/// <summary>A non-interactive background object on a window (text, shape, line).</summary>
public sealed record OmnisBackgroundObject(
    BackgroundObjectType Type,
    string? Text = null,
    OmnisBounds? Bounds = null,
    string? RawType = null);
