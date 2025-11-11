q Set batch size does nothing for the ODBC DAM
q You cannot issue DDL statements within a block with several SQL statements
q ODBC does not support any extended ORACLE cursor operations

SequeLink
q The SequeLink DAM does not support the command Describe results
q The SequeLink DAM does not support large binary fields or pictures. Also, character string with

embedded carriage returns (ASCII 0x0D) does not return correctly when you select it; this is an Omnis
problem

q When connecting to an INGRES server, the createnames() function fails to handle Omnis picture,

binary, list, item reference, and character or national 2100 fields

q If you have an ORACLE server coexisting with a SequeLink server and your client sets up both
systems, you need to configure your path correctly to avoid a conflict between the ORACLE and
SequeLink versions of the file MSOCKLIB.DLL.  ORACLE has this in the ORAWIN\BIN directory,
while SequeLink puts it in the WINDOWS directory.

q Before you can issue any statement through the SequeLink DAM, you need to tell SequeLink the

number of fields in the result set, even if there are no fields at all. To do this, you use the Map fields to
host command, which takes the Omnis fields into which you are retrieving data as parameters (or no
parameters at all for statements that do not retrieve data).  This mandatory restriction on SequeLink
exists to improve performance in the DAM.  In the compatibility DAM (version 2 DAM), you can often

get away with not using Map fields to host; see the section on compatibility DAMs near the beginning
of the chapter.

For example, the following code drops a table:

Map fields to host

Perform SQL { DROP TABLE [SQL_TABLE] }

q SequeLink with Rdb over DecNet does not support the /N modifier for createnames()

