# Find and Replace Facilities

The **Find And Replace** item in the Design menu provides comprehensive search and replace facilities that you can use to make changes or search for commands or strings within the current format object or within all the format objects in the library. When you select this option in the Design menu, Omnis displays the Find and Replace dialog box.

## Selecting Formats to Search

First, you must decide whether to search the current format (the default), all formats in the library, or a select few. When you click it, the long shadowed button at the lower right displays a popup menu with this choice. The last option on the popup menu is the **Select Formats** option that displays a list of all the format names, letting you select the formats to search.

The format list is a multiple-select list; you must Ctrl/Cmnd-click on the required items or drag the mouse down the list to select formats.

The search searches the field names first, followed by the procedures.

## Search Categories

Each command line consists of distinct elements: the command name itself, parameters such as field names and format names, and literals such as string values and calculations. When searching or replacing, you must first decide what category you want to search for.

You can replace only field names, format names, and literals. As a special case, you cannot use replace to replace field names in file formats to avoid the ambiguities caused by the tokenization of field names (see the section on tokenization in Library Tools).

### Example: Replacing Format Names

For example, to change all mentions of window `WLIST` to `WLIST2`:

- Open the Find and Replace window
- Use the **Select Formats** option in the popup menu to select All Formats
- Enter the **Search for:** and **Replace with:** strings
- Deselect the check box for **Complete text**
- Select the **Format names** check box
- Click on the **Replace** button

As Omnis finds each reference to `WLIST`, it selects the procedure line and makes the change. Click on **Replace** to repeat the change or **Replace all** to change all occurrences of the search string.

Once you have completed the first find or replace, you can use the **Find Again** and **Replace again** options in the Design menu to repeat the last operation.

## Search Scope and Direction

Search and replace operations always apply to all parts of the selected formats unless you have a particular design window open. If you are modifying procedures for a window, then Omnis searches the procedures starting at the line following the current line; if you are using a window design screen, Omnis searches the field names. Searches start from the current line plus one or next field unless you select **Search from start**. **Search backwards** reverses the direction of the search and, when used with the **Search from start** option, initiates the search from the end.

> **Note:** Holding down the Shift key when clicking on the **Replace** or **Find** pushbuttons, or selecting **Find Again** or **Replace Again** from the menu, temporarily reverses the direction of the search.

After each find or replace operation, you can repeat the last action by selecting the **Find again** or **Replace again** option in the Find And Replace menu item of the Design menu. After a Find operation, the **Replace Again** option replaces the item selected by the preceding Find.

## Search Options

### Field Names

You can search for and replace field names using the **Field Names** option, but if the field name is a quoted literal in a `fld()`, `eval()`, or `evalf()` function, Omnis ignores the field name and the procedure will not work after the replace. You should therefore always search the literals for any uses of old field names. For example, given `Fld(#S1)` with `#S1` equal to `'row 7'`, a search with the **Field names** option will find `#S1` but not `'row 7'`, whereas a search with the **literals** option will find `'row 7'` but not `#S1`.

> **Note:** Omnis will not find field names from file formats in a different library. You can use the **Complete Text** option (see below) to find the entire command with the external field names, but not to replace them.

### Format Names

The **Format names** option only tests format names against the search string. Omnis only recognizes format names that appear in the usual place in the commands that specify a format name or names.

### Literals

The **Literals** option tells Omnis to test only the text that appears in literals against the search string. Literals include background text in windows and reports, quoted items, and numeric constants in calculations.

### Procedure Commands

The **Procedure commands** option only allows searches for a given command. Omnis ignores parameters, square brackets, and so on.

### Complete Text

The **Complete Text** option lets you search for a whole command line, complete with parameters.

## Additional Options

### Ignore Case

The **Ignore case** check box ignores case when performing the find. Omnis always ignores case for **Field names** and **Procedure commands** searches. **Ignore case** has no effect on replace operations; the case of the replace string is left as specified, except for field name replacements, where the replace string is always converted to upper case.

### Allow Wildcards

The **Allow Wildcards** option allows `*` to be included in the search string to match zero or more characters and `%` to match a single character. For example:

**Search for:** `WIN%`

finds `WIN2`, `WINP`, etc.

**Search for:** `WIN*`

finds `WINDOW`, `WIN2`, `WIN`

If there are matching wildcards in the replace string, then the characters represented by the `*` or `%` appear in the replaced string at the position of the wildcard. Thus:

**Search for:** `WIN%` **Replace with:** `WIN%TEST`

changes `WIN4` to `WIN4TEST` and `WIN5` to `WIN5TEST`

**Search for:** `WIN*` **Replace with:** `DIN*TEST`

changes `WIN40` to `DIN40TEST` and `WINNER` to `DINNERTEST`

If the position and order of the wildcards in the find and replace strings do not correspond exactly, then the representation is ambiguous and not capable of describing every situation; the algorithm attempts to match positions of `*`s in the two strings. An example of an ambiguous string for the second search above is `WINWIN40`. The two possible replacements for the string depend on which part is the wildcard:

For `WIN*` (where `*=WIN40`)

`DINWIN40TEST`

For `WINWIN*` (where `*=40`)

`WINDIN40TEST`

## Operation Log

When you carry out a find or replace operation, Omnis keeps a log for each successful match and replace. When you use a **Find All** or **Replace All** with multiple formats, the operation continues until Omnis has searched all the formats, then Omnis displays the log in the window. You can open the window at any time with the **Open log** button. Each line that has been matched or replaced is entered in the log and replaced lines have an 'R' in the margin.

If you double-click on a log line, Omnis opens the design window at that item. You can clear the log by clicking on **Clear**. The log has a maximum number of lines, and if at the start of an operation the log exceeds this limit, Omnis removes lines from the top of the log. **Find all** and **Replace all** operations never remove log lines, so occasionally the log may become quite long.

## Canceling Operations

You can cancel all Find and Replace operations by pressing the Ctrl-Break/Cmnd-. key combination.