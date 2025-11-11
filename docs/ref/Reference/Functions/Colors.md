# Colors

You can change the color of an object or modify colors in the library color table `#COLORMAP` using the `rgb()` function with the appropriate RGB color values.

## rgb()

**Syntax:**

```omnis
rgb(red, green, blue[, index])
```

The `rgb()` function changes the foreground or background color (`$textcolor` or `$bordercolor`) of an object, or modifies one of the colors in the library color table `#COLORMAP`. 

The first three argumentsâ€”`red`, `green`, and `blue`â€”correspond to the RGB value of the desired color. For example, yellow has an RGB value of 255, 255, 0. Each argument must be in the range 0â€“255.

**Examples:**

```omnis
Calculate $cwind.$objs.1000.$forecolor as rgb(255,0,0)
; changes the object foreground color to red

Calculate $clib.$prefs.$colormap.1.$colorlookup as rgb(0,0,255)
; changes the first color in #COLORMAP to blue
```

The `rgb()` function can also be used to query the default color table to get an exact reference to a color. To do this, add `-1` as the fourth argument, which returns the index number of the specified color from the built-in Omnis color table. This ignores the number in the library color table which may have been changed.

**Example:**

```omnis
Calculate $clib.$prefs.$colormap.1.$colorlookup as rgb(255,0,0,-1)
; searches for a full red color in the built-in color map and returns the index number
```