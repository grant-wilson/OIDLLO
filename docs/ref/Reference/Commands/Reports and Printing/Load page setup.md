# Load page setup

Loads the page setup from the current report format and makes it the current page setup.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Load page setup
```

## Description

This command loads the page setup from the current report format and makes it the current page setup.

Every report format has optionally a page setup stored with it, for use when the report is printed. There is a Page setup pushbutton on the Report parameters dialog which loads any existing page setup from that report format, opens the Page setup dialog, and if the dialog is closed with an OK, saves the changed page setup back into the report format.

The `Load page setup` command loads the stored page setup from the current report format and makes it the current page setup. The flag is set if there is a current report format and it contains a page setup. This command is reversible, that is, the previous page setup is restored after being reversed.

The data stored as the page setup is defined using the Page setup dialog and is platform-dependent. It does not contain the information set up with the Macintosh Job setup dialog, such as the number of copies. A report format which is used on more than one platform may contain more than one page setup, but Omnis always loads the appropriate version of the page setup information.

The stored page setup for a report format never becomes the current page setup unless a `Load page setup` command is issued.