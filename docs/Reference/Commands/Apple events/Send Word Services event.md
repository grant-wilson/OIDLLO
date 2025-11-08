Send Word Services event

Platform: Mac only
Parameters:

Reversible:

NO

Flag affected:

NO

Word Services event message
Parameters list

Syntax:

Send Word Services event {event-message [('field-name')]}

Check field text

This command performs the specified Word Services event on the parameter, typically an Omnis field.
Together with Prompt for word server this event, allows spell checking, and other text services, to be carried
out on data entry text and text variables in Omnis fields. It uses the current word services application, spell
checker or grammar checker, for example. Once you have set up the word server, Omnis stores the path in
the preferences file and there is no need to prompt for the server each time Omnis is used.

See the following examples.

; example 1
If #CLICK

Prompt for word server
; opens a dialog box
Send Word Services event
{Check field text ('#S1')}
; checks the text in #S1

End If

; example 2
If #AFTER & not(#CANCEL)

Send Word Services event
{Check field text ('#EFLD')}

; automatically check the text in
; the current field

End If

