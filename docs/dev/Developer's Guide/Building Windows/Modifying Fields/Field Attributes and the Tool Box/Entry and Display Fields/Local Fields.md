# Bordered

Display a border around the field.

# Vertical scroll bar

Display a vertical scroll bar if the field is a multiple-line field.

# Horizontal scroll bar

Display a horizontal scroll bar if the field is a multiple-line field.

# Local Fields

A local field is a field that depends on the value of the prior field in the tab order. Omnis redraws these fields immediately after redrawing or changing the prior field. You usually use local fields to display data changed as a result of an entry in a preceding field. Omnis will not automatically execute the field procedure on recalculation. You can have more than one local field running in sequence after a non-local field.

**Note:** Using a local field after a list, you can set up a spreadsheet-like edit bar for a selected list line. When you select a line in a list, the local field changes to display that line; you can then edit the line and put the update into the list. This avoids having to copy the value back and forth from the CRB in your procedures to update the list.

**Note:** A calculated display field following a field you specify as part of the calculation should have the Local attribute to ensure up-to-date display of the display field value.

**Note:** A major use of this field in a non-client/server application is to display data from linked file formats read into the CRB using the Automatic find attribute. See the appendix on Omnis Data Files.