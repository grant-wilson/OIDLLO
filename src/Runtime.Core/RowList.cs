using System.Collections;
using System.Data;

namespace OIDLLO.Runtime.Core;

/// <summary>An immutable snapshot of a SQL result set row.</summary>
public sealed class Row : IReadOnlyDictionary<string, object?>
{
    private readonly Dictionary<string, object?> _data;

    public Row(IReadOnlyDictionary<string, object?> data) =>
        _data = new Dictionary<string, object?>(data, StringComparer.OrdinalIgnoreCase);

    public object? this[string key] => _data[key];
    public IEnumerable<string> Keys => _data.Keys;
    public IEnumerable<object?> Values => _data.Values;
    public int Count => _data.Count;
    public bool ContainsKey(string key) => _data.ContainsKey(key);
    public bool TryGetValue(string key, out object? value) => _data.TryGetValue(key, out value);
    public IEnumerator<KeyValuePair<string, object?>> GetEnumerator() => _data.GetEnumerator();
    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}

/// <summary>
/// Immutable ordered list of rows from a SQL result set.
/// Use <see cref="Empty"/> for zero-row results.
/// </summary>
public sealed class RowList : IReadOnlyList<Row>
{
    private readonly IReadOnlyList<Row> _rows;

    private RowList(IReadOnlyList<Row> rows) => _rows = rows;

    public static RowList Empty { get; } = new([]);

    /// <summary>Materializes all rows from an open <see cref="IDataReader"/> into a <see cref="RowList"/>.</summary>
    public static RowList FromReader(IDataReader reader)
    {
        var rows = new List<Row>();
        while (reader.Read())
        {
            var dict = new Dictionary<string, object?>(reader.FieldCount, StringComparer.OrdinalIgnoreCase);
            for (var i = 0; i < reader.FieldCount; i++)
                dict[reader.GetName(i)] = reader.IsDBNull(i) ? null : reader.GetValue(i);
            rows.Add(new Row(dict));
        }
        return new RowList(rows);
    }

    public Row this[int index] => _rows[index];
    public int Count => _rows.Count;
    public IEnumerator<Row> GetEnumerator() => _rows.GetEnumerator();
    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}
