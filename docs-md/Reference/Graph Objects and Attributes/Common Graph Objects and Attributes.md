Common Graph Objects and Attributes

The following objects appear in all graph types. The common graph attributes which begin "$a_" define the
appearance of the common graph objects.

Object
$background
$frame
$footnote
$subtitle
$title
$legend
$legendline
$legendmarker
$legendtext
Attribute
$a_areacolor_none
$a_areapattern
$a_areasfx_wash
$a_areasfx_picture
$a_fontalign
$a_fontcolor_none
$a_fontname
$a_fontorient

Can assign Class Description
area
area
text
text
text
area
line
area
text

background of a graph
graph frame
footnote label
subtitle label
title label
legend area
legend line
legend marker
legend text

YES
YES
YES
YES
YES
YES
YES
YES
YES

Can assign Description

YES
YES
YES
YES
YES
YES
YES
YES

makes an area transparent
applies a pattern to an area, eg, horizontal, vertical, diagonal, etc.
applies a wash special effect to an area
applies a picture special effect to an area
aligns the text left, right, center, or justified relative to bounding box
makes a text object transparent
select a font to use for text objects
sets the font orientation for text objects

$a_fontsize
$a_fontstyle
$a_graph_preset

YES
YES
YES

$a_linecolor_none
$a_linepattern
$a_linewidth

YES
YES
YES

font size  for text objects
selects a font style (underline, bold, etc.) for text objects
sets the graph major and minor type; Major types are: kGraph3D,
kGraphArea, kGraphBars, kGraphLines, kGraphPie, kGraphSpecial.
The following minor types are available for the kGraph3D major
type: k3DBars, k3DCube, k3DCutCorner, k3DDiamond,
k3DOctagon, k3DPyramid, k3DSquare, k3DRowArea, k3DRowLine,
k3DRowStep, k3DColArea, k3DColLine, k3DColStep,
k3DHoneycombSurface, k3DModelSurface, k3DSurface, k3DScatter.
Minor types available for the kGraphArea: kGraphBars, and
kGraphLines major types: kAbsolute, kAbsoluteDualY,
kAbsoluteBiPolar, kAbsoluteDualYBiPolar, kStacked,
kStackedDualY, kStackedBiPolar, kStackedDualYBiPolar,
kSideBySide, kSideBySideDualY, kSideBySideBiPolar,
kSideBySideDualYBiPolar, kPercent.
Minor types available for the kGraphPie: major type: kNormalPie,
kRingPie, kMultiplePie, kMultipleRingPie, kPropMultiplePie,
kPropMultipleRingPie, kPieBar, kRingPieBar.
Minor types available for the kGraphSpecial: major type:
kHistogram, kSpectralMap, kScatter, kScatterDualY,
kHighLowOpenClose, kDualYHighLowOpenClose
makes a line transparent
set the pattern for a line, e.g. solid, dash, dot, dot and dash
sets the width of a line in virtual coordinates

