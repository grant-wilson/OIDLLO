q U

forces all characters in the field to upper case

q L

forces all characters in the field to lower case

q <

fills placeholders from left to right for left adjustment of the field; must be leading characters in field

q X

truncates the value if it exceeds format length

(cid:73)(cid:32) X truncates the front of the string; use the sequence <X to truncate the end of the string.
National
National fields are similar to character fields.  They can store up to 10,000,000 single-byte characters.
When you sort national fields, Omnis sorts the values according to the ordering used by a particular
national character set.

The ordering for the English language follows: A, a, B, b, C, c, D, . . . .  For example, if the previous values
were values of a national field, Omnis would sort them as follows:

 AARDVARK, ANT, Antelope, adder, aSP, BABOON.

Under Windows, the national field ordering is defined in the OMNIS.INI file and on the Macintosh, the
ordering is stored in a resource.

If you store data in an Omnis data file, Omnis stores a copy of the ordering in the file along with the data.
If you use the data on another machine, Omnis preserves the original ordering.

National fields use the same formatting characters as character strings.

