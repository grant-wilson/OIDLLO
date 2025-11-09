# List Column External Functions

These functions perform statistical calculations on columns within Omnis list variables, returning aggregate values such as average, maximum, minimum, and standard deviation.

Functions in this category: `avgc()`, `maxc()`, `minc()`, `stddevc()`

See also: `tot()` and `totc()` for list column totals.

---

## avgc()

**Syntax:**
```omnis
avgc(listname, column)
```

Returns the average value for a list column specified by `listname` and `column`.

**Example:**
```omnis
Calculate #40 as avgc(PLIST, Age)
```

---

## maxc()

**Syntax:**
```omnis
maxc(listname, column)
```

Returns the maximum value for a list column specified by `listname` and `column`.

---

## minc()

**Syntax:**
```omnis
minc(listname, column)
```

Returns the minimum value for a list column specified by `listname` and `column`.

**Example:**
```omnis
Calculate #40 as minc(#L1, Salary)
```

---

## stddevc()

**Syntax:**
```omnis
stddevc(listname, column)
```

Returns the standard deviation for a list column specified by `listname` and `column`.