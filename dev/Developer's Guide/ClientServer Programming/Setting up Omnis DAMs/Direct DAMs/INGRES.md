# Direct DAMs

## INFORMIX

The INFORMIX DAM software lets Omnis connect to INFORMIX under Microsoft Windows.

### Requirements

You will need the following software to use the INFORMIX DAM:

- INFORMIX-Net for Windows version 5.1

### Installation

To install the INFORMIX DAM:

1. Ensure that `O7INFORM.DLL` is in the EXTERNAL directory

2. Ensure that suitable networking hardware and software is installed and operational. For TCP/IP check that `ping` and `telnet` or `ftp` function correctly, and that the TCP driver is one of the ones supported by INFORMIX. The version of TCP/IP by FTP Software, version 2.3, does not function properly with INFORMIX; use version 2.2 or copy the `WINSOCK.DLL` from a 2.2 version to your 2.3 version.

3. Check that any programs supplied by INFORMIX run correctly.

## INGRES

The INGRES DAM connects to INGRES servers through INGRES Network Services for DOS. This DAM is Windows only; there are no plans for a Macintosh DAM because INGRES has no plans to support the Mac.

### Requirements

You will need the following software to use the INGRES DAM: