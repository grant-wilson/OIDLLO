Null, Not Null
The Null and Not null options filter out records according to whether they have been assigned a value or
not.  A  field that has never been assigned a value will contain a null.  It is especially important to
remember that Boolean fields are not initialized to “NO”.

This example query builds a table in which the CONTACT name (begins with I) OR (is a null):

CONTACT null, begins with I

SQL Specific Queries
When a SQL channel is queried, there are two options that are not supported for direct Omnis access:
Between and In.

The Between query is used to select values within a range, e.g. all the names between “B” and “D” in the
alphabet.  These queries and the inverse Not Between can be expressed using the < and > operators, i.e.

FIELD Between ('F','G')

is the same as the Omnis query:

FIELD < G, > F

The Not between simply reverses the greater than/less than comparisons so that your query returns values
outside the range.

The In query is used to test for the existence of a value in a set of values.  For example, to test if the field
COLOR is set to one of the values, RED, BLUE, GREEN, the query is:

