using System.ComponentModel;
using OIDLLO.Core.Models;
using OIDLLO.Core.Parser;
using OIDLLO.Targets.PlainText;
using Spectre.Console;
using Spectre.Console.Cli;

namespace OIDLLO.CLI.Commands;

/// <summary>
/// <c>oidllo convert --input &lt;file.omnisproj&gt; [--output &lt;dir&gt;]</c>
/// Converts a .omnisproj file to a plain-text manual (.omnisman.txt).
/// </summary>
public sealed class ConvertCommand : Command<ConvertCommand.Settings>
{
    public sealed class Settings : CommandSettings
    {
        [CommandOption("-i|--input")]
        [Description("Path to the .omnisproj file to convert.")]
        public required string Input { get; init; }

        [CommandOption("-o|--output")]
        [Description("Output directory. Defaults to the directory containing the input file.")]
        public string? Output { get; init; }
    }

    public override int Execute(CommandContext context, Settings settings, CancellationToken cancellationToken)
    {
        var inputPath = Path.GetFullPath(settings.Input);

        if (!File.Exists(inputPath))
        {
            AnsiConsole.MarkupLine($"[red]Error:[/] File not found: {inputPath}");
            return 1;
        }

        // Validate first
        var validation = OmnisProjValidator.Validate(inputPath);
        if (!validation.IsValid)
        {
            AnsiConsole.MarkupLine("[red]Error:[/] Input file fails schema validation:");
            foreach (var err in validation.Errors)
                AnsiConsole.MarkupLine($"  [red]✗[/] {Markup.Escape(err)}");
            return 1;
        }

        // Read into IR
        OmnisLibrary library;
        try
        {
            library = OmnisProjReader.Read(inputPath);
        }
        catch (Exception ex)
        {
            AnsiConsole.MarkupLine($"[red]Error reading .omnisproj:[/] {Markup.Escape(ex.Message)}");
            return 1;
        }

        // Render
        var text = PlainTextEmitter.Render(library);

        // Write output
        var outDir = settings.Output is { } o
            ? Path.GetFullPath(o)
            : Path.GetDirectoryName(inputPath) ?? Directory.GetCurrentDirectory();

        Directory.CreateDirectory(outDir);
        var outFile = Path.Combine(outDir, $"{library.Name}.omnisman.txt");
        File.WriteAllText(outFile, text, new System.Text.UTF8Encoding(encoderShouldEmitUTF8Identifier: false));

        AnsiConsole.MarkupLine($"[green]✓[/] Converted [bold]{library.Name}[/] → {Markup.Escape(outFile)}");
        return 0;
    }
}
