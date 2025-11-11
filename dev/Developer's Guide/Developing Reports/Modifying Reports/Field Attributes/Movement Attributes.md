# Numeric and Data Field Attributes

## Show like 1,123.4

Displays thousands separator in numeric fields.

## Lookup Table

Lets you translate short codes from the database into display values in the format `"Default/code1=value1/code2=value2/..."`.

For example: `"Unknown/M=Male/F=Female"`

The first value is the default that will automatically print if the value from the server does not match any of the codes.

# Picture Field Attributes

Picture fields have only the following attributes:
- **Data Field Name**
- **Calculated**
- **Invisible**
- **No line if empty**

Additionally, picture fields include:

## Do Not Scale

Prevents Omnis from making the picture fit into the field area.

# Movement Attributes

Movement attributes let you control the movement and positioning of fields.

## Position and Size

Checking the **Floating** box lets you position the field exactly rather than snapping to the nearest line. You can position the field by entering:
- Pixel position from the **Left** margin
- **Line** number
- **Width** in pixels
- **Height** in pixels

## Autosize Options

**Horizontal** and **Vertical** extending tell Omnis to let a multiple-line field expand to the size of the data to display. The field must be at least two lines deep.

> **Note:** Include a Positioning section between extending fields to ensure they do not overwrite one another. Also, Omnis places the objects on the report in order by their coordinates. If two objects overlap (background or foreground), Omnis overlays the one closer to the top left-hand corner. Be careful to arrange your objects to get the positioning effect you want based on this positioning logic.

## Extra Spacing Points

Sets spacing between lines in points (1/72 inch).

## Horizontal Sliding

Allows the field to slide sideways if there is no data to the left of it, letting you build reports with different columns in the same location for different rows.

> **Important:** If you want a given field to slide, you need to mark all the fields to its left as sliding. When all the fields are empty, they all slide and disappear.

# Picture Field Movement Limitations

Picture fields have the following movement limitations:
- No ability to **Float**
- No **Horizontal sliding**
- No **Horizontal extending**

However, they do have an additional **Position and size** field (as does a data field):

## Line Offset

The distance from the line.