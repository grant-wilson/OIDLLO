# Lookups

Omnis provides a number of functions for selecting items from either a lookup file or list of values. These functions allow you to retrieve data from external data files, compare values, and select items from lists based on specified criteria.

Functions in this category: `lookup()` `max()` `min()` `pick()`

## lookup()

**Syntax:**
```omnis
lookup([refname,]searchvalue[,fieldnumber])
```

Returns a field value from another data file `refname` (opened as a lookup file) using a `searchvalue`. The `fieldnumber` argument specifies the particular field in the lookup file to be returned by the function. Each lookup file is opened using the Open lookup file command, at which time a reference label is assigned to that lookup.

If you omit the third argument, the value of the second field is returned by default. If one argument is given, the default lookup file is usedâ€”that is, the lookup file which was opened without a reference label, or the first lookup file opened if all have labels.

If no exact match is found, an empty value is returned. All field types can be returned, including pictures and long text.

**Example:**
```omnis
Open lookup file {City/Cities.df1/FCITY/1}
; Reference name is City, file format FCITY
; Uses first field in FCITY as the index
OK message {CNAME is [lookup('City','FOS',2)]}
```

## max()

**Syntax:**
```omnis
max(value1[,value2]...)
```

Returns the maximum value from a list of values. The values should all be numbers when numeric comparison is used or all strings when string comparison is used.

**Examples:**
```omnis
max(3,6,2,7)  ;; returns 7
max('dagger','dog','dig')  ;; returns 'dog'
```

## min()

**Syntax:**
```omnis
min(value1[,value2]...)
```

Returns the minimum value from a list of values. The values should all be numbers when numeric comparison is used or all strings when string comparison is used.

**Examples:**
```omnis
min(3,6,2,7)  ;; returns 2
min('cat','dog','apple')  ;; returns 'apple'
```

## pick()

**Syntax:**
```omnis
pick(number,value0,value1[,value2]...)
```

Selects an item from a list of string or numeric values. The `number` argument is rounded to an integer and used to select the item. `value0` is returned if the result is 0, `value1` if the result is 1, `value2` if the result is 2, and so on. If the number is less than zero or greater than the number of values in the list, then an empty value is returned.

**Note:** The list of values can be a mixture of string and numeric values.

**Examples:**
```omnis
pick(#2,123,'ABC','abc')  ;; returns 123 if #2 = 0
pick(#30,'one',2,'three')  ;; returns '' if #30 = 5
```