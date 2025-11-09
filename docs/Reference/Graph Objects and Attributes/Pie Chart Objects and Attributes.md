# Pie Chart Objects and Attributes

The following objects only appear in pie charts. The pie chart attributes which begin `$api_` describe the characteristics of pie charts.

## Objects

| Object | Can assign Class | Description |
|--------|------------------|-------------|
| `$opi_feeler` | YES | Line drawn from pie slice to slice label |
| `$opi_lblfeeler` | YES | Text label associated with `$opi_feeler` |
| `$opi_lblpie` | YES | Text associated with a pie |
| `$opi_lblring` | YES | Text drawn in the center of a ring pie |
| `$opi_slice` | YES | Area representing an individual slice in a pie, that is, a quantitative data representation |
| `$opi_slicecrust` | YES | Area representing the outer edge of a pie slice |
| `$opi_sliceface` | YES | Area representing the top/face of a pie slice |
| `$opi_slicering` | YES | Area representing the inside edge of a pie slice |

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$api_autofit_lblpie` | YES | Autofits group label in the `$api_inset_lblpie` box |
| `$api_depth` | YES | Apparent depth of the pie, thickness of the crust |
| `$api_draw_clockwise` | YES | Determines the direction pie slices are drawn |
| `$api_feeler_center` | YES | Sets distance from center of pie to start of pie feeler |
| `$api_feeler_horz` | YES | Sets the distance of horizontal portion of feeler |
| `$api_feeler_radial` | YES | Sets the radial distance of the feeler |
| `$api_format_datatext` | YES | Selects the format of data labels at the end of feelers |
| `$api_format_ringtext` | YES | Selects the format for numeric text in the ring of a pie |
| `$api_inset_lblpie` | YES | Defines the margins for the group title |
| `$api_inset_pie` | YES | Defines the margins around a pie |
| `$api_piesperrow` | YES | Number of pies per row in a multiple pie chart |
| `$api_rotate` | YES | Number of degrees to rotate the pie |
| `$api_showfeeler` | YES | Determines whether or not feelers are displayed |
| `$api_show_lblfeeler` | YES | Determines if labels are displayed at end of feelers |
| `$api_show_lblpie` | YES | Enables/disables the group title |
| `$api_slice_delete` | YES | Deletes a slice |
| `$api_slice_move` | YES | Distance to detach a slice from the pie |
| `$api_slice_restore` | YES | Detach all pie slices by same amount, usually 0 |
| `$api_tilt` | YES | Controls the tilt, viewing angle, of a pie |
| `$api_tilt_on` | YES | Controls whether a pie is tilted or not |