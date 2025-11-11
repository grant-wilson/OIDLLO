# Text Field Placement

You can place text in arbitrary locations if you leave the Text field blank and use the tool palette text tool to put a text field onto the window instead. You can tie the two fields together as a group to have them move together as you edit the fields; see the Group item in the Modify menu above.

## Radio Button Considerations

Three-dimensional versions of radio buttons are slightly different than their two-dimensional cousins. If you have a mixture of three- and two-dimensional buttons referring to the same field, Omnis treats them as separate groups of buttons.

# Pushbuttons and Button Areas

A pushbutton is a control field that either corresponds to a standard Omnis event (`OK`, `Cancel`, `Next`, `Previous`, and so on, from the list on the right of the box) or to a User Defined command defined in the field procedure. When you click on the button, Omnis sets the appropriate message variables (`#CLICK` and `#CANCEL`, for example) and executes the field procedure for the button. Omnis will also briefly highlight the field to indicate that you have pressed the button.

Button areas are invisible pushbuttons (shown with a dotted border in design mode) that you can tell Omnis not to flash; this lets you use graphics for buttons but still get the button effect when you click on that area of the window.

## Button Attributes

The `Invisible`, `Active`, `Enabled`, and `Do Not Gray` attributes are as above; buttons have the following additional attributes:

- **Active during enter data** - keeps the button active during enter data mode

- **Active when no procedures are running** - keeps the button active while no procedures run; this is the default for Find, Next, and the other pushbuttons you typically use while not in Enter Data mode

- **Inactive if no current record** - makes the button inactive if there is no record for the file format in the current record buffer (not used in client/server applications)

- **Do not flash (button area only)** - tells Omnis not to highlight the button briefly when you click on it

### Important Notes

`OK` and `Cancel` buttons are always active during enter data mode. Pushing `OK` sets the flag to `TRUE`; pushing `Cancel` sets the flag to `FALSE`. In enter data mode, these buttons terminate enter data and either update the values or not, respectively, in the CRB.

The `Do Not Gray` attribute, when you specify it for a disabled field, leaves the field visible. In previous versions of Omnis, Omnis would make the field invisible. You may have to recode your application code to take this into account if you have used the invisibility for special effects in your application.

## Field Procedures

Omnis calls the field procedure for pushbuttons and button areas when you click on the button.

## Button Text Formatting

You enter the text to display centered inside the button in the Text field. You can use two slashes to insert a line return in the text, putting the text on more than one line. For example,

```omnis
//Text//
```

results in a square button with "Text" centered in the middle.

On Windows, you can use the `&` character before a letter to specify a key to use with Alt to push the button from the keyboard instead of with a mouse. For example, if you specify the text `&Cancel Tour`, you can push the button with the mouse or you can use the Alt-C key combination to push the button.