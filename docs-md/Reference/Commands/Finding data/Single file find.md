Single file find

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

YES

Field name
Calculation
¤ Exact match

Syntax:

Single file find on field-name [(Exact match)] [{calculation}]

This command locates a record in a single file only. It is similar to the standard Find command. However, it
is not dependent on the main file, that is, the field used in Single file find does not have to belong to the
main file and it does not read in the connected records. A calculation can be specified for the Single file find
which determines the value used in the Find. The Exact match option with a blank calculation indicates
that the command is to be executed using the current value of the field, that is, the file is searched for a
record whose index value matches the current value of the specified field.

In multi-user systems, a Single file find while in Prepare for... mode causes additional semaphores to be set.
If the record is already locked, the user must wait for access to the record.
Wait for semaphores
Single file find on PRICE {PRICE <= COST*3}
If flag false

OK message {Can't find record}

End If

See Do not wait for semaphores.

