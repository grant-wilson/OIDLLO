Generic DLL External commands

Register DLL
Call DLL
These commands give easy access to third party DLLs; they are available under Windows only. You can
enable a DLL with the Register DLL command specifying its name, procedure name and return data types.
Call DLL calls the "registered" DLL.

Register DLL

Platform: Win only
Parameters:

Reversible:

NO

Flag affected:

NO

Library name (of the DLL)
Procedure name
Type definition string

Syntax:

RegisterDLL (library-name,procedure-name,type-definition)

This command registers a DLL and its parameters. The library-name is a text string specifying the name of
the DLL that contains the procedure specified by procedure-name. The type-definition is a text string
specifying the data type of the return value and the data type of all arguments to the DLL. The first letter of
type-definition specifies the return value. The following table contains the codes to be used in type-
definition including a description of how the argument or return value is passed and a typical declaration for
the data type in the C programming language.

Code Description
A
B

Pass By
Value
Value

Reference
Reference
Reference

Logical
IEEE 8-byte floating
point
Null-terminated string
Pascal string
IEEE 8-byte floating
point
Unsigned 2-byte integer Value
Value
Signed 2-byte integer
Value
Signed 4 byte integer
Reference
Logical
Reference
Signed 2-byte integer
Signed 4-byte integer
Reference
void

C
D
E

H
I
J
L
M
N
V

C declaration
short int
double

char *
unsigned char *
double *

unsigned short int
short int
long int
short int *
short int *
long int *
void

All procedures in the DLL are called using the Pascal calling convention.

Call DLL

Platform: Win only
Parameters:

Reversible:

NO

Flag affected:

NO

Library name (the DLL)
Parameters list

Syntax:

CallDLL (library-name,procedure-name[,parameter1]...)

This command calls the registered DLL. The library-name the name of the DLL containing the procedure
specified by procedure-name. Field parameters can be added which are pushed onto the stack before the
DLL is called.

