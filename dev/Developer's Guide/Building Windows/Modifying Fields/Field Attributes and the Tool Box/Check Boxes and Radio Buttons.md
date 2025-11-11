# Check Boxes and Radio Buttons

Check boxes and radio buttons are iconic fields that give you toggle choices or multiple, mutually exclusive choices, respectively. You use these controls as opposed to the various kinds of list when you want to see all the choices on the window at all times.

## Behavior

Checking the check box toggles the value. Selecting one of several radio buttons associated with the same data field sets the value to the one associated with that button and deselects any other buttons associated with that data field.

You must number radio buttons consecutively. Both field types have a detail object name and a data field name.

## Data Field Requirements

The field you associate with the check box should be a number or Boolean field. The field you associate with radio buttons should be numeric.

- Setting the check box **on** sets the value of the field to `1`
- Setting the check box **off** sets the value to `0`
- Clicking a radio button sets the value of the field to `0` for the first button, `1` for the second button, `2` for the third button, and so on

## Text Display

You enter the text to display to the right of the check box or radio button in the **Text** field.

## Attributes

Check boxes and radio buttons have the single additional attribute **Do not gray** (see the entry field section above for **Tab Order**, **Invisible**, **Local**, **Active**, and **Enabled**). This attribute, when set, tells Omnis not to gray an inactive field (that is, a field the user can't enter).

## Events

Omnis calls the field procedure for check boxes and radio buttons when you click on the field.