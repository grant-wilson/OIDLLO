# Layout for Ease of Use and Portability

This section shows you how to lay out your windows to both promote ease of use and to make it easy to move your application between platforms.

## Fonts and the Font Table

In general, you should limit yourself to three fonts for an entire window: one for header and label information, one for data, and one for lists. The more fonts on a window, the more difficult it will be for a user to recognize patterns of information. You should generally choose fonts that will be familiar and clear for users. For example, you might choose the following three TrueType fonts:

- **Arial 9pt Bold** for headers and labels
- **Times New Roman 9pt** for data
- **Courier New 9pt** for lists

The one exception to a three-font standard would be Macintosh pushbuttons. The Apple Macintosh Human Interface Guidelines specifies the text in these buttons should always be Chicago 12 Roman.

### Cross-Platform Font Strategy

There are two ways to address fonts in a cross-platform library:

- Standardize your applications around fonts available on both systems, such as TrueType or Adobe Type Manager fonts
- Use the Blyth Software versions of the standard Macintosh fonts (`Omnis System`, `Omnis Monospace`, `Omnis Sans Serif`, and `Omnis Password` corresponding to Chicago, Monaco, Geneva, and Password, respectively) on the other platforms

Either way, you should set up your font table using the Change Font Table dialog, which you access through the **File >> Preferences >> Change Font Table** menu item. See the section on using this font table in *Developing Client/Server Applications in Omnis*.

### Font Table Reference

| Font Number | Windows | Macintosh |
|-------------|---------|-----------|
| 1 | Omnis Monospace | Monaco |
| 2 | Courier | Courier |
| 3 | Arial | Helv |
| 4 | Omnis Sans Serif | Geneva |
| 5 | Omnis System | Chicago |
| 6 | Times New Roman | Times |