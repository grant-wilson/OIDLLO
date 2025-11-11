Rdb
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
number float dp
number 0dp
number 2dp
number 3dp

Server Data Type

VARCHAR
VARCHAR
VARCHAR
VARCHAR

DATE
DATE
DATE
DATE
DATE

DECIMAL(16, 0)
DECIMAL(16, 0)
DECIMAL(16, 0)
DECIMAL(16, 2)
DECIMAL(16, 24)
DECIMAL(16, 0)
DECIMAL(16, 2)
DECIMAL(16, 3)

Server Data Type

DECIMAL(16, 4)
DECIMAL(16, 5)
DECIMAL(16, 6)
DECIMAL(16, 8)
DECIMAL(16, 10)
DECIMAL(16, 12)
DECIMAL(16, 14)

Omnis Data Type
NUMBER (contd)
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
(cid:73)(cid:32) Rdb TINYINT is signed; therefore, you should use long integer for values between -128
and -1.  Rdb BIGINT is 8 bytes; therefore, you should use number floating dp for larger
values, noting that some rounding errors may occur.

VARCHAR(3)
DECIMAL(16, 0)
LIST OF BYTE VARYING
LIST OF BYTE VARYING
LIST OF BYTE VARYING
LIST OF BYTE VARYING

Server Data Type
CHARACTER
CHAR(1-2000)
VARCHAR(1-2000)
VARCHAR(1-2000)
DATE/TIME
DATE
NUMBER
TINYINT
SMALLINT
INTEGER
BIGINT
FLOAT
REAL
DOUBLE
OTHER
LIST OF BYTE VARYING

Describe Data Type

File Format Data Type

CHARACTER
CHARACTER
CHARACTER

character
character
character

DATETIME

date time (#FDT)

NUMBER 0 DPS
NUMBER 0 DPS
NUMBER 0 DPS
NUMBER 0 DPS
FLOAT
FLOAT
FLOAT

number 0dp
number 0dp
number 0dp
number 0dp
number floating dp
number floating dp
number floating dp

BINARY

binary

