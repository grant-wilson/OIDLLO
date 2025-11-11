# Help Options

This menu item opens the Help Options dialog. You can enable the help bar with the **Help bar on** toggle switch, and you can display the internal context codes that Omnis uses with context-sensitive help with the **Show help codes** toggle switch.

# Change Font Tables

Each Omnis library file contains formats that hold font tables for windows and reports. Each platform has two formats: for Windows, `#WIWFONTS` and `#WIRFONTS`, and for the Macintosh, `#MAWFONTS` and `#MARFONTS`.

Each font table holds lists of names and other information for up to sixteen fonts that Omnis windows and reports use.

Use the **Change font table** menu item to add fonts to the font table or to replace existing fonts through the Change Font Table dialog box. You first select one of the radio buttons, **Window Font Table** or **Report Font Table**, for the appropriate table.

The list on the left displays the different fonts currently available. The table below it displays up to sixteen of the fonts in the available font list. If you select the first blank line in the table, then click on the font in the font list, Omnis adds the font to the installed fonts. If you select a font, you can update the installed fonts; the new font replaces the selected one. You then enter the font names for the other platform in the right hand side of the table; if you enter incorrect names, the other platform ignores them.

You can manage the installed fonts list with a popup menu you can open by clicking with the right mouse button (Windows or OS/2) or Option-clicking (Macintosh) in the number column on the left side of the table.

> **Warning:** If the font names don't match up with actual fonts on the system, the results can be unpredictable.

See **Fonts and the Font Table** for some recommendations for using fonts in cross-platform applications.

## Cross-Platform Font Mapping

On Windows, Blyth makes available some special fonts that emulate Macintosh fonts:

| Macintosh | Windows |
|-----------|---------|
| Chicago | Omnis System |
| Geneva | Omnis Sans Serif |
| Monaco | Omnis Monospace |
| Password | Omnis Password |

Use the Fonts control panel item to install these fonts in the normal way, then put them opposite their Macintosh cousins in your font table for each library. See your Windows and OS/2 documentation for details about fonts.