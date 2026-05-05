namespace OIDLLO.Core.Models;

/// <summary>A translation warning raised during code generation for a specific Omnis construct.</summary>
public sealed record TranslationWarning(
    WarningSeverity Severity,
    string SourcePath,
    string OmnisConstruct,
    string Message);
