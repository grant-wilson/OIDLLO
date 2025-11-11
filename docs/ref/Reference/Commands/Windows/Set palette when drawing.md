# Set palette when drawing

Controls the color drawing system used to display certain types of color bitmap.

**Platform:** All

**Parameters:** 
- `Color shared pictures` (optional) - When specified, applies the palette adjustment to shared pictures

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set palette when drawing [(Color shared pictures)]
```

When drawing pictures which contain more colors than can be accurately rendered by the display adaptor, you can adjust the system's palette of available colors to match the palette stored inside the picture data. This will affect all colors used on the screen, not just Omnis. This command allows you to selectively turn on this option for shared pictures.

## Examples

```omnis
Set palette when drawing (Color shared pictures)
Open window WPICTS
```

```omnis
Set palette when drawing
Open window WNOPICTS
```