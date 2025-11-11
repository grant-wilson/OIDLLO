# Font External Functions

These external functions are available for the Windows version only. They allow you to determine which fonts are installed in your Windows system and measure the dimensions of text objects rendered with specific font properties.

The functions in this category are:
- `FontList()` - retrieves a list of installed fonts
- `TextSize()` - calculates the pixel dimensions of rendered text
- `IsFontInstalled()` - checks if a specific font is fully installed

---

## FontList()

**Syntax:**
```omnis
FontList(listname)
```

Returns a list of fonts currently installed in your Omnis system. The `listname` parameter is any Omnis list field or variable. 

The function returns `0` if no fonts are found or an error occurs, otherwise it returns `1` indicating the list was successfully built.

Before calling this function, the Omnis list field or variable must first be set as the current list and then defined with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| Column 1 | String variable | Holds the name of the font |
| Column 2 | Numeric variable | Holds a value (0-7) indicating the type of font |
| Column 3 | String variable | Holds a descriptive name for the value in Column 2 (combination of "Raster", "Vector", "Truetype" with "Fixed" or "Proportional") |

**Note:** Columns 2 and 3 need not be defined, but they can only be omitted from the end of the list.

**Example:**
```omnis
Set current list (#L1)
Define list (FONT_NAME,FONT_TYPE,FONT_DESCRIPTION)
If FontList(#L1) <> 0
    Redraw lists
End If
```

---

## TextSize()

**Syntax:**
```omnis
TextSize(string,fontname,pointsize,style,width,depth)
```

Returns the width and depth (in pixels) of the specified text when rendered with the given font properties.

**Parameters:**
- `string` - The text to measure; can be a literal string or character field variable (maximum length 255)
- `fontname` - The face name of the font
- `pointsize` - The point size of the font
- `style` - An integer representing the font style:
  - `0` = Normal
  - `1` = Bold
  - `2` = Italic
  - `4` = Underline
  - Styles can be combined by adding values (e.g., `6` = Italic + Underline)
- `width` - An integer field variable to receive the returned width in pixels
- `depth` - An integer field variable to receive the returned depth in pixels

The function returns `0` if the font does not exist or an error occurs, otherwise it returns `1` indicating the measurement was successful.

**Example:**
```omnis
Format Variable T_WIDTH (Integer)
Format Variable T_DEPTH (Integer)
Format Variable MY_TEXT (Character)
...
Calculate STYLE as 6  ;; Italic Underline
Calculate FONT_NAME as "Arial"
Calculate FONT_SIZE as 16
If TextSize(MY_TEXT,FONT_NAME,FONT_SIZE,STYLE,T_WIDTH,T_DEPTH)<>0
    ; adjust something depending on T_WIDTH or T_DEPTH
Else
    ; Font didn't exist
End If
```

---

## IsFontInstalled()

**Syntax:**
```omnis
IsFontInstalled(fontname)
```

Returns a boolean value indicating whether the named font has been fully installed into Windows. The `fontname` argument can be a string literal, character field, or variable.

The function returns `0` (false) if the font is not installed, or `1` (true) if it is installed.

**Example:**
```omnis
If IsFontInstalled('MyFont') = 0
    Ok message {Cannot run shell without 'MyFont'}
End If
```