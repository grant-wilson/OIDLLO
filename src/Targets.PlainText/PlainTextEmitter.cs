using System.Text;
using OIDLLO.Core.Models;

namespace OIDLLO.Targets.PlainText;

/// <summary>
/// Renders an <see cref="OmnisLibrary"/> as a human-readable plain text manual.
/// Output is designed for readability and copy-paste: procedure bodies are written
/// as raw multi-line text rather than JSON arrays.
/// </summary>
public static class PlainTextEmitter
{
    /// <summary>
    /// Renders <paramref name="library"/> as a plain text manual string.
    /// </summary>
    public static string Render(OmnisLibrary library)
    {
        var sb = new StringBuilder();

        Header(sb, library);
        LibraryVariables(sb, library.LibraryVariables);
        foreach (var ff in library.FileFormats)   FileFormat(sb, ff);
        foreach (var sf in library.SearchFormats) SearchFormat(sb, sf);
        foreach (var rpt in library.Reports)      ReportFormat(sb, rpt);
        foreach (var menu in library.Menus)       MenuFormat(sb, menu);
        foreach (var win in library.Windows)      WindowFormat(sb, win);

        sb.AppendLine();
        sb.AppendLine(new string('=', 80));
        sb.AppendLine($"End of manual: {library.Name}");

        return sb.ToString();
    }

    // ── Top-level sections ─────────────────────────────────────────────────

    private static void Header(StringBuilder sb, OmnisLibrary lib)
    {
        sb.AppendLine("OIDLLO Plain Text Manual");
        sb.AppendLine($"Library: {lib.Name}");
        sb.AppendLine($"Schema:  {lib.Version ?? "1.0"}");
        sb.AppendLine($"Date:    {DateTime.Today:yyyy-MM-dd}");
        sb.AppendLine();
        sb.AppendLine(new string('=', 80));
    }

    private static void LibraryVariables(StringBuilder sb, IReadOnlyList<OmnisVariable> vars)
    {
        if (vars.Count == 0) return;
        sb.AppendLine();
        sb.AppendLine("LIBRARY VARIABLES");
        sb.AppendLine(new string('─', 17));
        foreach (var v in vars)
            sb.AppendLine($"  {Col(v.Name, 26)}{v.OmnisType}");
    }

    private static void FileFormat(StringBuilder sb, OmnisFileFormat ff)
    {
        sb.AppendLine();
        var tag = ff.IsMemoryOnly          ? "memory-only"
                : ff.SqlTableName is { } t ? $"table: {t}"
                : "file";
        var heading = $"FILE FORMAT: {ff.Name}  [{tag}]";
        sb.AppendLine(heading);
        sb.AppendLine(new string('─', Math.Max(40, heading.Length)));
        foreach (var f in ff.Fields)
            sb.AppendLine($"  {Col(f.Name, 26)}{f.OmnisType}");
    }

    private static void SearchFormat(StringBuilder sb, OmnisSearchFormat sf)
    {
        sb.AppendLine();
        var heading = $"SEARCH FORMAT: {sf.Name}";
        sb.AppendLine(heading);
        sb.AppendLine(new string('─', Math.Max(20, heading.Length)));
        foreach (var r in sf.Rows)
            sb.AppendLine($"  {Col(r.Field ?? "", 22)}{Col(r.Mode, 14)}{r.Value ?? ""}");
    }

    private static void ReportFormat(StringBuilder sb, OmnisReport rpt)
    {
        sb.AppendLine();
        var heading = $"REPORT FORMAT: {rpt.Name}  [stub — not translated]";
        sb.AppendLine(heading);
        sb.AppendLine(new string('─', Math.Max(20, heading.Length)));
        WriteProcedures(sb, rpt.Procedures);
    }

    private static void MenuFormat(StringBuilder sb, OmnisMenu menu)
    {
        sb.AppendLine();
        var heading = $"MENU: {menu.Name}";
        sb.AppendLine(heading);
        sb.AppendLine(new string('─', Math.Max(10, heading.Length)));

        if (menu.FormatVariables.Count > 0)
        {
            sb.AppendLine("  Format variables:");
            foreach (var v in menu.FormatVariables)
                sb.AppendLine($"    {Col(v.Name, 24)}{v.OmnisType}");
            sb.AppendLine();
        }

        WriteProcedures(sb, menu.Procedures, isMenuFormat: true);
    }

    private static void WindowFormat(StringBuilder sb, OmnisWindow win)
    {
        sb.AppendLine();
        var heading = $"WINDOW: {win.Name}";
        sb.AppendLine(heading);
        sb.AppendLine(new string('─', Math.Max(10, heading.Length)));

        if (win.Title is not null)          sb.AppendLine($"  Title:    {win.Title}");
        if (win.Bounds is { } b)
        {
            sb.AppendLine($"  Position: x={b.X}, y={b.Y}");
            sb.AppendLine($"  Size:     {b.Width} \u00d7 {b.Height}");
        }
        sb.AppendLine($"  Modal:    {(win.IsModal ? "Yes" : "No")}");

        if (win.BackgroundObjects.Count > 0)
        {
            sb.AppendLine();
            sb.AppendLine("  Background objects:");
            foreach (var bg in win.BackgroundObjects)
            {
                var t = bg.Type == BackgroundObjectType.Text ? $"\"{bg.Text}\"" : BgTypeName(bg.Type);
                var bstr = bg.Bounds is { } bb ? $"  x={bb.X,3}  y={bb.Y,3}  w={bb.Width,3}  h={bb.Height}" : "";
                sb.AppendLine($"    {Col(BgTypeName(bg.Type), 16)}{Col(t, 32)}{bstr}");
            }
        }

        if (win.FormatVariables.Count > 0)
        {
            sb.AppendLine();
            sb.AppendLine("  Format variables:");
            foreach (var v in win.FormatVariables)
                sb.AppendLine($"    {Col(v.Name, 24)}{v.OmnisType}");
        }

        if (win.Fields.Count > 0)
        {
            sb.AppendLine();
            sb.AppendLine("  Fields:");
            foreach (var f in win.Fields)
            {
                var numStr = $"#{f.Number,3}";
                var nameStr = Col(f.Name ?? "", 22);
                var typeStr = Col(FieldTypeName(f.FieldType), 14);
                var bstr = f.Bounds is { } fb ? $"  x={fb.X,3}  y={fb.Y,3}  w={fb.Width,3}  h={fb.Height}" : "";
                sb.AppendLine($"    {numStr}  {nameStr}{typeStr}{bstr}");
            }
        }

        if (win.Procedures.Count > 0)
        {
            sb.AppendLine();
            WriteProcedures(sb, win.Procedures);
        }
    }

    // ── Procedure rendering ────────────────────────────────────────────────

    private static void WriteProcedures(
        StringBuilder sb,
        IReadOnlyList<OmnisProcedure> procs,
        bool isMenuFormat = false)
    {
        foreach (var p in procs)
        {
            var labelPart = isMenuFormat && string.IsNullOrEmpty(p.Label) ? "(divider)"
                          : string.IsNullOrEmpty(p.Label)                 ? "(unlabelled)"
                          : p.Label;
            var suffix = isMenuFormat && p.Number == 0 ? "  (title/init)" : "";
            sb.AppendLine($"  Procedure {p.Number}  \u2500\u2500  {labelPart}{suffix}");

            if (p.SourceLines.Count == 0)
            {
                sb.AppendLine("  (empty)");
            }
            else
            {
                sb.AppendLine("  " + new string('\u2500', 76));
                foreach (var line in p.SourceLines)
                    sb.AppendLine("  " + line);
            }
            sb.AppendLine();
        }
    }

    // ── Helpers ────────────────────────────────────────────────────────────

    /// <summary>Left-pad <paramref name="s"/> to <paramref name="w"/> columns.</summary>
    private static string Col(string s, int w) =>
        s.Length >= w ? s + "  " : s + new string(' ', w - s.Length);

    private static string FieldTypeName(OmnisFieldType t) => t switch
    {
        OmnisFieldType.CheckBox      => "Check box",
        OmnisFieldType.RadioButton   => "Radio button",
        OmnisFieldType.ButtonArea    => "Button area",
        OmnisFieldType.PopupMenu     => "Popup menu",
        OmnisFieldType.DropdownList  => "Dropdown list",
        OmnisFieldType.PopupList     => "Popup list",
        OmnisFieldType.ComboBox      => "Combo Box",
        OmnisFieldType.ExternalArea  => "External area",
        _                            => t.ToString()
    };

    private static string BgTypeName(BackgroundObjectType t) => t switch
    {
        BackgroundObjectType.RoundedRectangle => "Rounded rect",
        _                                     => t.ToString()
    };
}
