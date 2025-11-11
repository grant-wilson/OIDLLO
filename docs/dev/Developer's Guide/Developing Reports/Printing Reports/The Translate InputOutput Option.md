# Report Parameters and Settings

## Setting Report Parameters

You can set any or all of the parameters you saw above in the Parameters dialog box, accessible through the **Modify >> Parameters** menu item. The following commands correspond to the options in that dialog:

- Set export format
- Set label width
- Set left margin
- Set report main file
- Set bottom margin
- Set report main list
- Set top margin
- Set repeat factor
- Set lines per page
- Set page width
- Set record spacing
- Prompt for page setup
- Set labels across page

## The Translate Input/Output Option

The Windows environment uses the ANSI character set, not the DOS extended ASCII character set. The **Translate input/output** menu item in the Options dialog (**File >> Preferences >> Options**) tells Omnis to convert ASCII to ANSI (or vice versa) when importing and exporting data.

This option only has an effect if you are using ASCII/ANSI values greater than 127, since values below that are the same in the two character sets. When you print a report to File, Port, or Clipboard, Omnis translates between the two character sets.