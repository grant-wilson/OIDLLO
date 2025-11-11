# List Types in Omnis

The following table summarizes the various kinds of lists you can create in Omnis and their relevant features.

| List type | When created? | When removed? |
|-----------|---------------|---------------|
| `#L1`-`#L8` | On starting Omnis | On quitting Omnis |
| Library variable | On opening library | On closing library |
| Format variable | On opening format | On clearing format variables or closing library |
| Local variable | On running procedure | When procedure terminates |
| List field in file format | When defined in file format | When you update or delete the record or Next/Previous command |

> **Note:** If you are using Omnis data files with the list field in a file format, the data file can store the list permanently.

## Building Lists from Select Tables

The SQL `SELECT` statement creates a set of rows (the select table) that you can read one at a time into Omnis with the `Fetch row` command. In addition, there is a single command `Build list from select table` that transfers the data in the select table to the current list as one block of data.

See the data mapping section of Client/Server Programming for a complete description of building lists from select tables.

The hash variable `#LM` limits the number of list elements; you can use it to retrieve a subset of the select table instead of the entire table. See below.

> **Note:** `Build list from select table` does not support picture and binary fields. There is no way to map the columns on the server to the list fields other than in the order of the columns selected: the first column maps to the first field in the list, and so on.

> **Tip:** When loading large select tables into the Omnis list, you should avoid making the user wait for the whole set of rows to arrive before refreshing the screen to display the first fifty or so rows. You can, for example, pause after each batch of rows using the `#LM` variable that limits the size of the list and redraw the list field, as follows: