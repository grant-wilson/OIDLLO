```markdown
# Open Window

## Notation

```omnis
[$root.]$winds.WINDOWNAME.Attribute
```

## Description

An open window attribute represents the runtime instance of a window from your library. An open window displays the definition of the window in a window. The `$winds` group containing all the open windows is an attribute of `$root` and not the current library.

Changing an attribute of an open window does not change the window format stored in the library unless you issue the Store window command followed by the Save format command. Otherwise, you lose any changes when you close the window. The same applies to open window objects.

You can see but not change some attributes of an open window. For example, you cannot assign a vertical scroll bar to an open window; you can only test the `$vertscroll` attribute to see if the window has one.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | NO | Name of the object |
| `$format` | NO | Format containing the object (may be empty) |
| `$title` | YES | Window title |
| `$top` | YES | Position of the top edge of the window |
| `$left` | YES | Position of the lefthand edge of the window |
| `$height` | YES | Height of the window in pixels |
| `$width` | YES | Width of the window in pixels |
| `$style` | NO | Window style: kTitle, kDialog, kSimple, kNoframe, or kPalette |
| `$showtitle` | NO | Show window title option for palette and dialog windows |
| `$closebox` | NO | True if the window has a close box (Mac) or Control-menu box (Windows) |
| `$growbox` | NO | True if the window has a grow box (Mac) or grow border (Windows) |
| `$zoombox` | NO | True if the window has a zoom box (Mac) or maximize box (Windows) |
| `$minimizebox` | NO | True if the window has a minimize box |
| `$horzscroll` | NO | True if the window has a horizontal scroll bar |
| `$vertscroll` | NO | True if the window has a vertical scroll bar |
| `$backcolor` | YES | Background color of the window: number between 1 and 16 corresponding to the color table entry or one of the color constants |
| `$backpattern` | YES | Background pattern of the window |
| `$controlproc` | YES | Control procedure |
| `$objs` | NO | Group of objects for the window |
| `$bobjs` | NO | Group of background objects for window |
| `$formatdata` | NO | Binary representation of the data for the window |
| `$drop` | YES | Drop mode of the object, one of the following constants: kNoDrop, kDropEdit, kDropButton, kDropStdList, kDropPicture, kDropDroplists, kDropPopMenu, kDropComboBox, kDropTable, kDropAll |
| `$minimized` | YES | True if window has been minimized |
| `$hsplitbar` | YES | True if window has a horizontal splitbar |
| `$vsplitbar` | YES | True if window has a vertical splitbar |
| `$hscroll` | YES | Horizontal top-left coordinate of visible background of open window |
| `$vscroll` | YES | Vertical top-left coordinate of visible background of open window |
| `$startfield` | YES | First enterable field of the window |

## Adding Objects

You can add foreground and background objects using `$add(type,top,left,height,width,invisible,disabled)`, where type is one of the values of `$objtype`; the last two parameters are optional.

### Example

```omnis
Set reference REF to $libs.LIB1.$winds.MYWIND
Calculate REF2 as REF.$objs.$add(kPushbutton,10,40,20,100,kFalse,kFalse)
If not(REF2)
  Ok message {New object was not inserted}
End If
```
```