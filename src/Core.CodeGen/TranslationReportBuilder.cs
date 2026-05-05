using OIDLLO.Core.Models;

namespace OIDLLO.Core.CodeGen;

/// <summary>
/// Mutable builder that accumulates <see cref="TranslationWarning"/> entries
/// during a traversal pass, then produces an immutable <see cref="TranslationReport"/>.
/// </summary>
public sealed class TranslationReportBuilder
{
    private readonly List<TranslationWarning> _warnings = [];
    private int _totalConstructs;
    private int _untranslatableCount;

    public void AddWarning(TranslationWarning warning) => _warnings.Add(warning);

    public void AddWarning(
        WarningSeverity severity,
        string sourcePath,
        string omnisConstruct,
        string message) =>
        _warnings.Add(new TranslationWarning(severity, sourcePath, omnisConstruct, message));

    public void IncrementTotal() => _totalConstructs++;
    public void IncrementUntranslatable() => _untranslatableCount++;

    public TranslationReport Build() =>
        new([.. _warnings], _totalConstructs, _untranslatableCount);
}
