# Conversion Caveats

This information relates to certain procedures and features that you may need to be aware of both before and after converting your applications.

## Converting an Omnis 5 Application

When you convert an Omnis 5 application file to an Omnis 7 version 2.2 or later library file, you should be aware of the following issues.

### Data Files

When you view an Omnis data file from the Data File utility, it returns the file size as `n/a`. There is nothing wrong—it's just an old data file type and needs to be converted to version 2.

### Reports

In Omnis 5, the report generator made changes to the Current Record Buffer and carried over calculations made to hash variables and fields in non-connected Files within a subtotal section into subsequent record sections.

Omnis 7 version 1.0 introduced a separate report buffer. When printing a subtotal, Omnis reversed all calculations made to fields and hash variables within that section when the section ended. This prevented developers from building customized totals based on values in the subtotal section.