namespace OIDLLO.Core.Models;

/// <summary>
/// A single row in an Omnis 7 search format.
/// field is the file format field being compared (null for CAL/AND/OR rows).
/// mode is the comparison operator or row type (e.g. "=", "<>", "Begins", "CAL", "AND", "OR").
/// value is the comparison value or calculation expression (null for AND/OR connector rows).
/// </summary>
public sealed record OmnisSearchRow(
    string? Field,
    string Mode,
    string? Value = null);

/// <summary>
/// A named Omnis 7 search format — an ordered list of comparison/calculation/logic rows
/// that together define a record selection condition.
/// </summary>
public sealed record OmnisSearchFormat(
    string Name,
    IReadOnlyList<OmnisSearchRow> Rows);
