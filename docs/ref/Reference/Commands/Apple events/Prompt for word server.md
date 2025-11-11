# Prompt for word server

Prompts the end-user to specify an application for text checking using the standard dialogs offered by the Apple interface. Apple Word Servers are available for both spelling and grammar.

**Platform:** macOS

**Parameters:** 
- `word-server-tag` (optional) - A tag name to identify and reference the word server

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prompt for word server {word-server-tag}
```

## Description

This command prompts the end-user to specify an application for text checking using the standard dialogs offered by the Apple interface. Apple Word Servers are available for both spelling and grammar.

Once chosen, Omnis will remember the checker, using an alias record in the Omnis Preferences file, and the checker need not be re-selected each time the Library is opened. Since only one word server can be open at a time, prompting for a new word server replaces the original, which must then be recalled with the `Prompt for word server` command, if required.

By giving the command a tag parameter (for example, `Prompt for word server {NetSpeller}`), the tag name can be used to quit the word server. This may be useful if memory is running short.

## Examples

**Example 1: Using a tagged word server**

```omnis
; example 1
Prompt for word server {NetSpeller}
If flag true
   OK message {Speller found, tagged 'NetSpeller'}
   ; NetSpeller is added to the Application Menu
Else
   OK message {Your speller is not available}
   Quit procedure
End If
; following line could be under a radio button
; Send Core event {Quit Application ('NetSpeller')}
```

NetSpeller remains available until the Quit event, or until an alternative word server is prompted for.

**Example 2: Checking a field with a pushbutton**

The following example can be used behind a pushbutton to check a particular field.

```omnis
; example 2
If #CLICK
   Prompt for word server
   ; opens a dialog box
   Send Word Services event {Check field text('#S1')}
   ; checks the text in #S1 using the
   ; checker prompted for
End If
```

**Example 3: Automatic field checking on exit**

```omnis
; example 3
If #AFTER & not(#CANCEL)
   ; Automatically checks a field when leaving it
   ; after data entry unless 'Cancel' is clicked
   Send Word Services event {CHECK FIELD TEXT ('#EFLD')}
End If
```