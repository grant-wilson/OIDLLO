using OIDLLO.Core.Models;

namespace OIDLLO.Core.CodeGen;

/// <summary>
/// Platform-neutral interface for emitting translated output from an Omnis 7 library.
/// Implementations are responsible for producing all target-platform artefacts.
/// </summary>
public interface ITargetEmitter
{
    void EmitLibraryStart(OmnisLibrary library);
    void EmitLibraryEnd();
    void EmitLibraryVariable(OmnisVariable variable);
    void EmitMenu(OmnisMenu menu);
    void EmitWindow(OmnisWindow window);
    void EmitField(OmnisField field);
    void EmitProcedure(OmnisProcedure procedure, string ownerName);
    void EmitFileFormat(OmnisFileFormat fileFormat);
    void EmitSearchFormat(OmnisSearchFormat searchFormat);
    void EmitReport(OmnisReport report);
    void EmitUnknownConstruct(UnknownConstruct construct);
    void FinalizeOutput(string outputDirectory);
}
