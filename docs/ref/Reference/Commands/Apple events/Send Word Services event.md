# Send Word Services event

Sends a Word Services event to process text in Omnis fields using macOS text services such as spell checkers and grammar checkers.

**Platform:** macOS

**Parameters:** Word Services event message, Parameters list

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Send Word Services event {event-message [('field-name')]}
```

This command performs the specified Word Services event on the parameter, typically an Omnis field. Together with `Prompt for word server`, this command allows spell checking and other text services to be carried out on data entry text and text variables in Omnis fields. It uses the current word services application, such as a spell checker or grammar checker.

Once you have set up the word server, Omnis stores the path in the preferences file and there is no need to prompt for the server each time Omnis is used.

## Examples

```omnis
; example 1
If #CLICK
  Prompt for word server
  ; opens a dialog box
  Send Word Services event {Check field text ('#S1')}
  ; checks the text in #S1
End If
```

```omnis
; example 2
If #AFTER & not(#CANCEL)
  Send Word Services event {Check field text ('#EFLD')}
  ; automatically check the text in the current field
End If
```