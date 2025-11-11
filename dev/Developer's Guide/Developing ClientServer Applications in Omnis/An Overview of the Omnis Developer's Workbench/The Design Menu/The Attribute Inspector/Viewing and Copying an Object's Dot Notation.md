# Viewing and Copying an Object's Dot Notation

## Copying Dot Notation to the Clipboard

To copy an object's hierarchical dot notation representation into the clipboard:

1. Double-click on an object name in the Attribute Inspector so that it appears in the popup menu
2. Click on the **Clipboard** pushbutton

You can then paste the dot notation expression into a command in the procedure editor.

## Example: Resizing a Field Based on Contents

For example, suppose you are writing a procedure to resize the postal code field of the Customer Window of the Tours library, depending on its contents (zip vs. postal code). To do this, you need the Omnis dot notation for the field.

If you have the library and window open in run mode (not design mode):

1. Click on the **Inspect** pushbutton of the Attribute Inspector
2. Click in the `CU_POSTZIP` field of the window (the field, not the text object)

You will see the attribute values for the field in the Attribute Inspector and its object tree in the popup menu.

To copy the dot notation for the box to the Clipboard:

- Click on the **Clipboard** pushbutton of the Attribute Inspector

## Viewing Attribute Levels Using the Attribute Inspector

The following example shows how to view levels of attributes using the Attribute Inspector.

Another way to view the attributes of the Comments box is to view individual levels of its tree:

1. Return to the `$root` object (a parent of the box) by selecting it from the popup menu
2. Double-click on the `$winds` attribute to view the open windows group
3. Double-click on the `w_contact` window name, displaying the attribute values for the Contact Information window and making that object the current object
4. Double-click on the `$objs` attribute, scrolling down to it if necessary
5. Double-click on the `CO_COMMENT` attribute to make that the current object

If you look at the notation string attribute `$fullname`, you will see the sequence of objects that represents the path from `$root` to the `CO_COMMENT` field in dot notation form.