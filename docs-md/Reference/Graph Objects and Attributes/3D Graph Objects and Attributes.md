3D Graph Objects and Attributes

The following objects only appear in 3D graphs. The 3D graph attributes which begin "$a3d_" describe the
characteristics of 3D graphs. However, some 2D graph attributes which begin "$a2d_" also affect these
objects.

Object
$o3d_colheader
$o3d_colheader_2d
$o3d_colheader_box
$o3d_coltitle
$o3d_coltitle_2d
$o3d_coltitle_box
$o3d_datalabel
$o3d_datalabel_box
$o3d_datamarker
$o3d_floor
$o3d_floor1
Attribute
$o3d_floor2
$o3d_floor3
$o3d_framegrid_x
$o3d_framegrid_y
$o3d_framegrid_z

Can assign Class Description
text
text
area
text
text
area
text
area
area
area
area

text associated with a data group (column)
2D text version of column header
optional box behind $o3d_colheader
title associated with all data groups
2D text version of column title
optional box behind $o3d_coltitle
text label used mainly for scatter graph
box for $o3d_datalabel
2D marker used for scatter graphs
graph floor
front and back faces of graph floor

YES
YES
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

area
area
line
line
line

left and right faces of graph floor
top and bottom faces of graph floor
tick line along x axis on graph cube/frame
tick line along y axis on graph cube/frame
tick line along z axis on graph cube/frame

Attribute
$o3d_lastriserface
$o3d_leftwall
$o3d_leftwall1
$o3d_leftwall2
$o3d_leftwall3
$o3d_lyheader
$o3d_lyheader_2d
$o3d_lyheader_box
$o3d_lytitle
$o3d_lytitle_2d
$o3d_lytitle_box
$o3d_rightwall
$o3d_rightwall1
$o3d_rightwall2
$o3d_rightwall3
$o3d_riserface1
$o3d_riserface2
$o3d_riserface3
$o3d_riserface4
$o3d_riserface5
$o3d_riserface6
$o3d_riserface7
$o3d_riserface8

Can assign Description

YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES

area
area
area
area
area
text
text
text
text
text
text
area
area
area
area
area
area
area
area
area
area
area
area

tenth face of a riser
graph left wall
front and back faces of graph left wall
left and right faces of graph left wall
top and bottom faces of graph left wall
text associated with left vertical axis (y1)
2D text version of left header
optional box behind left y1 header
title associated with left vertical axis (y1)
2D text version of left title
optional box behind left y1 title
graph right wall
front and back faces of graph right wall
left and right faces of graph right wall
top and bottom faces of graph right wall
first face of a riser
second face of a riser
third face of a riser
fourth face of a riser
fifth face of a riser
sixth face of a riser
seventh face of a riser
eighth face of a riser

Attribute
$o3d_riserface9
$o3d_risergrid_x
$o3d_risergrid_y
$o3d_risergrid_z
$o3d_rowheader
$o3d_rowheader_2d
$o3d_rowheader_box
$o3d_rowtitle
$o3d_rowtitle_2d
$o3d_rowtitle_box
$o3d_ryheader
$o3d_ryheader_2d
$o3d_ryheader_box
$o3d_rytitle
$o3d_rytitle_2d
$o3d_rytitle_box
$o3d_scatterline
$o3d_tieline_xx
$o3d_tieline_yy
$o3d_tieline_zz
$a3d_autofit
$a3d_autofit_datalabels
$a3d_autofit_legend

Can assign Description

YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES

ninth face of a riser
tick line along x axis on risers
tick line along y axis on risers
tick line along z axis on risers
text associated with a data series (row)
2D text version of row header
optional box behind $o3d_rowheader
title associated with all data series
2D text version of row title
optional box behind $o3d_rowtitle
text associated with right vertical axis
2D text version of right header
optional box behind $o3d_rytitle
title for right vertical axis
2D text version of right title
optional box behind $o3d_rytitle
line connecting scatter markers
line connecting markers to the left wall
line connecting markers to the floor
line connecting markers to the right wall

area
line
line
line
text
text
area
text
text
area
text
text
area
text
text
area
line
line
line
line
determines if entire cube is autofitted when 3D graph is rotated
determines whether to autofit the text of a data label
autofits text inside the legend box

Can assign Description

Attribute
YES
$a3d_autofit_text
YES
$a3d_autoshade_cube
YES
$a3d_autoshade_risers
YES
$a3d_customview
YES
$a3d_dataformat
YES
$a3d_fixed_2d_text
YES
$a3d_fontbox
YES
$a3d_fontmargin
YES
$a3d_fontoffset
YES
$a3d_fontsize
YES
$a3d_fontwidth
YES
$a3d_format_x
YES
$a3d_format_y1
YES
$a3d_format_y2
YES
$a3d_graph_by_what
YES
$a3d_ignore_series
YES
$a3d_inset_lgnd_icon
YES
$a3d_inset_lgnd_text
YES
$a3d_justify
$a3d_markershape
YES
$a3d_markershape_default YES
YES
$a3d_markersize
YES
$a3d_pict_quality

allows autofitting of a given 3D graph text object
enables/disables auto shading of the 3D cube
enables/disables auto shading of 3D risers
controls 3D custom view angle
selects the format of data input to a 3D graph
selects plain 2D text or 3D appearance sizing
draws a solid-colored box behind a instance of 3D text
sets a margin between a text object and its box
controls offset from axis to text object
sets the relative size of a text object
sets the width of a 3D text object relative to its height
sets format for x-axis numeric text on graphs
sets format for y1-axis numeric text on graphs
sets format for y2-axis numeric text on graphs
selects uniform or different riser types
ignores a specified series
controls the position of legend markers inside legend
controls the position of legend text inside legend
controls justification of 3D text object
selects the shape of markers from 32 preset shapes
selects a default marker shape
controls the size of a marker
selects the picture quality when mapping an image to a polygon

Attribute
$a3d_riserthick
$a3d_scalebase
$a3d_scaleend_x
$a3d_scaleend_y1
$a3d_scaleend_y2
$a3d_scalefreq_beg_x
$a3d_scalefreq_beg_y1
$a3d_scalefreq_beg_y2
$a3d_scalerange_x
$a3d_scalerange_y
$a3d_scalerange_z
$a3d_scaletype_x
$a3d_scaletype_y
$a3d_scaletype_z
$a3d_scatter_n
$a3d_scatter_x
$a3d_scatter_y
$a3d_scatter_z
$a3d_series_type

$a3d_show_offscale_x
$a3d_show_offscale_y
$a3d_show_offscale_z

Can assign Description

YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES

YES
YES
YES

controls the thickness of a riser, x and y, z on floating cubes
sets base of negative risers
enables/disables draw of minimum/maximum labels
enables/disables draw of minimum/maximum labels
enables/disables draw of minimum/maximum labels
selects the beginning frequency of labels on the numeric x axis
selects the beginning frequency of labels on the numeric y1 axis
selects the beginning frequency of labels on the numeric y2 axis
selects auto or manual min/max scale values
selects auto or manual min/max scale values
selects auto or manual min/max scale values
selects logarithmic or linear scaling
selects logarithmic or linear scaling
selects logarithmic or linear scaling
draws a line connecting the markers in a series
draws a line from each marker to the left wall
draws a line from each marker to the left wall
draws a line from each marker to the left wall
select the riser type for a series or group

enable/disable draw of out-of-range values
enable/disable draw of out-of-range values
enable/disable draw of out-of-range values

$a3d_showbox_datalabels YES
YES
$a3d_showtext_all

draws a box around data labels
sets flags to display all 3D text on the graph

$a3d_showtext_datalabels YES
$a3d_square_lgnd_icons YES
YES
$a3d_symbol_forseries
$a3d_text_position
YES
$a3d_uniform_qdrborders YES
YES
$a3d_viewangles
YES
$a3d_viewstruct

enables/disables drawing of data labels
forces legend markers to always be square
selects a symbol for a series
controls the location of a text object
selects uniform or different riser border colors
sets the 3D graph to preset viewing angles
redefines entire 3D viewing scene

