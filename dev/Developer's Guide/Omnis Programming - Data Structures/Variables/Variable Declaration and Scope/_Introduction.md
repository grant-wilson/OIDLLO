# Variables

## Variable Declaration and Scope

As with any modern programming language, Omnis lets you restrict variables to a particular area of a program. The places from which you can refer to a particular variable comprise that variable's scope. By carefully declaring variables in the proper scopes, you limit the potential for arbitrary connections across the application and thus reduce the potential for error and the complexity of the program.

When two or more classes of variables use the same variable name, a reference to that variable may be ambiguous. It is possible, for example, to have local, format, and library variables called `NAME`. Using `NAME` will refer to the local variable if it exists for the current procedure. Similarly, if the ambiguity is between a format and library variable, the format variable takes precedence.

> **Note:** You can refer to any variable anywhere in Omnis through the dot notation by specifying the complete path to the variable. This is generally not a good idea, as it breaks encapsulation and makes the links between different parts of your program much more complicated, making maintenance and understanding harder.

### Variable Types and Scope

The following table lists the different kinds of Omnis variables and their scope. It also shows the commands that create them and the points where Omnis initializes them and destroys them. See the section above on Memory-Only File Formats; the sections below describe the other kinds of variable.

| Variable | Command | Initialized | Destroyed | Scope | C++ Equivalent |
|----------|---------|-------------|-----------|-------|----------------|
| hash | memory-only file format | on starting Omnis | on quitting Omnis | external | global |
| library | Library variable | on opening a library | on closing the library | library | global |
| format | Format variable | on opening a format object | on clearing format variables or closing a library | format | static |
| local | Local variable | on running procedure | on terminating a procedure | procedure | class or struct, static or external, automatic |