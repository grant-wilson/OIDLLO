# Open Window Detail

Each open window has a set of open window details. The open window detail object type is a special kind of type that mixes in to the various window detail types.

For example, in a window definition, an entry field's attributes come from the entry detail type (inheriting from the scrolling detail, window detail, format detail, and standard types). In an open window, the entry field becomes an open entry field by mixing in attributes from the open window detail. Those attributes, in addition to the ones from the regular detail classes, form the set of attributes associated with the detail in an open window.

As with the open window attributes, you must use the `Store window` command to save changes to these attributes or they will disappear when you close the window.

## Open Window Detail Attributes

The open window detail attributes include:

- `$active` - Whether the detail reacts to user actions
- `$contents` - The current contents
- `$enabled` - Whether the detail allows changes to the data
- `$firstsel`
- `$firstvis`
- `$hasfocus`
- `$lastsel`
- `$lastvis`
- `$listdropped`
- `$selected`

### Note on `$contents`

`$contents` contains the data formatted by a format string. Use the field name to get the unformatted value (e.g., `$winds.MY_WINDOW.$objs.MY_OBJ.$fieldname`, which dereferences to the unformatted value; or, if you know it, just the field name by itself).