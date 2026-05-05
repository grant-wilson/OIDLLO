namespace OIDLLO.Runtime.Core;

/// <summary>
/// Singleton store for Omnis 7 library variables.
/// Thread-safe; backed by a lock-protected dictionary.
/// Corresponds to the Omnis #LIBVARS scope.
/// </summary>
public sealed class LibraryVariableStore
{
    private static readonly LibraryVariableStore _instance = new();
    private readonly Dictionary<string, object?> _store = new(StringComparer.OrdinalIgnoreCase);
    private readonly object _lock = new();

    private LibraryVariableStore() { }

    public static LibraryVariableStore Instance => _instance;

    public void Set(string name, object? value)
    {
        lock (_lock) _store[name] = value;
    }

    public T? Get<T>(string name)
    {
        lock (_lock)
        {
            if (_store.TryGetValue(name, out var val) && val is T typed)
                return typed;
            return default;
        }
    }

    public bool TryGet<T>(string name, out T? value)
    {
        lock (_lock)
        {
            if (_store.TryGetValue(name, out var val) && val is T typed)
            {
                value = typed;
                return true;
            }
            value = default;
            return false;
        }
    }

    /// <summary>Clears all values. Intended for use in tests only.</summary>
    public void Reset()
    {
        lock (_lock) _store.Clear();
    }
}
