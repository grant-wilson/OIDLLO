Like Query
For direct access to Omnis data or SQL, the Like query uses a pattern matching system with wild card
characters “_” and “%.”. The “%” character matches any sequence of characters, including an empty string;
the “_” matches any single character.  As with all the other query operators, you can enter these from the
keyboard.  Here are some examples:

SU_CODE like P%,like C%

matches field values:  Prokofiev, Chopin, Crosse, Carulli.

SU_CODE like BAN_

matches field values BANK, BAND and BANE but not BANNER.

When two or more of these types of comparisons are used in a field's query line, the connecting logic is
assumed to be OR; the first example is therefore interpreted as:

SU_CODE like P% OR SU_CODE like C%

Contains, Begins
Contains and Begins With comparisons can be used for string values, either by typing in the Contains or
Begins with or by selecting the required option from the popup menu.  The query line:

SU_CODE contains A, begins with B

produces a table that includes the field values BRAN, BACH, BUTC and is interpreted as:

 (SU_CODE contains A) OR (SU_CODE begins with B)

For a SQL report, the Contains condition is translated into “Where Field Like %String%” and sent to the
server.  If you want to change the logic so that table entries must contain “A” AND begin with “B”, you
must insert another entry in the Field list for SU_CODE and split the query into two lines, separated by an
AND.  This is discussed in detail later.

Ends with is an option you can use with a SQL report that generates a WHERE clause that uses the Like
query, e.g.

SU_CODE Ends with t

generates the SQL WHERE clause:

Where SU_CODE like ‘%t'

