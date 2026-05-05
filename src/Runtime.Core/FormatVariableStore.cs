namespace OIDLLO.Runtime.Core;

/// <summary>
/// Per-window/menu instance store for Omnis 7 format variables.
/// Not a singleton — each <c>OmnisFormBase</c>/<c>OmnisMenuBase</c> owns one instance.
/// Cleared when the owning form/menu closes.
/// Corresponds to the Omnis Format variable scope.
/// </summary>
public sealed class FormatVariableStore
{
    private readonly Dictionary<string, object?> _store = new(StringComparer.OrdinalIgnoreCase);

    public void Set(string name, object? value) => _store[name] = value;

    public T? Get<T>(string name)
    {
        if (_store.TryGetValue(name, out var val) && val is T typed)
            return typed;
        return default;
    }

    public bool TryGet<T>(string name, out T? value)
    {
        if (_store.TryGetValue(name, out var val) && val is T typed)
        {
            value = typed;
            return true;
        }
        value = default;
        return false;
    }

    /// <summary>Clears all format variable values (called on window/menu close).</summary>
    public void Reset() => _store.Clear();
}
