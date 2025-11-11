EDA/SQL

There is no EDA/SQL-to-Omnis data type mapping, since you cannot create tables using EDA/SQL.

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

CHAR(n)
CHAR(255)[trunc]
CHAR(n)
CHAR(255)[trunc]

CHAR(30)
CHAR(30)
CHAR(30)
CHAR(30)
CHAR(30)

INTEGER
Unknown
INTEGER
DOUBLE PRECISION
DOUBLE PRECISION
INTEGER

Server Data Type

DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION
DOUBLE PRECISION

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
(cid:73)(cid:32) [trunc] types do not report a warning to Omnis when the truncation occurs.  EDA/SQL

CHAR(3)
INTEGER
CHAR(255)[trunc]
CHAR(255)[trunc]
CHAR(255)[trunc]
Unknown

INTEGER data is a 32-bit signed int on most platforms, while SMALLIT is a 16-bit
signed integer and DOUBLE PRECISION is a 64-bit float.

