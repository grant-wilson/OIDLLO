# Variables in Omnis

You can use variables in a procedure to control the response of Omnis to some action, such as the `#LM` variable for controlling the length of lists. This example sets a field in the CRB equal to the system date:

```omnis
Calculate DATE as #D
```

## Library Variables

The `Library variable` command takes a variable name and a data type.

```omnis
Library variable LNAME (Character)
```

Omnis creates the variable in the `#LVARS` table for the library file when you create it in a procedure. It will then appear in the Field names window (F9/Cmnd-9) under the Library vars item. Omnis initializes the variable when you open the library. You can refer to the variable from any procedure in the library.

Closing the library is the only way to remove the variable from memory.

## Format Variables

The `Format variable` command takes a variable name and a data type and creates a variable scoped to the window or menu object. Omnis creates the variable when you define it and initializes the variable when you use the format (window or menu) for the first time. Any procedure in the window or menu can refer to the format variable.

```omnis
Format variable FNUM (Number 2 dp)
```

There are two ways to remove format variables from memory:
- Closing the library file