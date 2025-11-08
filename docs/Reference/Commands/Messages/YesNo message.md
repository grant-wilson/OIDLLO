Yes/No message

Platform:
Parameters:

All

Reversible:
¤ High position
¤ Large size
¤ Sound bell
Message (text)

NO

Flag affected:

YES

Syntax:

Yes/No message

[([High position][,Large size][,Sound bell])] {message}

This command displays a dialog box containing a specified message and provides a Yes and a No
pushbutton. It waits for the end-user to click one of the buttons before continuing. Procedure execution is
halted temporarily. The Yes button is the default button and can, therefore, be selected by pressing the
Return key.

A dialog box displaying a Yes/No message can be inserted at any appropriate point in a procedure. If the
end-user clicks the Yes button, the flag is set; otherwise, it is cleared.
Yes/No message (High position, Large size) {Are you sure you want to
increase [NAME]'s credit ?}
If flag true

Call procedure INV/45 {Increase credit}

End If

