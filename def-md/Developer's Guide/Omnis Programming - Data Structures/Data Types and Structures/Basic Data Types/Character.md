Character
Character data is data consisting of characters from any of various single-byte standard character sets.  You
can define a character field of up to  10,000,000 bytes in length.  Character fields generally correspond to
SQL VARCHAR data and have a varying length format.  See the appendix on DAM Data Type Mappings
for representation of character fields in different server databases.

When you sort character fields with Omnis sort commands,  Omnis sorts them according to their ASCII
character set representation, not the server representation.  The ASCII character set sorts any upper case
letter in front of any lower case letter.  For example, these character values:

adder, BABOON, aSP, AARDVARK, Antelope, ANT.

are sorted as:

AARDVARK, ANT, Antelope, BABOON, aSP, adder

Character format strings have one or two sections.  The first section contains the value display format; the
second section contains the format to display for NULL or empty values.

You can use the following symbols in character formats:

q @

represents a single character or space

q &

represents a single character but not a space

