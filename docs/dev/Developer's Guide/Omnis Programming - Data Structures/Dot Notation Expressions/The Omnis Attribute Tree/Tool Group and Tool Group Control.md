# Tool Group Properties

The tool group properties include configuration for sorting and pagination:

- Whether to ignore case (`$upper`)
- Whether to start a new page when the sort field changes (`$newpage`)
- Whether to print subtotals when the sort field changes (`$subtotals`)

# Procedure

A procedure is an object containing a series of Omnis commands that you can execute. The procedure type lets you see various aspects of the procedure:

- The procedure commands in text form (`$proctext`)
- The local variables (`$lvars`) and their definitions (`$lvardefs`)

> **Note:** `$proctext` is empty for protected formats, and you cannot use `$assign`. Also, if you use `$proctext` to execute procedure code, you should make sure that all local variable declarations precede their use, since Omnis won't have tokenized the variables when you run the procedure text.

# Tool Group and Tool Group Control

A tool group is a named (`$groupname`) collection of tool group controls, each of which is an iconic button or dropdown list. See the section on tool bars in *Developing Client/Server Applications in Omnis* for details.

## Tool Group

The `$initialtoolbar` property specifies the tool bar into which Omnis initially installs the group. The `$allowdrag` option lets the user drag the group out of the tool bar into another tool bar or to become a floating group.

The `$controls` group contains the set of controls.

**Tool Group Properties:**
- `$allowdrag`
- `$controls`
- `$groupname`
- `$initialtoolbar`

## Tool Group Control

The tool group control has two subtypes: the button control and the dropdown list control.

The button control has an icon id corresponding to an icon in the OMNISPIC data file (`$iconid`). A dropdown list control is like a dropdown field, but you can put it into a group.

### Common Attributes

All tool group controls have a set of attributes derived from the options in the tool group dialog:

- The type of control (`$controltype`): spacer, drop list, command, toggle, group
- The control text, if any (`$controltext`)
- The procedure the control executes (`$controlcallproc`)
- Whether the control is disabled initially (`$controlinitdisable`)
- Whether the control is initially pressed or dropped down (`$controlinittrue`)

**Tool Group Control Properties:**
- `$controlcallproc`
- `$controlinitdisable`
- `$controlinitchoice`
- `$controlinittrue`
- `$controltext`
- `$controltype`

### Button Control

**Button Control Properties:**
- `$iconid`

### Dropdown List Control

The dropdown list control has some special attributes:

- The list the control displays (`$controllist`)
- The calculation behind the list (`$controllistcalc`)
- The width of the control (`$controlwidth`)

**Dropdown List Control Properties:**
- `$controllist`
- `$controllistcalc`
- `$controlwidth`

## Open Tool Group

As with window details, the attributes of an open tool group differ from those of the definition above. The `$allowdrag` and `$controls` attributes are the same, but there is no `$initialtoolbar` attribute, and the type has the following runtime attributes:

- Whether the group is visible (`$visible`)
- Whether the group is floating as opposed to locked into a tool bar (`$isfloating`)
- The owner tool bar (`$toolowner`): left, right, top, or bottom

**Open Tool Group Properties:**
- `$allowdrag`
- `$controls`
- `$isfloating`
- `$toolowner`
- `$visible`

## Open Tool Group Control

The open tool group control also shares only some of the attributes of the tool group control: `$controltype`, `$controltext`, and `$controlcallproc`.

### Common Runtime Attributes

These control types have the following attributes in the open tool group control type:

- Whether the control is enabled (`$enabled`)
- Control position in the group (`$controlpos`)

**Open Tool Group Control Properties:**
- `$controlcallproc`
- `$controlpos`
- `$controltext`
- `$controltype`
- `$enabled`

### Open Button Control

The button control has the same attribute, `$iconid`, plus an attribute specifying whether the button is down (`$state`).

**Open Button Control Properties:**
- `$iconid`
- `$state`

### Open Dropdown List Control

For dropdown lists, the open tool group control contains the `$controllist` and `$controllistcalc` attributes (but not `$controlwidth`).

**Open Dropdown List Control Properties:**
- `$controllist`
- `$controllistcalc`