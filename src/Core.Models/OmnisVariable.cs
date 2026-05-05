namespace OIDLLO.Core.Models;

/// <summary>Variable scope within an Omnis 7 library.</summary>
public enum VariableScope
{
    /// <summary>Declared with 'Library variable'; visible to all procedures in the library.</summary>
    Library,
    /// <summary>Declared with 'Format variable'; scoped to one window or menu.</summary>
    Format,
    /// <summary>Declared with 'Local variable'; scoped to one procedure.</summary>
    Local,
    /// <summary>Declared with 'Parameter'; passed into a procedure by the caller.</summary>
    Parameter
}

/// <summary>A named variable with an Omnis 7 data type, optional default value, and scope.</summary>
public sealed record OmnisVariable(
    string Name,
    string OmnisType,
    VariableScope Scope,
    string? DefaultValue = null);
