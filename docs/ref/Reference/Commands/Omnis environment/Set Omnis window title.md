# Set Omnis window title

Changes the title on the title bar of the application window.

**Platform:** Windows

**Parameters:**
- `window-title`: The new title for the Omnis application window (may contain square bracket notation)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set Omnis window title {window-title}
```

This command changes the title displayed on the title bar of the application window in the Windows environment. The window title parameter specifies the new title and may contain square bracket notation for dynamic values.

Unless reversed as part of a reversible block, the new title will remain in effect until Omnis is restarted.

**Example:**

```omnis
Begin reversible block
   Set Omnis window title {Contacts and Calls}
   ; applicable to Windows only
End reversible block
Install menu {MCalls}
```