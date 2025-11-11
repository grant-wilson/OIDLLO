# Procedures and Commands

Once you have a client structure in place, you then add procedures (small programs attached to windows and menus) to control the behavior of the application. Procedures connect the events and event handling to the application objects. Within procedures, you declare variable objects and use the Omnis programming language commands to manipulate the objects in response to events.

## Variables and Parameters

Besides the client objects, Omnis gives you a way to refer to objects: variables and parameters. A variable is a name to which you can associate a value of a certain type. You can declare variables as library variables, format variables, or local variables. A parameter is a local variable passed into the procedure from another procedure as an argument.

### Variable Operations

You can do several things to variables:

- Declare, initialize, and clear them
- Use them in expressions
- Calculate a value for them

### List Data Type Operations

The list data type has some special operations associated with it:

- Define or redefine a list or copy its definition from another list
- Clear a list
- Set the current list
- Build a list of list columns