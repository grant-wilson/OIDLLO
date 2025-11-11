INGRES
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
number 2dp
number 3dp

Server Data Type

VARCHAR(n)
VARCHAR(n)
VARCHAR(n)
VARCHAR(n)

DATE
DATE
DATE
DATE
DATE

FLOAT
FLOAT
FLOAT
FLOAT
FLOAT
FLOAT
FLOAT
FLOAT

Server Data Type

FLOAT
FLOAT
FLOAT
FLOAT
FLOAT
FLOAT
FLOAT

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
(cid:73)(cid:32) n must be less than or equal to 2000; otherwise, you will get a runtime error.  The

CHAR(5)
FLOAT
VARCHAR(2000)
VARCHAR(2000)
VARCHAR(2000)
VARCHAR(2000)

INTEGER1 data type is signed; you should therefore use INTEGER2 to handle Omnis
short integer values greater than 128.

Server Data Type
CHARACTER
CHAR(1-2000)
Cn(n=1-2000)
VARCHAR(1-2000)
DATE/TIME
DATE
NUMBER
INTEGER1 (1byte)
INTEGER4 (4bytes)
SMALLINT(2bytes)
FLOAT(4bytes)
FLOAT(8bytes)

Describe Data Type

File Format Data Type

CHARACTER(N)
CHARACTER(N)
CHARACTER(N)

character(n)
character(n)
character(n)

DATETIME

date time (#FDT)

NUMBER (0 dps)
NUMBER (0 dps)
NUMBER (0 dps)
NUMBER (0 dps)
NUMBER (0 dps)

number 0dp
number 0dp
number 0dp
number 0dp
number 0dp

