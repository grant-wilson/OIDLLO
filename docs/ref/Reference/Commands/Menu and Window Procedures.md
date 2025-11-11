# Menu and Window Procedures

Omnis procedures are composed of one or more commands and their parameters. The size and complexity of a procedure depends on the task you wish to perform.

## Procedure Types

Procedures in Omnis are defined in two ways:

1. **Menu Procedures** - Defined as part of a menu format
2. **Window Procedures** - Associated with fields on a window

### Menu Procedures

Each menu format can have up to 501 procedures. Up to the first twenty procedures can be selected as menu options on the installed menu. Menu procedures are best suited for creating menu options that open and close windows, print reports, and perform similar actions.

### Window Procedures

A window format allows up to 501 procedures: one for each window field and one initialization procedure. The initialization procedure runs when the window first opens.

Procedures associated with window fields are executed automatically as fields are entered into or clicked on. Window procedures can monitor user actions and modify the default behavior.

## Procedure Editor

Window and menu procedures are entered using the procedure editor, which supports both "point and click" mode and "freetype entry" mode. The procedure editor is discussed in chapter 10 of the Omnis Developer's Guide.