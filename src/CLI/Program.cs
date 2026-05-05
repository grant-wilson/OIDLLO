using OIDLLO.CLI.Commands;
using Spectre.Console.Cli;

var app = new CommandApp();
app.Configure(config =>
{
    config.SetApplicationName("oidllo");
    config.AddCommand<ValidateCommand>("validate")
          .WithDescription("Validate a .omnisproj file against the omnisproj JSON schema.");
    config.AddCommand<ConvertCommand>("convert")
          .WithDescription("Convert a .omnisproj file to a plain-text manual (.omnisman.txt).");
});
return app.Run(args);
