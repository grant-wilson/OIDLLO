# INGRES/NET for Windows

This documentation covers INGRES/NET for Windows version 6.4, which requires TCP/IP networking software.

## Installing the INGRES DAM

To install the INGRES DAM:

- Ensure that `INGRES.DLL` is in the `EXTERNAL` directory
- Ensure that suitable networking hardware and software are installed and operational
- Run `netu` on the client and server to provide the appropriate network identification to INGRES/NET
- Run `accessdb` to provide database access privileges to the user accounts in use
- Finally, check that the Demo (or DemoApp) programs or the INGRES/QUEL utility (supplied by INGRES) can connect with the server

**Note:** With INGRES/NET 6.4, IIGCCW starts automatically when required. On occasion, if you logon without previously logging out, the logon fails. However, when you logon subsequently the logon works.

## Omnis SQL

The Omnis DAM lets you connect to Omnis data files using Omnis SQL. See the section on Omnis SQL below for details on using the language. There is no additional software required to use Omnis SQL.