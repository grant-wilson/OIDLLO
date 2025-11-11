# The Reports Menu

The Ad hoc Reports menu can be installed on the menu bar by selecting **File >> Menus >> Reports Menu**. Using procedures, you can treat the menu in the same way as any other standard Omnis menus.

The Reports menu can also be installed as a popup menu on a custom window.

## Menu Structure

The options in the Reports menu are divided into four groups:

- The first group of four commands all act on Ad hoc report files on the disk
- The next two groups refer to the current Ad hoc report window
- The fourth group expands to list all the open Ad hoc reports

## Menu Options

### New

Allows you to create a new Ad hoc report and opens the Report window.

You are presented with a list of templates on which to base the report.

At this stage you must choose either direct Omnis data access or SQL. The SQL radio button is available only if there is an open SQL session. The radio button activates a dropdown list of available SQL sessions. On selection of the required template, the blank Field list is displayed. The Select fields dialog also appears.

### Open

Opens the file selection dialog so that you can select an existing Ad hoc report.

### Print

Allows you to select an Ad hoc report from the disk and send it direct to the printer.

### Export

Allows you to select an Ad hoc report file from your disk, and then export it in one of the eight export formats.

You can export data to a file, port, clipboard or channel/edition.

### Close, Save, Revert to Saved

These options operate as you would expect. **Revert to Saved** simply reloads the report from disk.

If you attempt to close an Ad hoc report without saving, you will be asked if you want to save before closing.

### Change Template

Operates on the current Ad hoc report window to allow you to change the SQL session or alter the report layout for another stored in the template file.

### Parameters

Alters the margins and set up label reports.

### Page Setup

Displays the standard printer setup dialog.

## Open Reports List

In addition to the options described above, the Reports menu lists each open Ad hoc report. As each Ad hoc report file is loaded from disk, or created with the **New** option, the menu grows and the new file name is added.