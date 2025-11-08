Trigonometric
acos()
cos()
asin()
sin()
atan()
tan()
atan2()
These functions perform the basic trigonometric functions of sine, cosine, tangent, and so on.

acos()

asin()

atan()

acos(number)
Returns the arc cosine of a number in the range 0 to 180 degrees (0 to pi radians if #RAD is true),
or returns 0 if the number is not in the range -1 to 1.
acos(sqr(2)/2)  ;; returns 45

asin(number)
Returns the arc sine of a number in the range -90 to 90 degrees (-pi/2 to pi/2 radians if #RAD is
true), or returns 0 if the number is not in the range -1 to 1.
asin(sqr(3)/2)  ;; returns 60

atan(number)
Returns arc tangent of a number in range -90 to 90 degrees (-pi/2 to pi/2 radians if #RAD is true).
atan(1)  ;; returns 45

atan2()

atan2(y,x)
Returns the arc tangent of the point with y,x coordinates.
atan2(1,1)  ;; returns 45

cos()

sin()

tan()

cos(angle)
Returns the cosine of an angle where the angle is in degrees (or radians if #RAD is true).
cos(60)  ;; returns 0.5

sin(angle)
Returns the Sine of an angle where the angle is in degrees (or radians if #RAD is true).
sin(30)  ;; returns 0.5

tan(angle)
Returns the Tangent of an angle where the angle is in degrees (or radians if #RAD is true).
tan(45)  ;; returns 1

