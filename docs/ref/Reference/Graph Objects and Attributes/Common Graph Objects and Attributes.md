# Common Graph Objects and Attributes

The following objects appear in all graph types. The common graph attributes which begin with `$a_` define the appearance of the common graph objects.

## Common Graph Objects

| Object | Class | Description | Can assign |
|--------|-------|-------------|------------|
| `$background` | area | background of a graph | YES |
| `$frame` | area | graph frame | YES |
| `$footnote` | text | footnote label | YES |
| `$subtitle` | text | subtitle label | YES |
| `$title` | text | title label | YES |
| `$legend` | area | legend area | YES |
| `$legendline` | line | legend line | YES |
| `$legendmarker` | area | legend marker | YES |
| `$legendtext` | text | legend text | YES |

## Common Graph Attributes

### Area Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$a_areacolor_none` | YES | makes an area transparent |
| `$a_areapattern` | YES | applies a pattern to an area, e.g., horizontal, vertical, diagonal, etc. |
| `$a_areasfx_wash` | YES | applies a wash special effect to an area |
| `$a_areasfx_picture` | YES | applies a picture special effect to an area |

### Font and Text Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$a_fontalign` | YES | aligns the text left, right, center, or justified relative to bounding box |
| `$a_fontcolor_none` | YES | makes a text object transparent |
| `$a_fontname` | YES | select a font to use for text objects |
| `$a_fontorient` | YES | sets the font orientation for text objects |
| `$a_fontsize` | YES | font size for text objects |
| `$a_fontstyle` | YES | selects a font style (underline, bold, etc.) for text objects |

### Line Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$a_linecolor_none` | YES | makes a line transparent |
| `$a_linepattern` | YES | set the pattern for a line, e.g., solid, dash, dot, dot and dash |
| `$a_linewidth` | YES | sets the width of a line in virtual coordinates |

### Graph Type Attribute

#### `$a_graph_preset`

**Can assign:** YES

Sets the graph major and minor type.

**Major types:**
- `kGraph3D`
- `kGraphArea`
- `kGraphBars`
- `kGraphLines`
- `kGraphPie`
- `kGraphSpecial`

**Minor types available for `kGraph3D`:**
- `k3DBars`, `k3DCube`, `k3DCutCorner`, `k3DDiamond`, `k3DOctagon`, `k3DPyramid`, `k3DSquare`
- `k3DRowArea`, `k3DRowLine`, `k3DRowStep`
- `k3DColArea`, `k3DColLine`, `k3DColStep`
- `k3DHoneycombSurface`, `k3DModelSurface`, `k3DSurface`, `k3DScatter`

**Minor types available for `kGraphArea`, `kGraphBars`, and `kGraphLines`:**
- `kAbsolute`, `kAbsoluteDualY`, `kAbsoluteBiPolar`, `kAbsoluteDualYBiPolar`
- `kStacked`, `kStackedDualY`, `kStackedBiPolar`, `kStackedDualYBiPolar`
- `kSideBySide`, `kSideBySideDualY`, `kSideBySideBiPolar`, `kSideBySideDualYBiPolar`
- `kPercent`

**Minor types available for `kGraphPie`:**
- `kNormalPie`, `kRingPie`, `kMultiplePie`, `kMultipleRingPie`
- `kPropMultiplePie`, `kPropMultipleRingPie`
- `kPieBar`, `kRingPieBar`

**Minor types available for `kGraphSpecial`:**
- `kHistogram`, `kSpectralMap`
- `kScatter`, `kScatterDualY`
- `kHighLowOpenClose`, `kDualYHighLowOpenClose`