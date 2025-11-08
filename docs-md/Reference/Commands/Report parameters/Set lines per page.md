Set lines per page

Platform:
Parameters:

All

Syntax:

Reversible:

NO

Flag affected:

NO

Number (of lines per page)
¤ Send form feed
Set lines per page [(Send form feed)] {number}

This command changes the number of lines per page for reports printed to file or port. Any report can be
directed to a port or file using the Report destination dialog. When the destination is selected in this
window, the number of lines is automatically set to the default number for the destination, so the Set lines
per page command must be used after you have selected the report destination. The default lines per page
setting is stored in the preferences file.

The Send form feed option enables you to send a form feed character at the end of each page of the report;
otherwise, multiple line feeds are sent.
Set report name RTEXTOUT
Send to port
Set lines per page (Send form feed) {66}
Print report

See Send to file, Send to port, Set export format, Set page width.

