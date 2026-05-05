using System.Text.Json;
using System.Text.Json.Serialization;
using OIDLLO.Core.Models;

namespace OIDLLO.Core.Parser;

/// <summary>
/// Deserializes a .omnisproj JSON file into a fully-populated <see cref="OmnisLibrary"/> IR tree.
/// </summary>
public static class OmnisProjReader
{
    private static readonly JsonSerializerOptions Options = new()
    {
        PropertyNameCaseInsensitive = true,
        PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
    };

    /// <summary>Reads and deserializes the .omnisproj file at <paramref name="jsonPath"/>.</summary>
    public static OmnisLibrary Read(string jsonPath)
    {
        var text = File.ReadAllText(jsonPath);
        return ReadFromText(text);
    }

    /// <summary>Deserializes an in-memory JSON string.</summary>
    public static OmnisLibrary ReadFromText(string json)
    {
        var dto = JsonSerializer.Deserialize<LibraryDto>(json, Options)
            ?? throw new InvalidOperationException("Failed to deserialize .omnisproj: null root.");
        return MapLibrary(dto);
    }

    // ── Mapping ────────────────────────────────────────────────────────────

    private static OmnisLibrary MapLibrary(LibraryDto d) => new(
        Name: d.Name,
        Version: d.Version,
        Windows: Map(d.WindowFormats, MapWindow),
        Menus: Map(d.MenuFormats, MapMenu),
        FileFormats: Map(d.FileFormats, MapFileFormat),
        Reports: Map(d.ReportFormats, MapReport),
        SearchFormats: Map(d.SearchFormats, MapSearchFormat),
        LibraryVariables: Map(d.LibraryVariables, v => MapVariable(v, VariableScope.Library)));

    private static OmnisWindow MapWindow(WindowFormatDto d) => new(
        Name: d.Name,
        Title: d.Title,
        Bounds: Bounds(d.X, d.Y, d.Width, d.Height),
        IsModal: d.Modal,
        IsPalette: d.Palette,
        FormatVariables: Map(d.FormatVariables, v => MapVariable(v, VariableScope.Format)),
        Fields: Map(d.Fields, MapField),
        BackgroundObjects: Map(d.BackgroundObjects, MapBgObject),
        Procedures: Map(d.Procedures, MapProcedure));

    private static OmnisMenu MapMenu(MenuFormatDto d)
    {
        var procs = Map(d.Procedures, MapProcedure);
        var items = procs
            .Where(p => p.Number is >= 1 and <= 20)
            .Select(p => new OmnisMenuItem(p.Number, p.Label, string.IsNullOrEmpty(p.Label), p))
            .ToList();
        return new OmnisMenu(
            Name: d.Name,
            IsStartup: string.Equals(d.Name, "STARTUP", StringComparison.OrdinalIgnoreCase),
            FormatVariables: Map(d.FormatVariables, v => MapVariable(v, VariableScope.Format)),
            Procedures: procs,
            MenuItems: items);
    }

    private static OmnisFileFormat MapFileFormat(FileFormatDto d) => new(
        Name: d.Name,
        Fields: Map(d.Fields, MapFileFormatField),
        SqlTableName: d.SqlTableName,
        IsMemoryOnly: d.MemoryOnly);

    private static OmnisFileFormatField MapFileFormatField(FileFormatFieldDto d) => new(
        Name: d.Name,
        OmnisType: d.OmnisType,
        SqlColumnName: d.SqlColumnName);

    private static OmnisReport MapReport(ReportFormatDto d) => new(
        Name: d.Name,
        Procedures: Map(d.Procedures, MapProcedure));

    private static OmnisSearchFormat MapSearchFormat(SearchFormatDto d) => new(
        Name: d.Name,
        Rows: Map(d.Rows, r => new OmnisSearchRow(r.Field, r.Mode, r.Value)));

    private static OmnisVariable MapVariable(VariableDeclDto d, VariableScope scope) => new(
        Name: d.Name,
        OmnisType: d.OmnisType,
        Scope: scope,
        DefaultValue: d.InitialValue);

    private static OmnisProcedure MapProcedure(ProcedureDto d) => new(
        Number: d.Number,
        Label: d.Label,
        SourceLines: d.Body ?? [],
        ParseErrors: []);

    private static OmnisField MapField(FieldDto d) => new(
        Number: d.Number,
        FieldType: MapFieldType(d.Type),
        Name: d.Name,
        RawType: d.RawType,
        Bounds: Bounds(d.X, d.Y, d.Width, d.Height),
        Label: d.Label,
        MenuName: d.MenuName);

    private static OmnisBackgroundObject MapBgObject(BackgroundObjectDto d) => new(
        Type: MapBgType(d.Type),
        Text: d.Text,
        Bounds: Bounds(d.X, d.Y, d.Width, d.Height),
        RawType: d.RawType);

    private static OmnisFieldType MapFieldType(string? type) => type switch
    {
        "Entry"           => OmnisFieldType.Entry,
        "Display"         => OmnisFieldType.Display,
        "Check box"       => OmnisFieldType.CheckBox,
        "Radio button"    => OmnisFieldType.RadioButton,
        "Pushbutton"      => OmnisFieldType.Pushbutton,
        "Button area"     => OmnisFieldType.ButtonArea,
        "List"            => OmnisFieldType.List,
        "Picture"         => OmnisFieldType.Picture,
        "Popup menu"      => OmnisFieldType.PopupMenu,
        "Dropdown list"   => OmnisFieldType.DropdownList,
        "Popup list"      => OmnisFieldType.PopupList,
        "Combo Box"       => OmnisFieldType.ComboBox,
        "Table"           => OmnisFieldType.Table,
        "External area"   => OmnisFieldType.ExternalArea,
        _                 => OmnisFieldType.Unknown
    };

    private static BackgroundObjectType MapBgType(string? type) => type switch
    {
        "Text"              => BackgroundObjectType.Text,
        "Rectangle"         => BackgroundObjectType.Rectangle,
        "Rounded rectangle" => BackgroundObjectType.RoundedRectangle,
        "Circle"            => BackgroundObjectType.Circle,
        "Line"              => BackgroundObjectType.Line,
        _                   => BackgroundObjectType.Unknown
    };

    private static OmnisBounds? Bounds(int? x, int? y, int? w, int? h) =>
        x is not null || y is not null || w is not null || h is not null
            ? new OmnisBounds(x ?? 0, y ?? 0, w ?? 0, h ?? 0)
            : null;

    private static IReadOnlyList<TOut> Map<TIn, TOut>(
        List<TIn>? source, Func<TIn, TOut> map)
        => source is null ? [] : source.Select(map).ToList();

    // ── DTOs ───────────────────────────────────────────────────────────────

    private sealed class LibraryDto
    {
        [JsonPropertyName("$schema")]
        public string? Schema { get; set; }
        public string Version { get; set; } = "1.0";
        public string Name { get; set; } = "";
        public List<VariableDeclDto>? LibraryVariables { get; set; }
        public List<WindowFormatDto>? WindowFormats { get; set; }
        public List<MenuFormatDto>? MenuFormats { get; set; }
        public List<FileFormatDto>? FileFormats { get; set; }
        public List<ReportFormatDto>? ReportFormats { get; set; }
        public List<SearchFormatDto>? SearchFormats { get; set; }
    }

    private sealed class VariableDeclDto
    {
        public string Name { get; set; } = "";
        public string OmnisType { get; set; } = "";
        public string? InitialValue { get; set; }
    }

    private sealed class ProcedureDto
    {
        public int Number { get; set; }
        public string Label { get; set; } = "";
        public List<string>? Body { get; set; }
    }

    private sealed class FieldDto
    {
        public int Number { get; set; }
        public string Type { get; set; } = "";
        public string? RawType { get; set; }
        public string? Name { get; set; }
        public int? X { get; set; }
        public int? Y { get; set; }
        public int? Width { get; set; }
        public int? Height { get; set; }
        public string? Label { get; set; }
        public string? MenuName { get; set; }
    }

    private sealed class BackgroundObjectDto
    {
        public string Type { get; set; } = "";
        public string? RawType { get; set; }
        public string? Text { get; set; }
        public int? X { get; set; }
        public int? Y { get; set; }
        public int? Width { get; set; }
        public int? Height { get; set; }
    }

    private sealed class WindowFormatDto
    {
        public string Name { get; set; } = "";
        public string? Title { get; set; }
        public string? Description { get; set; }
        public int? X { get; set; }
        public int? Y { get; set; }
        public int? Width { get; set; }
        public int? Height { get; set; }
        public bool Modal { get; set; }
        public bool Palette { get; set; }
        public List<VariableDeclDto>? FormatVariables { get; set; }
        public List<FieldDto>? Fields { get; set; }
        public List<BackgroundObjectDto>? BackgroundObjects { get; set; }
        public List<ProcedureDto>? Procedures { get; set; }
    }

    private sealed class MenuFormatDto
    {
        public string Name { get; set; } = "";
        public string? Description { get; set; }
        public List<VariableDeclDto>? FormatVariables { get; set; }
        public List<ProcedureDto>? Procedures { get; set; }
    }

    private sealed class FileFormatFieldDto
    {
        public string Name { get; set; } = "";
        public string OmnisType { get; set; } = "";
        public string? Description { get; set; }
        public string? SqlColumnName { get; set; }
    }

    private sealed class FileFormatDto
    {
        public string Name { get; set; } = "";
        public string? Description { get; set; }
        public string? SqlTableName { get; set; }
        public bool MemoryOnly { get; set; }
        public List<FileFormatFieldDto>? Fields { get; set; }
    }

    private sealed class SearchRowDto
    {
        public string? Field { get; set; }
        public string Mode { get; set; } = "";
        public string? Value { get; set; }
    }

    private sealed class SearchFormatDto
    {
        public string Name { get; set; } = "";
        public List<SearchRowDto>? Rows { get; set; }
    }

    private sealed class ReportFormatDto
    {
        public string Name { get; set; } = "";
        public string? Description { get; set; }
        public List<ProcedureDto>? Procedures { get; set; }
    }
}
