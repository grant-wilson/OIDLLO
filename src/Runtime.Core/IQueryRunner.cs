namespace OIDLLO.Runtime.Core;

/// <summary>
/// Abstraction over a SQL connection for executing queries in generated Omnis applications.
/// </summary>
public interface IQueryRunner
{
    /// <summary>Execute a SELECT and return the full result as a <see cref="RowList"/>.</summary>
    RowList ExecuteReader(string sql, IDictionary<string, object?> parameters);

    /// <summary>Execute an INSERT/UPDATE/DELETE and return the number of rows affected.</summary>
    int ExecuteNonQuery(string sql, IDictionary<string, object?> parameters);

    /// <summary>Execute a scalar query and return the single result value.</summary>
    T? ExecuteScalar<T>(string sql, IDictionary<string, object?> parameters);
}
