# Variable Declaration

```omnis
Calculate %N as 1200
```

This creates a numeric (floating point) variable called `%N`.

```omnis
Calculate %%S as 'Hello world'
```

This creates a string (variable length) variable called `%%S`.

See the Local variable command in the Omnis Reference manual.

## Initial Values

You can declare any library, local, or format variable with an initial value. The first time you use the variable, Omnis assigns the value. This means that you can set the initial value to be another variable and, regardless of the order of declaration, when you first use the variable, it gets the value in the other variable.

> **Note:** If you Clear format variables or some related command, Omnis will set the variable to the initial value the next time you use it and not to empty.

> **Warning:** Using two variables in initial values that depend on each other results in at least one of the variables evaluating to empty.

Parameters are somewhat complex when considering initial values. There are two kinds of parameter in this respect: