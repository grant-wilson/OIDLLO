ODBC

ODBC has a single data type mapping each way, since it has a standard set of types rather than passing
through the types of the underlying server DBMS.

Omnis Data Type
CHARACTER
national <= 255
national > 255
character <= 255
character > 255
DATE/TIME
short date 1900-1999
short date 1980-2079
short date 2000-2099
short time
date time (#FDT)
NUMBER
short integer (0 to 255)
long integer
short number 0dp
short number 2dp
number floating dp
number 0dp

Server Data Type

VARCHAR
VARCHAR
VARCHAR
VARCHAR

DATE
DATE
DATE
TIME
TIMESTAMP

SMALLINT
INTEGER
NUMERIC(9, 0)
NUMERIC(9,2)
DOUBLE PRECISION
NUMERIC(15, 0)

Omnis Data Type
NUMBER (contd)
number 2dp
number 3dp
number 4dp
number 5dp
number 6dp
number 8dp
number 10dp
number 12dp
number 14dp
OTHER
boolean
sequence
picture
binary
list
item reference

Server Data Type

NUMERIC(15, 2)
NUMERIC(15, 3)
NUMERIC(15, 4)
NUMERIC(15, 5)
NUMERIC(15, 6)
NUMERIC(15, 8
NUMERIC(15, 10)
NUMERIC(15, 12)
NUMERIC(15, 14)

SMALLINT
INTEGER
VARBINARY(32000)
VARBINARY(32000)
VARBINARY(32000)
VARBINARY(32000)

Server Data Type
CHARACTER
CHAR
VARCHAR
CHAR FBD
VARCHAR FBD
DATE/TIME
DATE
TIME
TIMESTAMP
NUMBER
INTEGER
SMALLINT
FLOAT
REAL
DOUBLE PRECISION
DECIMAL(10, 0)
DECIMAL(10, 5)
NUMBER(10, 0)
NUMBER(10, 5)

Describe Data Type

File Format Data Type

Character
Character
Character(16000)
Character(16000)

character
character
character(16000)
character(16000)

Short date
Short time
Date and time (#FDT)

date
time
date and time (#FDT)

Int
Smallint
Float
Float
Float
Number(10, 0)
Number(10, 5)
Number(10, 0)
Number(10, 5)

long integer
short number
number floating dp
number floating dp
number floating dp
number 0dp
number 5dp
number 0dp
number 5dp

