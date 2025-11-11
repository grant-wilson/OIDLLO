# ORACLE

The Omnis ORACLE DAM connects you to both local and remote ORACLE servers using either ORACLE V6 or ORACLE7. Connections to remote servers such as ORACLE for OS/2, VAX/VMS, and UNIX are available with other SQL*Net drivers from Oracle Corporation.

## Required Software

You will need the following software to use the ORACLE DAM:

- Either local ORACLE or the SQL*Net driver software for your network configuration

### Macintosh Requirements

- SQL*Net 1.5
- The startup document `ORACLE Settings` in the System Folder (not Extensions)
- The `OCI7` driver in the `Oracle:Drivers` folder (OCI7 is in the CVENAPI directory or folder)

### Windows Requirements

- `ORA7WIN.DLL` and `COREWIN.DLL` for ORACLE7 (in the CVENAPI directory or folder). You must ensure that you have these DLLs in your path so that the DAM can find them.
- One of the following SQL*Net configurations:
  - SQL*Net TCP/IP version 1.1.7.5, which runs with Novell Lan WorkPlace 4.01 or later and any TCP/IP networking software
  - SQL*Net SPX version 1.1.1.5 with the Novell Netware workstation kit for DOS/Windows 2.0 or later
  - Any other SQL*Net for Windows DLL drivers