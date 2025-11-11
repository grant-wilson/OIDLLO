# Loop Structures

## The Repeat Loop

A Repeat loop lets you iterate until an expression becomes true. This construct lets you execute a block of code once, then iterate. You would use `Repeat` when you are looping in a situation that is true at least once.

For example, to fetch rows of data from a SQL server database, you should use `Repeat`, since you would always fetch at least once.

```omnis
Repeat
   Fetch next row
   If flag true
      ; process the row
   End if
Until flag false
```

This code fetches a row, tests the flag, processes, then iterates if the flag is true. The `Fetch next row` command executes at least once.

---

**Note:** This loop iterates while the exponent is still greater than 0, multiplying the base by itself and reducing the exponent. Sooner or later, the exponent will be 0 and the loop will end.