# Standard Menus and Library States

A standard menu is a menu placed on the menu bar when the last extension library has finished loading. If the extension libraries install menus, Omnis sees these new menus as standard. In the same way, an extension library can change the About Omnis procedure and this becomes the standard About Omnis menu option.

Omnis remains in the closed-library state and any menus remain disabled until you open a non-extension library. In the closed-library state, the Design menu is not available and certain procedure commands such as debugger commands do not function. If a procedure running during this state opens a library, Omnis treats this as a non-extension library and moves into the open-library state.

## Opening Libraries

You can open libraries through the Format Browser using the Open Library pushbutton on the Format Browser tool bar. You can also open libraries using the **File >> Open Library** menu item. See *Developing Client/Server Applications in Omnis*.

You can also affect libraries with several procedure commands:

- `Open library`
- `Prompt for library`
- `Create library`
- `Close library`
- `Set design library`