namespace OIDLLO.Core.Models;

/// <summary>A parse error captured from the ANTLR4 error listener (1-based line and column).</summary>
public sealed record ParseError(int Line, int Column, string Message);
