# Generic DLL External Commands

Omnis Studio provides commands for interfacing with third-party Dynamic Link Libraries (DLLs) on Windows. The `Register DLL` command registers a DLL by specifying its name, procedure name, and return data types. The `Call DLL` command invokes the registered DLL procedure.

---

## Register DLL

Registers a DLL and defines its procedure signature for subsequent calls.

**Platform:** Windows only

**Parameters:**
- Library name (of the DLL)
- Procedure name
- Type definition string

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
RegisterDLL (library-name,procedure-name,type-definition)
```

### Description

This command registers a DLL and its parameters. The `library-name` is a text string specifying the name of the DLL that contains the procedure specified by `procedure-name`. The `type-definition` is a text string specifying the data type of the return value and the data type of all arguments to the DLL.

The first letter of `type-definition` specifies the return value. The following table contains the codes to be used in `type-definition`, including a description of how the argument or return value is passed and a typical declaration for the data type in the C programming language.

| Code | Description | Pass By | C Declaration |
|------|-------------|---------|---------------|
| A | Logical | Value | `short int` |
| B | IEEE 8-byte floating point | Value | `double` |
| C | Null-terminated string | Reference | `char *` |
| D | Pascal string | Reference | `unsigned char *` |
| E | IEEE 8-byte floating point | Reference | `double *` |
| H | Unsigned 2-byte integer | Value | `unsigned short int` |
| I | Signed 2-byte integer | Value | `short int` |
| J | Signed 4-byte integer | Value | `long int` |
| L | Logical | Reference | `short int *` |
| M | Signed 2-byte integer | Reference | `short int *` |
| N | Signed 4-byte integer | Reference | `long int *` |
| V | void | Reference | `void` |

All procedures in the DLL are called using the Pascal calling convention.

---

## Call DLL

Calls a previously registered DLL procedure.

**Platform:** Windows only

**Parameters:**
- Library name (the DLL)
- Procedure name
- Parameters list (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
CallDLL (library-name,procedure-name[,parameter1]...)
```

### Description

This command calls the registered DLL. The `library-name` is the name of the DLL containing the procedure specified by `procedure-name`. Field parameters can be added which are pushed onto the stack before the DLL is called.