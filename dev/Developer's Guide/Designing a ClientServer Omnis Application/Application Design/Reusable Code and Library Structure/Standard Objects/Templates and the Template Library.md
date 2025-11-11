# File Format Organization

A common set of file formats will serve to centralize your data definition for the application, and you can export the file formats to other applications that share data from the same view of the database.

## Scope of File Formats

Using memory-only file formats (see Memory-Only File Formats), you can make a file format global to the whole application. Otherwise, the file format has library scope. Most of your file formats should be library scope to uncouple them from other libraries, reducing the risk of values changing unexpectedly because of programming in another library.

## Using File Formats as Global Variable Repositories

You can also use memory-only file formats as repositories of global variables, grouping the variables for easy understanding and maintenance. Some examples:

- **`F_Library`** - all the global variables for a single library
- **`F_Common`** - all the global variables reused among different libraries in the same application
- **`F_Universal`** - all the global variables available to every application you program
- **`F_Lists`** - all the global list variables

# Templates and the Template Library

You can provide a common starting point for all developers within your organization by providing a template library, an Omnis library containing a set of reusable formats. You might include in such a library:

- Cross-platform window font table
- Cross-platform report font table
- Cross-platform color table
- Default window positions for different platforms and monitors
- Window templates, including basic data entry, basic pop-up lists, and palette windows
- Standard buttons, icons, graphics, and other window details, usually stored in a special window object
- Any universal or common menus, windows, or file formats