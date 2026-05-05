namespace OIDLLO.Core.Models;

/// <summary>A single typed field within an Omnis 7 file format (data dictionary entry).</summary>
public sealed record OmnisFileFormatField(
    string Name,
    string OmnisType,
    string? SqlColumnName = null);
