namespace OIDLLO.Core.Models;

/// <summary>
/// An Omnis 7 file format object (data dictionary).
/// Defines typed fields used in SQL operations, window bindings, and searches.
/// Maps to a SQL table or functions as memory-only structured storage.
/// </summary>
public sealed record OmnisFileFormat(
    string Name,
    IReadOnlyList<OmnisFileFormatField> Fields,
    string? SqlTableName = null,
    bool IsMemoryOnly = false);
