2D Graph Objects and Attributes

The following objects only appear in 2D graphs. The 2D graph attributes which begin "$a2d_" describe the
characteristics of 2D graphs, that is, Area graphs, Bar charts, and Line graphs. However, some 3D graph
attributes which begin "$a3d_" also affect these objects.

Object
$o2d_areariser
$o2d_curve
$o2d_dataline
$o2d_datamarker
$o2d_datatext
$o2d_divbipolar
$o2d_errorbar
$o2d_linr_exp
$o2d_linr_line
$o2d_linr_log
$o2d_linr_natlog
$o2d_linr_npoly
$o2d_linr_text
$o2d_meanline
$o2d_movavgline
$o2d_o1_body
$o2d_o1_label

Can assign Class Description
area
line
line
area
text
line
line
line
line
line
line
line
text
line
line
line
text

quantitative data representation on an area graph
quantitative data series interpolation line
line connecting data markers of a line graph
quantitative data representation point
text value of a quantitative data representation
line dividing bipolar graph surfaces
line identifying values out of range
exponential linear regression line
linear regression line
logarithmic linear regression line
natural logarithmic linear regression line
polynomial linear regression line
formula associated with a linear regression line
histogram mean line
quantitative data series moving average line
primary ordinal axis base line
primary ordinal axis label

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

$o2d_o1_major
$o2d_o1_minor
$o2d_o1_super
$o2d_o2_body
$o2d_o2_label
$o2d_o2_major
$o2d_o2_minor
$o2d_o2_title
$o2d_presdl_conn
$o2d_presdl_connbrk
$o2d_presdl_step
$o2d_presdl_stepbrk
$o2d_riser
$o2d_risershadow
$o2d_stddevline
$o2d_x1_body
$o2d_x1_label
$o2d_x1_major
$o2d_x1_minor
$o2d_x1_title
$o2d_x1_zero
$o2d_y1_body
$o2d_y1_label
$o2d_y1_major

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
YES

line
line
line
line
text
line
line
line
line
line
line
line
area
area
line
line
text
line
line
text
line
line
text
line

primary ordinal axis major grid line
primary ordinal axis minor grid line
primary ordinal axis super grid line
secondary ordinal axis base line
secondary ordinal axis label
secondary ordinal axis major grid line
secondary ordinal axis minor grid line
secondary ordinal axis title
pre-series dependent connection line
pre-series dependent connection line with breaks
pre-series dependent stair-stepped line
pre-series dependent stair-stepped line with breaks
quantitative data representation of a bar graph
visual effect for bar data representation
histogram standard deviation line(s)
x-axis base line
x-axis label
x-axis major grid line
x-axis minor grid line
x-axis title
x-axis zero line
y1-axis base line
y1-axis label
y1-axis major grid line

line
text
line
line
text
line
line
text
line

y1-axis minor grid line
y1-axis title
y1-axis zero line
y2-axis base line
y2-axis label
y2-axis major grid line
y2-axis minor grid line
y2-axis title
y2-axis zero line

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

$o2d_y1_minor
$o2d_y1_title
$o2d_y1_zero
$o2d_y2_body
$o2d_y2_label
$o2d_y2_major
$o2d_y2_minor
$o2d_y2_title
$o2d_y2_zero
Attribute
YES
$a2d_autofit_all
YES
$a2d_autofit_legend
YES
$a2d_autofit_o1
YES
$a2d_autofit_o2
YES
$a2d_autofit_x
YES
$a2d_autofit_y1
YES
$a2d_autofit_y2
$a2d_bar_group_spacing YES
YES
$a2d_bar_riser_width
YES
$a2d_colorbyseries
YES
$a2d_curvecolorasseries
YES
$a2d_curvemoving
YES
$a2d_curvesmooth
YES
$a2d_dataformat

performs all the autofit attributes together
autofits text inside the legend box
automatically chooses a font size for the ordinal axis
automatically chooses a font size for the ordinal axis
automatically chooses a font size for the numeric axis
automatically chooses a font size for the numeric axis
automatically chooses a font size for the numeric axis
sets spacing between groups of bars in side by side graph
sets the width of all riser bars in a bar graph
color bar graph risers by series or group
lock/unlock color to series
set number of data point in moving average curve
sets number of data points to draw a curved line
selects the format of data input to the graph

$a2d_depth_ims_angle
$a2d_depth_ims_thick
$a2d_depth_mode
$a2d_direction_x
$a2d_direction_y1
$a2d_direction_y2
$a2d_exclude_zero_x
$a2d_exclude_zero_y1
$a2d_exclude_zero_y2
$a2d_format_sdline
$a2d_format_x
$a2d_format_y1
$a2d_format_y2
$a2d_formatdtxt_x
$a2d_formatdtxt_y1
$a2d_formatdtxt_y2
$a2d_gridlines_x

$a2d_gridlines_y1

$a2d_gridlines_y2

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

angle of the 3D effect on surface areas of the graph
amount of depth used for the 3D effect on a 2D graph
creates a 3D effect on a 2D graph
selects direction and order of x axis
selects direction and order of y1 axis
selects direction and order of y2 axis
exclude zero as axis origin based on data range
exclude zero as axis origin based on data range
exclude zero as axis origin based on data range
formats a series-dependent line
sets format for x-axis numeric text on graphs
sets format for y1-axis numeric text on graphs
sets format for y2-axis numeric text on graphs
formats an instance of numeric text
formats an instance of numeric text
formats an instance of numeric text
controls the appearance of numeric x axis grid line; one of the
following: kNoHash, kGrid, kGridExtended, kTickIn, kTickOut,
kTickSpan
controls the appearance of numeric y1 axis grid line; for line types
see $a2d_gridlines_x
controls the appearance of numeric y2 axis grid line; for line types
see $a2d_gridlines_x

$a2d_gridlinesord_o1

YES

$a2d_gridlinesord_o2

YES

$a2d_gridmodemajor_o1 YES
$a2d_gridmodeminor_o1 YES
YES
$a2d_hl_color
YES
$a2d_ignore_series
YES
$a2d_inset_lgnd_icon
YES
$a2d_inset_lgnd_text
YES
$a2d_labelfreq_beg_o1
YES
$a2d_labelfreq_o1
YES
$a2d_labelmode_o1
YES
$a2d_labelmode_o2
$a2d_labelwraplines_o1
YES
$a2d_labelwrapmode_o1 YES
YES
$a2d_log_x
YES
$a2d_log_y1
YES
$a2d_log_y2
YES
$a2d_markershape
YES
$a2d_markersize
YES
$a2d_orientation
YES
$a2d_place_o1

controls the appearance of the ordinal 1 axis grid lines; one of the
following: kNoHash, kGrid, kGridExtended, kTickIn, kTickOut,
kTickSpan
controls the appearance of the ordinal 2 axis grid lines; for line types
see $a2d_gridlinesord_o1
selects major grid line mode
selects minor grid line mode
highlights a group in a series
ignores a specified series
controls the position of legend markers inside legend
controls the position of legend text inside legend
selects starting frequency of header labels
selects frequency of header labels
selects the mode to draw labels
selects the mode to draw labels
selects multiline labels
selects the wrap mode for multiline labels
selects logarithmic or linear scaling
selects logarithmic or linear scaling
selects logarithmic or linear scaling
selects the shape of markers from 32 preset shapes
controls the size of a marker
selects a horizontal or vertical graph
controls placement of data value on risers

$a2d_place_o2
$a2d_place_x
$a2d_place_y1
$a2d_place_y2
$a2d_presdl_conn
$a2d_presdl_connbrk
$a2d_presdl_step
$a2d_presdl_stepbrk
$a2d_presdl_stepvert
$a2d_scale_x
$a2d_scale_y1
$a2d_scale_y2
$a2d_scalebase
$a2d_scaleend_x
$a2d_scaleend_y1
$a2d_scaleend_y2
$a2d_scalefreq_beg_o2
$a2d_scalefreq_beg_x
$a2d_scalefreq_beg_y1
$a2d_scalefreq_beg_y2
$a2d_scalefreq_end_o1
$a2d_scalefreq_end_o2
$a2d_scalefreq_end_x
$a2d_scalefreq_end_y1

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
YES

controls placement of data value on risers
controls placement  of data value on riser
controls placement  of data value on riser
controls placement  of data value on riser
draws pre-series dependent connection line
draws connection line with breaks for missing data points
draws pre-series dependent step connection line
draws step connection line with break for missing data points
draws vertical step connection line
sets auto or manual min/max scale values for x-axis
sets auto or manual min/max scale values for y1-axis
sets auto or manual min/max scale values for y2-axis
sets base of negative risers
enables/disables draw of minimum/maximum labels
enables/disables draw of minimum/maximum labels
enables/disables draw of minimum/maximum labels
selects the frequency of labels on the ordinal axis
selects the beginning frequency of labels on the numeric x axis
selects the beginning frequency of labels on the numeric y1 axis
selects the beginning frequency of labels on the numeric y2 axis
selects ending frequency of labels on the ordinal 1 axis
selects ending frequency of labels on the ordinal 2 axis
selects ending frequency of labels on numeric x axis
selects ending frequency of labels on numeric y1 axis

YES
$a2d_scalefreq_end_y2
YES
$a2d_scalefreq_x
YES
$a2d_scalefreq_y1
YES
$a2d_scalefreq_y2
YES
$a2d_scimovavg
YES
$a2d_sddataline_type
YES
$a2d_sdemphasized
YES
$a2d_sdlineconn
YES
$a2d_sdlinecurv
YES
$a2d_sdlinelinr_corr
$a2d_sdlinelinr_exp
YES
$a2d_sdlinelinr_formula YES
YES
$a2d_sdlinelinr_line
YES
$a2d_sdlinelinr_log
YES
$a2d_sdlinelinr_natlog
$a2d_sdlinelinr_npoly
YES
$a2d_sdlinelinr_npolyfac YES
YES
$a2d_sdlinemean
YES
$a2d_sdlinemova
YES
$a2d_sdlinestdd
YES
$a2d_show_datatext
YES
$a2d_show_offscale_x
YES
$a2d_show_offscale_y1
YES
$a2d_show_offscale_y2

selects ending frequency of labels on numeric y2 axis
selects the frequency of labels on the numeric x axis
selects the frequency of labels on the numeric y1 axis
selects the frequency of labels on the numeric y2 axis
does moving average curve uses scientific or financial method
display markers, lines, or both
emphasize a series
if set, draws connected line along a series on the graph
if set, draws a smooth curve along a series on the graph
selects the correction coefficient text
draws an exponential linear regression line
selects the formula text for the linear regression lines
draws a linear regression line
draws a common log linear regression line
draws a natural log linear regression line
draws a polynomial fit line for a serial on a graph
sets the degree of linear regression for the poly line
if set, draws a mean average line for a series on the graph
if set, draws a moving average line for a series on the graph
if set, draws a standard deviation line for a series on the graph
determines if a data value is displayed for a data point
enable/disable draw of out-of-range values
enable/disable draw of out-of-range values
enable/disable draw of out-of-range values

YES
$a2d_side_o1
YES
$a2d_side_o2
YES
$a2d_side_x
YES
$a2d_side_y1
YES
$a2d_side_y2
YES
$a2d_size_errorbars
$a2d_splity_nd
YES
$a2d_square_lgnd_icons YES
YES
$a2d_stagger_o1
YES
$a2d_stagger_o2
YES
$a2d_stagger_x
YES
$a2d_stagger_y2
YES
$a2d_stagger_y2
$a2d_symbol_forseries
YES
$a2d_uniform_qdrborders YES
$a2d_uniform_qdrshapes YES

determines which side of graph ordinal 1 axis labels are displayed
determines which side of graph ordinal 2 axis labels are displayed
determines which side of graph numeric x axis labels are shown
determines which side of graph numeric y1 axis labels are shown
determines which side of graph numeric y2 axis labels are shown
sets the size of an error bar
determines which y axis, y1 or y2, that a series belongs to
forces legend markers to always be square
causes ordinal 1 axis labels to alternate between two lines
causes ordinal 2 axis labels to alternate between two lines
causes numeric labels to alternate between two lines
causes numeric labels to alternate between two lines
causes numeric labels to alternate between two lines
selects a symbol for a series
selects uniform or different riser border colors
selects uniform or different riser shapes

