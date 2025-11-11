q Show like 1,123.4

displays thousands separator in numeric fields

q Lookup table

lets you translate short codes from the database into display values in the format
"Default/code1=value1/code2=value2/..."; for example, "Unknown/M=Male/F=Female"; the first value
is the default that will automatically print if the value from the server does not match any of the codes

Picture fields have only the Data Field Name, Calculated, Invisible, and No line if empty attributes, as
well as

q Do not scale

prevents Omnis from making the picture fit into the field area

Movement Attributes
Movement attributes let you control the movement and positioning of fields.

q Position and size

Checking the Floating box lets you position the field exactly rather than snapping to the nearest line;
you can position the field by entering the pixel position from the Left margin, the Line number, the
Width in pixels, and the Height in pixels

q Autosize options

Horizontal and Vertical extending tell Omnis to let a multiple-line field expand to the size of the data
to display; the field must be at least two lines deep

(cid:112)(cid:32) Include a Positioning section between extending fields to ensure they do not overwrite one
another.  Also, Omnis places the objects on the report in order by their coordinates.  If two
objects overlap (background or foreground), Omnis overlays the one closer to the top left-
hand corner.  Be careful to arrange your objects to get the positioning effect you want
based on this positioning logic.

q Extra spacing points

sets spacing between lines in points (1/72 inch)

q Horizontal sliding

allows the field to slide sideways if there is no data to the left of it, letting you build reports with
different columns in the same location for different rows

(cid:73)(cid:32) If you want a given field to slide, you need to mark all the fields to its left as sliding.

When all the fields are empty, they all slide and disappear.

Picture fields have no ability to Float, no Horizontal sliding, and no Horizontal extending.  They do have
an additional Position and size field (as does a data field):

q Line offset

the distance from the line

