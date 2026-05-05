namespace OIDLLO.Core.Models;

/// <summary>
/// IR node representing a construct that could not be translated.
/// Used as a marker in the traversal to emit a stub and record a warning.
/// </summary>
public sealed record UnknownConstruct(
    string SourcePath,
    string OmnisConstruct);
