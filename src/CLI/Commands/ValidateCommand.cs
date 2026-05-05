using OIDLLO.Core.Parser;
using Spectre.Console;
using Spectre.Console.Cli;
using System.ComponentModel;

namespace OIDLLO.CLI.Commands;

[Description("Validate a .omnisproj file against the omnisproj JSON schema.")]
public sealed class ValidateCommand : Command<ValidateCommand.Settings>
{
    public sealed class Settings : CommandSettings
    {
        [CommandArgument(0, "<path>")]
        [Description("Path to the .omnisproj file to validate.")]
        public string Path { get; init; } = string.Empty;
    }

    public override int Execute(CommandContext context, Settings settings, CancellationToken cancellationToken)
    {
        AnsiConsole.MarkupLine($"Validating [cyan]{settings.Path}[/]...");

        var result = OmnisProjValidator.Validate(settings.Path);

        if (result.IsValid)
        {
            AnsiConsole.MarkupLine("[green]✓ Valid[/] — file conforms to omnisproj schema v1.0.");
            return 0;
        }

        AnsiConsole.MarkupLine($"[red]✗ Invalid[/] — {result.Errors.Count} error(s):");
        foreach (var error in result.Errors)
            AnsiConsole.MarkupLine($"  [red]•[/] {Markup.Escape(error)}");

        return 1;
    }
}
