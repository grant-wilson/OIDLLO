Colors

You can change the color of an object or one of the colors in the library color table #COLORMAP using the
rgb() function and the appropriate RGB color number.

rgb()

rgb(red,green,blue[,index])
The rgb() function changes the foreground or background color ($textcolor or $bordercolor) of an
object or one of the colors in the library color table #COLORMAP. The first three arguments red,
green, blue correspond to the RGB value of the desired color. For example, yellow has an RGB
value of 255,255,0. Each argument must be in the range 0–255.
Calculate $cwind.$objs.1000.$forecolor as rgb(255,0,0)
; changes the object foreground color to red
Calculate $clib.$prefs.$colormap.1.$colorlookup as rgb(0,0,255)
; changes the first color in #COLORMAP to blue

The rgb() function can be used to query the default color table to get an exact reference to a color.
To do this a “1” is added as the fourth argument whereupon it returns the index number of the
specified color from the built-in Omnis color table. This ignores the number in the library color
table which may have been changed.
Calculate $clib.$prefs.$colormap.1.$colorlookup as rgb(255,0,0,1)
; would search for a full red color in the built in
; color map and return the index number

