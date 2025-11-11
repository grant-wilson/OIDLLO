(cid:73)(cid:32) These variables are global variables in an Omnis application, unlike any other variables.
All libraries have access to these variables.  This can have advantages and disadvantages.
The advantage is that you can use these variables to pass data between libraries in an
application.  The disadvantage is that any data you place in hash variables sticks around
when you switch between libraries, and you can accidentally use them with data in an
unknown state, particularly if you combine libraries not written from a uniform, single-
application perspective.  For example, if you import a library that relies on a value in a
hash variable, then alter that value in one of your libraries, the imported library could
become totally unpredictable.

(cid:83)(cid:32) Given this, Blyth strongly recommends that you use hash variables only for passing data

between libraries, avoiding their use in ordinary programming.

Numeric Variables

Omnis represents the sixty numeric variables as real numbers.  Using a special notation, you can display
these with a fixed number of decimal places or as a floating point decimal.  For the former, append a D and
the number of decimal places (an integer between 1 and 15); for the latter, append an F.  For example,
#3D5 displays five decimal places, while #1F displays the number with E notation.  The hash variable #FDP
determines the default formatting.

As with all floating point variables, when you compare values, you must take the precision into account.
For example, a command such as

