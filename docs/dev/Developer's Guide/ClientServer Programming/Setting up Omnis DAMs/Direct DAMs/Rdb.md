# Rdb

The Rdb DAM lets Omnis access the DEC Rdb relational database.

## Required Software

### Windows Requirements

- **Pathworks for DOS 4.1** or higher
- **SQL/Services API** (`SQSAPIW.DLL`)
  - Obtain from your host machine
  - Verify the file has a date of 11/18/91 or later
  - Copy into any directory in your DOS path

### Macintosh Requirements

- **Pathworks 1.1** for the Macintosh and the accompanying DecNet software
- **SQL/Services control panel** (obtain from your host machine)

### Host VMS System Requirements

On your host VMS system, you must install:

- **Pathworks for VMS 4.1** or higher
- The host components of **Pathworks for DOS**
- **Rdb/VMS 4.1** or higher

## Configuration

You need to configure SQL/Services on your host. See the *VAX Rdb/VMS Installation Guide* and the *VAX Rdb/VMS Guide to Using SQL/Services*. 

Be sure to configure the SQL/Services server with enough execution processes (the `MAX` parameter).

## Appletalk Setup

There are two options for setting up Appletalk to work with the Rdb DAM: