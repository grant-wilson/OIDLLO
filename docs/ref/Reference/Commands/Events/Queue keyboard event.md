# Queue keyboard event

This command queues a "keyboard" event, simulating keyboard entry by the user from within your procedures.

**Platform:** All

**Parameters:** Key sequence (can be a calculation)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue keyboard event {key-sequence}
```

## Specifying Key Sequences

When using the `Queue keyboard event` command, the key sequence can be entered in several ways:

### 1. Recording a key sequence
You can use the Start Recording and Stop Recording buttons to specify the keys to be generated. During the recording, all key events are echoed to the Key sequence parameter field, and are not acted on by Omnis in any other way (for example, pressing Ctrl/Cmnd-Q will NOT suddenly quit Omnis). Click events, however, behave normally so you can click on Stop recording button.

### 2. Entering into the text field
You can enter the text representation manually to generate the keys. Syntax checking is done at design time. When recording is off, the Key sequence parameter can be edited manually. This allows you to delete key combinations, or enter key sequences by hand. Since spaces are used to automatically separate key presses, the special key name `SPACE` will have to be manually entered to generate a "space key" event.

### 3. Specifying a calculation
You can enter a calculation like concatenating text fields, which will contain the text representation of the keys to be generated. Syntax checking is done at runtime. Incorrect key sequence syntax will result in a runtime error. When a calculation is used, the general calculation syntax applies, which is checked at design time.

## Key Names

Special keys or key combinations are represented using the names of the keys. When a given key combination is run on another platform, a conversion is carried out internally so that, for example, `alt-c` under Windows becomes `opt-c` on the Macintosh.

**Windows**

Modifier Key names: `shift-`, `alt-`, `ctrl-`

Special Key names: `Space`, `Up`, `Down`, `Left`, `Right`, `PgUp`, `PgDn`, `PgLeft`, `PgRight`, `Home`, `End`, `Tab`, `Return`, `Enter`, `Bkspc`, `Clear`, `Cancel`, `Minus`, `Move`, `Del`, `Ins`, `Exit`

**Macintosh**

Modifier Key names: `shift-`, `opt-`, `com-`

Special Key names: `Space`, `Up`, `Down`, `Left`, `Right`, `PgUp`, `PgDn`, `PgLeft`, `PgRight`, `Home`, `End`, `Tab`, `Return`, `Enter`, `Bkspc`, `Clear`, `Cancel`, `Minus`, `Move`, `Del`

## Set Current Field

If queued key events are intended for an edit field or a list, then it is advisable to queue a "set current field" event before generating the key events. On the other hand, general key events, for example, menu accelerators or shortcut keys, do not require a specific current field.

## Key Event Restrictions in Windows

In Windows, you can use `alt-<key>` sequences to select menu options from the menu bar. Since the menu bar is handled by Windows, and `Queue keyboard event` generates internal Omnis events, queuing `alt-<key>` events will NOT drive the menu bar. Thus, for example, queuing `alt-f` will not drop the File menu.

As a consequence of the above restriction, no `#KEYPRESS` events will be generated for queued `alt-<letter>` sequences either.

A second situation where no `#KEYPRESS` is generated is when you queue `alt-control-<letter>` events. These key combinations are normally used to produce accented characters, and this facility exists only in some but not all keyboards. Since Windows does not generate character messages, these events do not generate `#KEYPRESS`.

**Warning:** When queueing events on pushbuttons a danger of recursion can occur in Windows, but also on the Macintosh if buttons have been given the Windows behavior, that is, they get the focus. Normally, when the focus is on a pushbutton, the pushbutton can be activated by pressing the space bar. If that pushbutton receives a `#CLICK` message and has a queued space key event WITHOUT a set current field, then the space key event will be sent back to the pushbutton, thereby generating another `#CLICK`, which again activates the space key event. A recursion occurs and exhibits an apparent crash.

## Key Event Restrictions on the Macintosh

On the Macintosh, `opt-<letter>` is used to generate extended characters. When queued key events include such `opt-<letter>` sequences, then no `#KEYPRESS` is generated.

## Examples

**1. Pushbutton proc on window**
```omnis
If #CLICK
    Open window ADDRESS
    Queue keyboard event {Y o u r N a m e}
End If
```

**2. Paste pushbutton**
```omnis
If #CLICK
    Queue keyboard event {com-v}
    ; does a paste operation
End If
```