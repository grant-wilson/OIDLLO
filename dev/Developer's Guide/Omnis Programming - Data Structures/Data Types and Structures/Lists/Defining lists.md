# Defining Lists

To create and build lists:

1. Declare a field or variable with the list data type
2. Make this field or variable the current list with the `Set current list` command
3. Define the field names or variables to use as the columns in the list with the `Define list` command
4. Build the list

> **Note:** There are eight built-in list hash variables, `#L1`...`#L8`. You need not declare these variables before you use them. See the Omnis Reference manual.

## Considerations for Using Lists

Because lists are complex data structures requiring building, and hence programming, you need to ask some questions before using lists in your programs:

- How long will it take to build the list with live data?
- In a multiuser system, how often should the library rebuild the list to reflect changes made by other users?
- How much memory is available to build the lists? As the amount of data grows, will the list continue to fit into memory and will the list-building time be acceptable?