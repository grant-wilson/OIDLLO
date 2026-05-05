using System.Reflection;
using System.Text.Json;
using System.Text.Json.Nodes;
using Json.Schema;

namespace OIDLLO.Core.Parser;

/// <summary>Result of validating a .omnisproj file against the JSON schema.</summary>
public sealed record ValidationResult(bool IsValid, IReadOnlyList<string> Errors)
{
    public static ValidationResult Success { get; } = new(true, []);
}

/// <summary>Validates a .omnisproj JSON file against the embedded omnisproj-schema-v1.0.json schema.</summary>
public static class OmnisProjValidator
{
    private static readonly JsonSchema Schema = LoadSchema();

    private static JsonSchema LoadSchema()
    {
        var assembly = typeof(OmnisProjValidator).Assembly;
        using var stream = assembly.GetManifestResourceStream("omnisproj-schema-v1.0.json")
            ?? throw new InvalidOperationException(
                "Embedded resource 'omnisproj-schema-v1.0.json' not found. Verify EmbeddedResource is wired in Core.Parser.csproj.");
        using var reader = new StreamReader(stream);
        return JsonSchema.FromText(reader.ReadToEnd());
    }

    /// <summary>Validates the JSON file at <paramref name="jsonPath"/> against the omnisproj schema.</summary>
    public static ValidationResult Validate(string jsonPath)
    {
        if (!File.Exists(jsonPath))
            return new ValidationResult(false, [$"File not found: {jsonPath}"]);

        JsonNode? node;
        try
        {
            var text = File.ReadAllText(jsonPath);
            node = JsonNode.Parse(text);
        }
        catch (JsonException ex)
        {
            return new ValidationResult(false, [$"Invalid JSON: {ex.Message}"]);
        }

        if (node is null)
            return new ValidationResult(false, ["File parsed as null JSON."]);

        var options = new EvaluationOptions { OutputFormat = OutputFormat.List };
        var results = Schema.Evaluate(node, options);

        if (results.IsValid)
            return ValidationResult.Success;

        var errors = results.Details
            .Where(d => !d.IsValid && d.Errors is { Count: > 0 })
            .SelectMany(d => d.Errors!.Select(e => $"{d.InstanceLocation}: {e.Value}"))
            .ToList();

        if (errors.Count == 0)
            errors.Add("Schema validation failed (no detailed errors available).");

        return new ValidationResult(false, errors);
    }
}
