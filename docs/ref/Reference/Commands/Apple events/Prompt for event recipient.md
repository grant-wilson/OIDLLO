# Prompt for event recipient

This command prompts the user to select the name of an application which will become the destination of all subsequent events.

**Platform:** macOS

**Parameters:** Recipient tag name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```
Prompt for event recipient [{recipient-tag}]
```

## Description

The "recipient tag" is entered when prompting. Recipient tags may have a maximum of 31 characters to comply with the Macintosh Finder. Several recipients may be prompted for, each with a different tag, but only one can be used at a time. A complete list of current recipients is built with the `Build list of event recipients` command.

If no recipient tag is specified for the application, the tag will be supplied by Omnis. Its name will be capitalized and spaces removed. Once an event recipient has been tagged, the tag can be used as a parameter for the `Use event recipient` command without further prompting, thus allowing recipients to be changed easily.

## Examples

The following example is a pushbutton procedure which sets up two recipients:

```omnis
If #CLICK
  Ok message {Locate the Excel spreadsheet for me}
  Prompt for event recipient {Sheet}
  ; tagged as "Sheet"
  Ok message {Locate the remote database for me}
  Prompt for event recipient {Data}
  ; tag is set to "Data"
  Set current list #L1
  Build list of event recipients
  Redraw lists
  Set event recipient {[#L1(1,1)]}
  ; Uses the first recipient in list, that is, R1,C1
End If
```

## See also

- `Build list of event recipients`
- `Use event recipient`