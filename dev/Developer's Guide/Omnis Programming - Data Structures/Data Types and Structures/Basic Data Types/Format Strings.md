# Format Strings

Numeric, text, Boolean, and date fields all have display format strings that control how to display the value in window fields and reports. You associate these format strings with fields in the attribute tool box, which has a special category for display formats (see the section on fields in Building Windows). You can define the strings in the attribute box, or you can use a set of predefined strings available through various menu items on the **File >> Omnis Preferences** menu (see the section on options in Developing Client/Server Applications in Omnis).

The appropriate sections below deal with the format specifics; there are certain characteristics of format strings shared between all format strings.

## Common Format String Characteristics

- Each blank space displays exactly as you type it
- Each character in double quotes (such as `"Today is "`, for example) displays exactly as you enter it
- Each character preceded by a backslash displays exactly as you enter it, without needing to quote (`\X` displays as X; `\/` displays as /)
- A special format represents colors with constants: `[kBlue]` or just `[Blue]`
- The sequence `Pc`, where `c` is any character, pads out the difference between the data length and the length specified in the format with the character

Character and numeric fields can have sections divided by a semicolon (`;`) that contain separate formats for different display purposes.

> **Note:** You cannot use indirection by placing square bracket notation in format strings.