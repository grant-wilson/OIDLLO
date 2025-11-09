# Trigonometric Functions

These functions perform the basic trigonometric operations including sine, cosine, tangent, and their inverse functions. The functions work with angles specified in degrees by default, or in radians when the `#RAD` system variable is set to true.

**Functions in this category:** `acos()` `asin()` `atan()` `atan2()` `cos()` `sin()` `tan()`

---

## acos()

**Syntax:**
```omnis
acos(number)
```

Returns the arc cosine of a number in the range 0 to 180 degrees (0 to Ï€ radians if `#RAD` is true). Returns 0 if the number is not in the range -1 to 1.

**Example:**
```omnis
acos(sqr(2)/2)  ;; returns 45
```

---

## asin()

**Syntax:**
```omnis
asin(number)
```

Returns the arc sine of a number in the range -90 to 90 degrees (-Ï€/2 to Ï€/2 radians if `#RAD` is true). Returns 0 if the number is not in the range -1 to 1.

**Example:**
```omnis
asin(sqr(3)/2)  ;; returns 60
```

---

## atan()

**Syntax:**
```omnis
atan(number)
```

Returns the arc tangent of a number in the range -90 to 90 degrees (-Ï€/2 to Ï€/2 radians if `#RAD` is true).

**Example:**
```omnis
atan(1)  ;; returns 45
```

---

## atan2()

**Syntax:**
```omnis
atan2(y,x)
```

Returns the arc tangent of the point with y,x coordinates.

**Example:**
```omnis
atan2(1,1)  ;; returns 45
```

---

## cos()

**Syntax:**
```omnis
cos(angle)
```

Returns the cosine of an angle, where the angle is in degrees (or radians if `#RAD` is true).

**Example:**
```omnis
cos(60)  ;; returns 0.5
```

---

## sin()

**Syntax:**
```omnis
sin(angle)
```

Returns the sine of an angle, where the angle is in degrees (or radians if `#RAD` is true).

**Example:**
```omnis
sin(30)  ;; returns 0.5
```

---

## tan()

**Syntax:**
```omnis
tan(angle)
```

Returns the tangent of an angle, where the angle is in degrees (or radians if `#RAD` is true).

**Example:**
```omnis
tan(45)  ;; returns 1
```