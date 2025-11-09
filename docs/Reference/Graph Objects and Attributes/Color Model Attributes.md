# Color Model Attributes

These attributes define color modeling methods that can be used in most graphs in which each riser series is assigned a specific color. A color wash can be applied to a series of risers by defining the `$acm_washbegin` and `$acm_washend` colors.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$acm_colordivisions` | YES | Selects the number of colors to use when coloring by height |
| `$acm_colormodel` | YES | Selects a color scheme |
| `$acm_series_color` | YES | Selects a color for a specified series of risers |
| `$acm_wash` | YES | Applies a smooth interpolation of color from `$acm_washbegin` to `$acm_washend` |
| `$acm_washbegin` | YES | Selects the starting color of a wash |
| `$acm_washend` | YES | Selects the ending color of a wash |