Server specific keyword

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Server keyword
Server specific keyword {server-keyword}

This command sends a server-specific keyword to the current DA Module. This mechanism is used to
support server-specific functionality which cannot be accessed via SQL scripts. At the time of writing, the
Sybase error and message handling keywords are supported, for example
Server specific keyword {<SQLMESSAGE>MSQL/99}

causes the DA Module to call Omnis procedure MSQL/99 each time a message is returned by SQLServer.
Similarly
Server specific keyword {<SQLERROR>MSQL/100}

calls procedure MSQL/100 each time an error is returned.

