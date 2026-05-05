using OIDLLO.Core.Models;

namespace OIDLLO.Core.CodeGen;

/// <summary>
/// Deterministic traversal engine that walks an <see cref="OmnisLibrary"/> in a defined order
/// and dispatches each construct to a registered <see cref="ITargetEmitter"/>.
/// <para>
/// Traversal order:
/// libraryVariables → menus[menuProcedures] → windows[fields → backgroundObjects → procedures]
/// → fileFormats → searchFormats → reports
/// </para>
/// Unknown constructs are dispatched via <see cref="ITargetEmitter.EmitUnknownConstruct"/>
/// and generate a <see cref="TranslationWarning"/>; traversal never aborts on unknown constructs.
/// </summary>
public sealed class OmnisLibraryTraversal
{
    private readonly ITargetEmitter _emitter;
    private readonly TranslationReportBuilder _reportBuilder;

    public OmnisLibraryTraversal(ITargetEmitter emitter, TranslationReportBuilder reportBuilder)
    {
        _emitter = emitter;
        _reportBuilder = reportBuilder;
    }

    /// <summary>Walk the library and dispatch all constructs to the registered emitter.</summary>
    public TranslationReport Traverse(OmnisLibrary library)
    {
        _emitter.EmitLibraryStart(library);

        // 1. Library variables
        foreach (var variable in library.LibraryVariables)
        {
            _reportBuilder.IncrementTotal();
            _emitter.EmitLibraryVariable(variable);
        }

        // 2. Menus (including all menu procedures)
        foreach (var menu in library.Menus)
        {
            _reportBuilder.IncrementTotal();
            _emitter.EmitMenu(menu);
            foreach (var proc in menu.Procedures)
            {
                _reportBuilder.IncrementTotal();
                _emitter.EmitProcedure(proc, menu.Name);
            }
        }

        // 3. Windows: fields → backgroundObjects → procedures
        foreach (var window in library.Windows)
        {
            _reportBuilder.IncrementTotal();
            _emitter.EmitWindow(window);

            foreach (var field in window.Fields)
            {
                _reportBuilder.IncrementTotal();
                if (field.FieldType == OmnisFieldType.Unknown)
                {
                    var construct = new UnknownConstruct(
                        $"{library.Name}/{window.Name}/field[{field.Number}]",
                        field.RawType ?? "Unknown");
                    _emitter.EmitUnknownConstruct(construct);
                    _reportBuilder.AddWarning(
                        WarningSeverity.Warning,
                        construct.SourcePath,
                        construct.OmnisConstruct,
                        $"Field {field.Number} has unknown type '{field.RawType}'; emitting stub.");
                    _reportBuilder.IncrementUntranslatable();
                }
                else
                {
                    _emitter.EmitField(field);
                }
            }

            foreach (var proc in window.Procedures)
            {
                _reportBuilder.IncrementTotal();
                _emitter.EmitProcedure(proc, window.Name);
            }
        }

        // 4. File formats
        foreach (var ff in library.FileFormats)
        {
            _reportBuilder.IncrementTotal();
            _emitter.EmitFileFormat(ff);
        }

        // 5. Search formats
        foreach (var sf in library.SearchFormats)
        {
            _reportBuilder.IncrementTotal();
            _emitter.EmitSearchFormat(sf);
        }

        // 6. Reports (untranslatable stubs)
        foreach (var report in library.Reports)
        {
            _reportBuilder.IncrementTotal();
            var construct = new UnknownConstruct(
                $"{library.Name}/{report.Name}",
                "ReportFormat");
            _emitter.EmitReport(report);
            _emitter.EmitUnknownConstruct(construct);
            _reportBuilder.AddWarning(
                WarningSeverity.Warning,
                construct.SourcePath,
                construct.OmnisConstruct,
                $"Report format '{report.Name}' is untranslatable; emitting stub.");
            _reportBuilder.IncrementUntranslatable();
        }

        _emitter.EmitLibraryEnd();

        return _reportBuilder.Build();
    }
}
