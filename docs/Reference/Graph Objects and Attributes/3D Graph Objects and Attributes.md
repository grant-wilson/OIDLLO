# 3D Graph Objects and Attributes

The following objects only appear in 3D graphs. The 3D graph attributes which begin with `$a3d_` describe the characteristics of 3D graphs. However, some 2D graph attributes which begin with `$a2d_` also affect these objects.

## 3D Graph Objects

### Column and Title Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_colheader` | YES | text | Text associated with a data group (column) |
| `$o3d_colheader_2d` | YES | text | 2D text version of column header |
| `$o3d_colheader_box` | YES | area | Optional box behind `$o3d_colheader` |
| `$o3d_coltitle` | YES | text | Title associated with all data groups |
| `$o3d_coltitle_2d` | YES | text | 2D text version of column title |
| `$o3d_coltitle_box` | YES | area | Optional box behind `$o3d_coltitle` |

### Data Label and Marker Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_datalabel` | YES | text | Text label used mainly for scatter graph |
| `$o3d_datalabel_box` | YES | area | Box for `$o3d_datalabel` |
| `$o3d_datamarker` | YES | area | 2D marker used for scatter graphs |

### Floor Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_floor` | YES | area | Graph floor |
| `$o3d_floor1` | YES | area | Front and back faces of graph floor |
| `$o3d_floor2` | YES | area | Left and right faces of graph floor |
| `$o3d_floor3` | YES | area | Top and bottom faces of graph floor |

### Frame Grid Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_framegrid_x` | YES | line | Tick line along x axis on graph cube/frame |
| `$o3d_framegrid_y` | YES | line | Tick line along y axis on graph cube/frame |
| `$o3d_framegrid_z` | YES | line | Tick line along z axis on graph cube/frame |

### Wall Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_leftwall` | YES | area | Graph left wall |
| `$o3d_leftwall1` | YES | area | Front and back faces of graph left wall |
| `$o3d_leftwall2` | YES | area | Left and right faces of graph left wall |
| `$o3d_leftwall3` | YES | area | Top and bottom faces of graph left wall |
| `$o3d_rightwall` | YES | area | Graph right wall |
| `$o3d_rightwall1` | YES | area | Front and back faces of graph right wall |
| `$o3d_rightwall2` | YES | area | Left and right faces of graph right wall |
| `$o3d_rightwall3` | YES | area | Top and bottom faces of graph right wall |

### Left Y-Axis Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_lyheader` | YES | text | Text associated with left vertical axis (y1) |
| `$o3d_lyheader_2d` | YES | text | 2D text version of left header |
| `$o3d_lyheader_box` | YES | text | Optional box behind left y1 header |
| `$o3d_lytitle` | YES | text | Title associated with left vertical axis (y1) |
| `$o3d_lytitle_2d` | YES | text | 2D text version of left title |
| `$o3d_lytitle_box` | YES | text | Optional box behind left y1 title |

### Right Y-Axis Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_ryheader` | YES | text | Text associated with right vertical axis |
| `$o3d_ryheader_2d` | YES | text | 2D text version of right header |
| `$o3d_ryheader_box` | YES | area | Optional box behind `$o3d_rytitle` |
| `$o3d_rytitle` | YES | text | Title for right vertical axis |
| `$o3d_rytitle_2d` | YES | text | 2D text version of right title |
| `$o3d_rytitle_box` | YES | area | Optional box behind `$o3d_rytitle` |

### Riser Face Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_riserface1` | YES | area | First face of a riser |
| `$o3d_riserface2` | YES | area | Second face of a riser |
| `$o3d_riserface3` | YES | area | Third face of a riser |
| `$o3d_riserface4` | YES | area | Fourth face of a riser |
| `$o3d_riserface5` | YES | area | Fifth face of a riser |
| `$o3d_riserface6` | YES | area | Sixth face of a riser |
| `$o3d_riserface7` | YES | area | Seventh face of a riser |
| `$o3d_riserface8` | YES | area | Eighth face of a riser |
| `$o3d_riserface9` | YES | area | Ninth face of a riser |
| `$o3d_lastriserface` | YES | area | Tenth face of a riser |

### Riser Grid Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_risergrid_x` | YES | line | Tick line along x axis on risers |
| `$o3d_risergrid_y` | YES | line | Tick line along y axis on risers |
| `$o3d_risergrid_z` | YES | line | Tick line along z axis on risers |

### Row Header and Title Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_rowheader` | YES | text | Text associated with a data series (row) |
| `$o3d_rowheader_2d` | YES | text | 2D text version of row header |
| `$o3d_rowheader_box` | YES | area | Optional box behind `$o3d_rowheader` |
| `$o3d_rowtitle` | YES | text | Title associated with all data series |
| `$o3d_rowtitle_2d` | YES | text | 2D text version of row title |
| `$o3d_rowtitle_box` | YES | area | Optional box behind `$o3d_rowtitle` |

### Scatter and Tie Line Objects

| Object | Can Assign | Class | Description |
|--------|-----------|-------|-------------|
| `$o3d_scatterline` | YES | line | Line connecting scatter markers |
| `$o3d_tieline_xx` | YES | line | Line connecting markers to the left wall |
| `$o3d_tieline_yy` | YES | line | Line connecting markers to the floor |
| `$o3d_tieline_zz` | YES | line | Line connecting markers to the right wall |

## 3D Graph Attributes

### Autofit Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_autofit` | YES | Determines if entire cube is autofitted when 3D graph is rotated |
| `$a3d_autofit_datalabels` | YES | Determines whether to autofit the text of a data label |
| `$a3d_autofit_legend` | YES | Autofits text inside the legend box |
| `$a3d_autofit_text` | YES | Allows autofitting of a given 3D graph text object |

### Shading Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_autoshade_cube` | YES | Enables/disables auto shading of the 3D cube |
| `$a3d_autoshade_risers` | YES | Enables/disables auto shading of 3D risers |

### View Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_customview` | YES | Controls 3D custom view angle |
| `$a3d_viewangles` | YES | Sets the 3D graph to preset viewing angles |
| `$a3d_viewstruct` | YES | Redefines entire 3D viewing scene |

### Data Format Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_dataformat` | YES | Selects the format of data input to a 3D graph |
| `$a3d_format_x` | YES | Sets format for x-axis numeric text on graphs |
| `$a3d_format_y1` | YES | Sets format for y1-axis numeric text on graphs |
| `$a3d_format_y2` | YES | Sets format for y2-axis numeric text on graphs |

### Font and Text Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_fixed_2d_text` | YES | Selects plain 2D text or 3D appearance sizing |
| `$a3d_fontbox` | YES | Draws a solid-colored box behind an instance of 3D text |
| `$a3d_fontmargin` | YES | Sets a margin between a text object and its box |
| `$a3d_fontoffset` | YES | Controls offset from axis to text object |
| `$a3d_fontsize` | YES | Sets the relative size of a text object |
| `$a3d_fontwidth` | YES | Sets the width of a 3D text object relative to its height |
| `$a3d_justify` | YES | Controls justification of 3D text object |
| `$a3d_text_position` | YES | Controls the location of a text object |

### Graph Display Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_graph_by_what` | YES | Selects uniform or different riser types |
| `$a3d_ignore_series` | YES | Ignores a specified series |
| `$a3d_series_type` | YES | Select the riser type for a series or group |

### Legend Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_inset_lgnd_icon` | YES | Controls the position of legend markers inside legend |
| `$a3d_inset_lgnd_text` | YES | Controls the position of legend text inside legend |
| `$a3d_square_lgnd_icons` | YES | Forces legend markers to always be square |

### Marker Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_markershape` | YES | Selects the shape of markers from 32 preset shapes |
| `$a3d_markershape_default` | YES | Selects a default marker shape |
| `$a3d_markersize` | YES | Controls the size of a marker |

### Picture Quality Attribute

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_pict_quality` | YES | Selects the picture quality when mapping an image to a polygon |

### Riser Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_riserthick` | YES | Controls the thickness of a riser, x and y, z on floating cubes |
| `$a3d_uniform_qdrborders` | YES | Selects uniform or different riser border colors |

### Scale Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_scalebase` | YES | Sets base of negative risers |
| `$a3d_scaleend_x` | YES | Enables/disables draw of minimum/maximum labels |
| `$a3d_scaleend_y1` | YES | Enables/disables draw of minimum/maximum labels |
| `$a3d_scaleend_y2` | YES | Enables/disables draw of minimum/maximum labels |
| `$a3d_scalefreq_beg_x` | YES | Selects the beginning frequency of labels on the numeric x axis |
| `$a3d_scalefreq_beg_y1` | YES | Selects the beginning frequency of labels on the numeric y1 axis |
| `$a3d_scalefreq_beg_y2` | YES | Selects the beginning frequency of labels on the numeric y2 axis |
| `$a3d_scalerange_x` | YES | Selects auto or manual min/max scale values |
| `$a3d_scalerange_y` | YES | Selects auto or manual min/max scale values |
| `$a3d_scalerange_z` | YES | Selects auto or manual min/max scale values |
| `$a3d_scaletype_x` | YES | Selects logarithmic or linear scaling |
| `$a3d_scaletype_y` | YES | Selects logarithmic or linear scaling |
| `$a3d_scaletype_z` | YES | Selects logarithmic or linear scaling |

### Scatter Graph Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_scatter_n` | YES | Draws a line connecting the markers in a series |
| `$a3d_scatter_x` | YES | Draws a line from each marker to the left wall |
| `$a3d_scatter_y` | YES | Draws a line from each marker to the left wall |
| `$a3d_scatter_z` | YES | Draws a line from each marker to the left wall |

### Show Off-Scale Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_show_offscale_x` | YES | Enable/disable draw of out-of-range values |
| `$a3d_show_offscale_y` | YES | Enable/disable draw of out-of-range values |
| `$a3d_show_offscale_z` | YES | Enable/disable draw of out-of-range values |

### Show Box and Text Attributes

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_showbox_datalabels` | YES | Draws a box around data labels |
| `$a3d_showtext_all` | YES | Sets flags to display all 3D text on the graph |
| `$a3d_showtext_datalabels` | YES | Enables/disables drawing of data labels |

### Symbol Attribute

| Attribute | Can Assign | Description |
|-----------|-----------|-------------|
| `$a3d_symbol_forseries` | YES | Selects a symbol for a series |