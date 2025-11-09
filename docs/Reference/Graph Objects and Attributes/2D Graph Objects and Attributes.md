# 2D Graph Objects and Attributes

The following objects only appear in 2D graphs. The 2D graph attributes which begin `$a2d_` describe the characteristics of 2D graphs, that is, Area graphs, Bar charts, and Line graphs. However, some 3D graph attributes which begin `$a3d_` also affect these objects.

## 2D Graph Objects

| Object | Class | Description | Can Assign |
|--------|-------|-------------|------------|
| `$o2d_areariser` | area | quantitative data representation on an area graph | YES |
| `$o2d_curve` | line | quantitative data series interpolation line | YES |
| `$o2d_dataline` | line | line connecting data markers of a line graph | YES |
| `$o2d_datamarker` | area | quantitative data representation point | YES |
| `$o2d_datatext` | text | text value of a quantitative data representation | YES |
| `$o2d_divbipolar` | line | line dividing bipolar graph surfaces | YES |
| `$o2d_errorbar` | line | line identifying values out of range | YES |
| `$o2d_linr_exp` | line | exponential linear regression line | YES |
| `$o2d_linr_line` | line | linear regression line | YES |
| `$o2d_linr_log` | line | logarithmic linear regression line | YES |
| `$o2d_linr_natlog` | line | natural logarithmic linear regression line | YES |
| `$o2d_linr_npoly` | line | polynomial linear regression line | YES |
| `$o2d_linr_text` | text | formula associated with a linear regression line | YES |
| `$o2d_meanline` | line | histogram mean line | YES |
| `$o2d_movavgline` | line | quantitative data series moving average line | YES |
| `$o2d_o1_body` | line | primary ordinal axis base line | YES |
| `$o2d_o1_label` | text | primary ordinal axis label | YES |
| `$o2d_o1_major` | line | primary ordinal axis major grid line | YES |
| `$o2d_o1_minor` | line | primary ordinal axis minor grid line | YES |
| `$o2d_o1_super` | line | primary ordinal axis super grid line | YES |
| `$o2d_o2_body` | line | secondary ordinal axis base line | YES |
| `$o2d_o2_label` | text | secondary ordinal axis label | YES |
| `$o2d_o2_major` | line | secondary ordinal axis major grid line | YES |
| `$o2d_o2_minor` | line | secondary ordinal axis minor grid line | YES |
| `$o2d_o2_title` | line | secondary ordinal axis title | YES |
| `$o2d_presdl_conn` | line | pre-series dependent connection line | YES |
| `$o2d_presdl_connbrk` | line | pre-series dependent connection line with breaks | YES |
| `$o2d_presdl_step` | line | pre-series dependent stair-stepped line | YES |
| `$o2d_presdl_stepbrk` | line | pre-series dependent stair-stepped line with breaks | YES |
| `$o2d_riser` | area | quantitative data representation of a bar graph | YES |
| `$o2d_risershadow` | area | visual effect for bar data representation | YES |
| `$o2d_stddevline` | line | histogram standard deviation line(s) | YES |
| `$o2d_x1_body` | line | x-axis base line | YES |
| `$o2d_x1_label` | text | x-axis label | YES |
| `$o2d_x1_major` | line | x-axis major grid line | YES |
| `$o2d_x1_minor` | line | x-axis minor grid line | YES |
| `$o2d_x1_title` | text | x-axis title | YES |
| `$o2d_x1_zero` | line | x-axis zero line | YES |
| `$o2d_y1_body` | line | y1-axis base line | YES |
| `$o2d_y1_label` | text | y1-axis label | YES |
| `$o2d_y1_major` | line | y1-axis major grid line | YES |
| `$o2d_y1_minor` | line | y1-axis minor grid line | YES |
| `$o2d_y1_title` | text | y1-axis title | YES |
| `$o2d_y1_zero` | line | y1-axis zero line | YES |
| `$o2d_y2_body` | line | y2-axis base line | YES |
| `$o2d_y2_label` | text | y2-axis label | YES |
| `$o2d_y2_major` | line | y2-axis major grid line | YES |
| `$o2d_y2_minor` | line | y2-axis minor grid line | YES |
| `$o2d_y2_title` | text | y2-axis title | YES |
| `$o2d_y2_zero` | line | y2-axis zero line | YES |

## 2D Graph Attributes

### General Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_autofit_all` | performs all the autofit attributes together | YES |
| `$a2d_autofit_legend` | autofits text inside the legend box | YES |
| `$a2d_autofit_o1` | automatically chooses a font size for the ordinal axis | YES |
| `$a2d_autofit_o2` | automatically chooses a font size for the ordinal axis | YES |
| `$a2d_autofit_x` | automatically chooses a font size for the numeric axis | YES |
| `$a2d_autofit_y1` | automatically chooses a font size for the numeric axis | YES |
| `$a2d_autofit_y2` | automatically chooses a font size for the numeric axis | YES |

### Bar Graph Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_bar_group_spacing` | sets spacing between groups of bars in side by side graph | YES |
| `$a2d_bar_riser_width` | sets the width of all riser bars in a bar graph | YES |
| `$a2d_colorbyseries` | color bar graph risers by series or group | YES |

### Curve and Line Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_curvecolorasseries` | lock/unlock color to series | YES |
| `$a2d_curvemoving` | set number of data point in moving average curve | YES |
| `$a2d_curvesmooth` | sets number of data points to draw a curved line | YES |

### Data Format Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_dataformat` | selects the format of data input to the graph | YES |

### 3D Depth Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_depth_ims_angle` | angle of the 3D effect on surface areas of the graph | YES |
| `$a2d_depth_ims_thick` | amount of depth used for the 3D effect on a 2D graph | YES |
| `$a2d_depth_mode` | creates a 3D effect on a 2D graph | YES |

### Axis Direction Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_direction_x` | selects direction and order of x axis | YES |
| `$a2d_direction_y1` | selects direction and order of y1 axis | YES |
| `$a2d_direction_y2` | selects direction and order of y2 axis | YES |

### Axis Zero Exclusion Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_exclude_zero_x` | exclude zero as axis origin based on data range | YES |
| `$a2d_exclude_zero_y1` | exclude zero as axis origin based on data range | YES |
| `$a2d_exclude_zero_y2` | exclude zero as axis origin based on data range | YES |

### Format Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_format_sdline` | formats a series-dependent line | YES |
| `$a2d_format_x` | sets format for x-axis numeric text on graphs | YES |
| `$a2d_format_y1` | sets format for y1-axis numeric text on graphs | YES |
| `$a2d_format_y2` | sets format for y2-axis numeric text on graphs | YES |
| `$a2d_formatdtxt_x` | formats an instance of numeric text | YES |
| `$a2d_formatdtxt_y1` | formats an instance of numeric text | YES |
| `$a2d_formatdtxt_y2` | formats an instance of numeric text | YES |

### Grid Line Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_gridlines_x` | controls the appearance of numeric x axis grid line; one of the following: `kNoHash`, `kGrid`, `kGridExtended`, `kTickIn`, `kTickOut`, `kTickSpan` | YES |
| `$a2d_gridlines_y1` | controls the appearance of numeric y1 axis grid line; for line types see `$a2d_gridlines_x` | YES |
| `$a2d_gridlines_y2` | controls the appearance of numeric y2 axis grid line; for line types see `$a2d_gridlines_x` | YES |
| `$a2d_gridlinesord_o1` | controls the appearance of the ordinal 1 axis grid lines; one of the following: `kNoHash`, `kGrid`, `kGridExtended`, `kTickIn`, `kTickOut`, `kTickSpan` | YES |
| `$a2d_gridlinesord_o2` | controls the appearance of the ordinal 2 axis grid lines; for line types see `$a2d_gridlinesord_o1` | YES |
| `$a2d_gridmodemajor_o1` | selects major grid line mode | YES |
| `$a2d_gridmodeminor_o1` | selects minor grid line mode | YES |

### Highlighting and Display Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_hl_color` | highlights a group in a series | YES |
| `$a2d_ignore_series` | ignores a specified series | YES |

### Legend Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_inset_lgnd_icon` | controls the position of legend markers inside legend | YES |
| `$a2d_inset_lgnd_text` | controls the position of legend text inside legend | YES |
| `$a2d_square_lgnd_icons` | forces legend markers to always be square | YES |

### Label Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_labelfreq_beg_o1` | selects starting frequency of header labels | YES |
| `$a2d_labelfreq_o1` | selects frequency of header labels | YES |
| `$a2d_labelmode_o1` | selects the mode to draw labels | YES |
| `$a2d_labelmode_o2` | selects the mode to draw labels | YES |
| `$a2d_labelwraplines_o1` | selects multiline labels | YES |
| `$a2d_labelwrapmode_o1` | selects the wrap mode for multiline labels | YES |

### Logarithmic Scaling Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_log_x` | selects logarithmic or linear scaling | YES |
| `$a2d_log_y1` | selects logarithmic or linear scaling | YES |
| `$a2d_log_y2` | selects logarithmic or linear scaling | YES |

### Marker Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_markershape` | selects the shape of markers from 32 preset shapes | YES |
| `$a2d_markersize` | controls the size of a marker | YES |

### Orientation Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_orientation` | selects a horizontal or vertical graph | YES |

### Placement Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_place_o1` | controls placement of data value on risers | YES |
| `$a2d_place_o2` | controls placement of data value on risers | YES |
| `$a2d_place_x` | controls placement of data value on riser | YES |
| `$a2d_place_y1` | controls placement of data value on riser | YES |
| `$a2d_place_y2` | controls placement of data value on riser | YES |

### Pre-Series Dependent Line Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_presdl_conn` | draws pre-series dependent connection line | YES |
| `$a2d_presdl_connbrk` | draws connection line with breaks for missing data points | YES |
| `$a2d_presdl_step` | draws pre-series dependent step connection line | YES |
| `$a2d_presdl_stepbrk` | draws step connection line with break for missing data points | YES |
| `$a2d_presdl_stepvert` | draws vertical step connection line | YES |

### Scale Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_scale_x` | sets auto or manual min/max scale values for x-axis | YES |
| `$a2d_scale_y1` | sets auto or manual min/max scale values for y1-axis | YES |
| `$a2d_scale_y2` | sets auto or manual min/max scale values for y2-axis | YES |
| `$a2d_scalebase` | sets base of negative risers | YES |
| `$a2d_scaleend_x` | enables/disables draw of minimum/maximum labels | YES |
| `$a2d_scaleend_y1` | enables/disables draw of minimum/maximum labels | YES |
| `$a2d_scaleend_y2` | enables/disables draw of minimum/maximum labels | YES |

### Scale Frequency Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_scalefreq_beg_o2` | selects the frequency of labels on the ordinal axis | YES |
| `$a2d_scalefreq_beg_x` | selects the beginning frequency of labels on the numeric x axis | YES |
| `$a2d_scalefreq_beg_y1` | selects the beginning frequency of labels on the numeric y1 axis | YES |
| `$a2d_scalefreq_beg_y2` | selects the beginning frequency of labels on the numeric y2 axis | YES |
| `$a2d_scalefreq_end_o1` | selects ending frequency of labels on the ordinal 1 axis | YES |
| `$a2d_scalefreq_end_o2` | selects ending frequency of labels on the ordinal 2 axis | YES |
| `$a2d_scalefreq_end_x` | selects ending frequency of labels on numeric x axis | YES |
| `$a2d_scalefreq_end_y1` | selects ending frequency of labels on numeric y1 axis | YES |
| `$a2d_scalefreq_end_y2` | selects ending frequency of labels on numeric y2 axis | YES |
| `$a2d_scalefreq_x` | selects the frequency of labels on the numeric x axis | YES |
| `$a2d_scalefreq_y1` | selects the frequency of labels on the numeric y1 axis | YES |
| `$a2d_scalefreq_y2` | selects the frequency of labels on the numeric y2 axis | YES |

### Series-Dependent Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_scimoavg` | does moving average curve uses scientific or financial method | YES |
| `$a2d_sddataline_type` | display markers, lines, or both | YES |
| `$a2d_sdemphasized` | emphasize a series | YES |
| `$a2d_sdlineconn` | if set, draws connected line along a series on the graph | YES |
| `$a2d_sdlinecurv` | if set, draws a smooth curve along a series on the graph | YES |

### Linear Regression Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_sdlinelinr_corr` | selects the correction coefficient text | YES |
| `$a2d_sdlinelinr_exp` | draws an exponential linear regression line | YES |
| `$a2d_sdlinelinr_formula` | selects the formula text for the linear regression lines | YES |
| `$a2d_sdlinelinr_line` | draws a linear regression line | YES |
| `$a2d_sdlinelinr_log` | draws a common log linear regression line | YES |
| `$a2d_sdlinelinr_natlog` | draws a natural log linear regression line | YES |
| `$a2d_sdlinelinr_npoly` | draws a polynomial fit line for a serial on a graph | YES |
| `$a2d_sdlinelinr_npolyfac` | sets the degree of linear regression for the poly line | YES |

### Statistical Line Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_sdlinemean` | if set, draws a mean average line for a series on the graph | YES |
| `$a2d_sdlinemova` | if set, draws a moving average line for a series on the graph | YES |
| `$a2d_sdlinestdd` | if set, draws a standard deviation line for a series on the graph | YES |

### Display Control Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_show_datatext` | determines if a data value is displayed for a data point | YES |
| `$a2d_show_offscale_x` | enable/disable draw of out-of-range values | YES |
| `$a2d_show_offscale_y1` | enable/disable draw of out-of-range values | YES |
| `$a2d_show_offscale_y2` | enable/disable draw of out-of-range values | YES |

### Axis Side Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_side_o1` | determines which side of graph ordinal 1 axis labels are displayed | YES |
| `$a2d_side_o2` | determines which side of graph ordinal 2 axis labels are displayed | YES |
| `$a2d_side_x` | determines which side of graph numeric x axis labels are shown | YES |
| `$a2d_side_y1` | determines which side of graph numeric y1 axis labels are shown | YES |
| `$a2d_side_y2` | determines which side of graph numeric y2 axis labels are shown | YES |

### Error Bar Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_size_errorbars` | sets the size of an error bar | YES |

### Split Y-Axis Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_splity_nd` | determines which y axis, y1 or y2, that a series belongs to | YES |

### Stagger Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_stagger_o1` | causes ordinal 1 axis labels to alternate between two lines | YES |
| `$a2d_stagger_o2` | causes ordinal 2 axis labels to alternate between two lines | YES |
| `$a2d_stagger_x` | causes numeric labels to alternate between two lines | YES |
| `$a2d_stagger_y2` | causes numeric labels to alternate between two lines | YES |

### Symbol Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_symbol_forseries` | selects a symbol for a series | YES |

### Riser Attributes

| Attribute | Description | Can Assign |
|-----------|-------------|------------|
| `$a2d_uniform_qdrborders` | selects uniform or different riser border colors | YES |
| `$a2d_uniform_qdrshapes` | selects uniform or different riser shapes | YES |