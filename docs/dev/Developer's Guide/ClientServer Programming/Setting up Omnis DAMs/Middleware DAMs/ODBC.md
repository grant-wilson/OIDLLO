# EDA/Link Installation

This installs the EDA/Link resources into the O7EDA file. For more information, see the EDA/Link for Macintosh Installation and Operations Manual from IBI.

## Windows Installation

Copy the `EDAWN3.DLL` file from the `OMNIS7\CVENAPI\EDA` directory into the `OMNIS7\EXTERNAL` directory or into any directory on the DOS path.

# ODBC

The ODBC DAM connects you to a database system using client ODBC drivers on Windows. There is no Macintosh version of this Module.

## Required Software

You will need the following software to use the ODBC DAM:

- O7ODBC version 2.2.0 or later (`O7ODBC.DLL`, provided by Omnis)
- ODBC Driver Manager (`ODBC.DLL`, provided by Omnis or the ODBC driver vendor)
- An ODBC driver for your back end system

## Installation and Configuration

The ODBC driver must come from an outside source. Once you have installed the driver, you must define an ODBC Data Source Name for the connection through that driver using a tool such as the Microsoft ODBC Administrator. You should already be familiar with the ODBC installation process and any of the defaults and options set by that process in the `ODBC.INI` file. All these files should be in a directory in your path.

## Driver Requirements

You must use an ODBC driver with an API that conforms to the core or minimal ODBC API conformance level. The driver must also support the following level 1 ODBC API extensions:

- `SQLColumns`
- `SQLDriverConnect`
- `SQLGetData`
- `SQLGetInfo`
- `SQLGetTypeInfo`
- `SQLStatistics`
- `SQLTables`
- `SQLSetConnectOption`

The ODBC driver should also conform to the core SQL language. You can use drivers that conform to the more limited minimal SQL language conformance level, but you may find its functionality too limited. See the section below on Programming Tips.

## Tested and Supported Drivers

Blyth has tested and supports the following ODBC drivers for use with the ODBC DAM:

- Q+E Software's SQL Server (`QESS03.DLL` or later)
- Q+E Software's ORACLE (`QEORA03.DLL` or later for ORACLE V6 or `QEOR703.DLL` or later for ORACLE7)
- WATCOM SQL V3.2
- Showcase Corporation's Showcase ODBC 1.1, server version 1.1