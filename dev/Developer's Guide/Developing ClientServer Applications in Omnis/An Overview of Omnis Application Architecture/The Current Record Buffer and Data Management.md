# The Current Record Buffer and Data Management

The Omnis environment contains more than just the event loop; it also manages the data you retrieve from the server.

## Overview

A client/server program manages two kinds of data:
- Data the client retrieves from the server
- Data the client creates on the fly

The client program must allocate some portion of its memory to hold all of this data. Omnis structures this data in the **Current Record Buffer (CRB)**, an area of memory that expands and contracts as you open and close libraries, formats, and procedures. This area of memory contains a sequence of variables and file formats that are available for use at a particular moment.

## Current Record Buffer Structure

```
Variable A

#1-#60

#L1-#L8

Customer ID

Customer
Name

Customer Record

Server B

Server A

Invoice Record

Customer ID

Invoice ID

Format Variable B

Parameter C

Local Variable D

Local List Variable L
```