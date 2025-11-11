# Client/Server Issues

## Variable Scope Best Practices

Since you can combine third-party libraries, you can't guarantee the state of the Omnis global variables at any point, making your programming job a lot more difficult. As the design guidelines point out in Chapter 2, you should avoid the use of Omnis global variables as much as possible.

**Use hash variables only for inter-library communication.**

Use format or library variables and set the **Do not clear when closed** option when you need the window to remember its context. This makes the data in those variables static between instances of the window.

## Data Dictionary Conflicts

Chapter 6 suggested that you use file formats to represent the application data dictionary. But file formats are objects in libraries, not applications. This raises some issues about how to coordinate the use of file formats between multiple libraries.

You should treat file formats like any Omnis object shared between libraries. Define the object in one library and refer to it from others. Treat the application data model as a whole and the application views as modular representations of the application data dictionary tables. Try to avoid situations where you are duplicating file formats, since they will always tend to get out of synchronization.

## Sessions and Cursors in Multiple Libraries

If you use SQL in separate libraries, you should be careful to use the session-related and cursor-related commands with a database server that adequately supports the transaction model that you are using.