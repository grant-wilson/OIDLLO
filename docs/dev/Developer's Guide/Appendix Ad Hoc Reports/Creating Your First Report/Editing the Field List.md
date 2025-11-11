# Report Text Expressions and Field Management

## Using Square Bracket Notation

The square bracket notation causes the text within the brackets to be evaluated. For example:

```omnis
[AHF_NAME] as at [jst(#D,'dtc')]
```

- `[AHF_NAME]` returns the name of the report
- The second square bracket expression evaluates today's date
- The date is converted to a display format using the conversion string given in the second `jst()` parameter

## Subtotals Section

In the Subtotals section, you will find the text string:

```omnis
Subtotals for [nam(#SUBFLD)] equal to [#SUBFLD]
```

- `#SUBFLD` is a system variable that refers to the field that causes the subtotal section to be printed
- The `nam()` function returns the name of the subtotal field as a string
- `[#SUBFLD]` returns its value

## Adding Graphics to Reports

To improve the look of your report, you might like to add a company logo or some line art to the heading. Logos drawn in graphics programs can be pasted from the clipboard using the **Paste** menu item in the **Edit** menu.

## Editing the Field List

You can insert and delete fields from the Field list using the **Edit** menu items **Copy**, **Cut**, **Paste**, and **Clear**. 

### Inserting Fields

To insert a field in the list:
1. Click between two lines where the broken line indicates the insertion point
2. Notice how the cursor changes as you position it between two lines
3. Insert copies of existing fields, or use the **Add Fields** item in the **Field** menu to select new files and fields

### Double-Click Actions

- **Double-clicking on a blank line** opens the Add fields dialog
- **Double-clicking on an existing field line** allows you to change the field for that line
- **Double-clicking between two field lines** inserts a new blank field between the two and displays the Add fields dialog

> **Note:** If you insert more than one copy of a particular field in the list, it will appear only once in the report layout and be printed once.

## Changing the Report Template

You can change the report layout using one of the templates by selecting the **Change Template** option in the **Reports** menu. When you do this, you lose any modifications you have made to the previous report layout.