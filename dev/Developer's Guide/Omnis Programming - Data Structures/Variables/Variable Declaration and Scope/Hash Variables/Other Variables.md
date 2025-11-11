# String Variables

The string variables `#S1`-`#S5` are variables of type character with no restrictions on width. To provide compatibility with Omnis 5 applications, lists you define with these string variables as the column definitions use fixed column widths:

| Variable | Normal limit (in lists only) | Fixed column width |
|----------|------------------------------|-------------------|
| `#S1` | 10M | 80 |
| `#S2` | 10M | 80 |
| `#S3` | 10M | 40 |
| `#S4` | 10M | 20 |
| `#S5` | 10M | 15 |

Thus a list defined as:

```omnis
Define list {#S1,#S2,#S5}
```

creates a list with three columns of widths 80, 80 and 15. You can force Omnis to ignore the above restrictions by using the **Store long data** option to `Define list` or by specifying the exact column length in the command.

# Other Variables

Omnis uses a number of variables to keep track of such things as the date `#D`, the time `#T`, the work station number `#MU`, and so on. Often these variables transmit messages, such as error codes, and hence are called message variables. Many are read-only, but you can use them in calculations; you can assign values to