# Math

This section describes hash variables used in arithmetical and trigonometric calculations.

## #PI

Read-only numeric variable which stores the value of pi.

## #RAD

Local boolean variable which controls whether the angles for trigonometric functions are in degrees or radians. The default is degrees since `#RAD` is initialized to `kFalse`.

However, if `#RAD` is set to `kTrue`, angles are in radians.

## #RATE

Numeric variable which stores the initial guess of interest rate with which an annuity is calculated. `#RATE` defaults to `0.05` for a newly selected library file.