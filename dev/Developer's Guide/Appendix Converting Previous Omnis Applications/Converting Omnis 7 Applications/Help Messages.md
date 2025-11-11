# Compatibility Notes

## Date Formats

Version 2.0 had a cross-platform compatibility problem with the date formats table. To correct this in version 2.2, the size of this table changed. This means that to use user-defined date formats in version 2.0 applications which have been converted to 2.2 or later, you will need to reenter your formats using the change date formats dialog.

Another consequence of this change is that the date format table now converts correctly from version 1 application files.

## List Fields

List fields now get `#AFTER` events. This may cause compatibility problems with converted applications which do not have tests for `#CLICK` or `#DCLICK` commands, and you may need to enter these.

## Help Messages

Built-in status bar help messages, which are usually found at the beginning of procedures, may become embedded between `IF #CLICK...End If` statements. Omnis will thus not activate them. You must move these code segments back to the top of the procedures individually.