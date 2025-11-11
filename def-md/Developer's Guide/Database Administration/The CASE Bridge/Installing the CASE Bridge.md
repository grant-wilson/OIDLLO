The CASE Bridge

The CASE Bridge is a library that can read the table information in a SILVERRUN data model, then create
corresponding Omnis file formats.  It can also read file formats and create corresponding tables in a
SILVERRUN data model.  SILVERRUN is a computer-aided software engineering (CASE) tool from
Computer Systems Advisors.  See the discussion of database design and the CASE Bridge in Designing a
Client/Server Omnis Application.

For forward engineering, the CASE Bridge assumes that you have assigned all SILVERRUN domains to
SILVERRUN Base Types that are identical to the Omnis data types. The CASE Bridge comes with a file
which lets you generate these Omnis Base Types in SILVERRUN. You then assign these base types to your
existing domains before exporting. This method avoids the problem of having to translate data types from
dozens of different RDBMS’s into Omnis data types.

Installing the CASE Bridge

To use the CASE Bridge, you need the following software:
q SILVERRUN RDM version 2.3 or greater from Computer Systems

q FILEOPS extension in the Omnis Extensions folder (Macintosh) or EXTERNAL directory (Windows)
(cid:73)(cid:32) You should allocate 5M bytes for Omnis for the Macintosh to use the CASE Bridge; you

should have a 486 or 68040 processor for best results.

