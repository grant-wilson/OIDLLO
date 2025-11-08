Report Sort Field

Notation

[$root.$libs.LIBRARYNAME.]$reports.REPORTNAME.$head.
$sorts.SORTNAME.Attribute

Attribute

a report sort field attribute

A sort field defines how Omnis sorts the records when printing a report. You can specify up to nine sort
fields for each report object. $sorts is the group of report sort fields for the specified report and is an
attribute of the report header. The notation $reports.REPORTNAME.$head.$sorts.$add(fieldname) adds a
new sort field.

Attribute
$fieldname
$descending
$upper
$newpage
$subtototals

Can assign Description

YES
YES
YES
YES
YES

field name of the object
true for descending order sorts
true for upper case sorts
true if the report starts a new page when the sort field changes
true if the report prints subtotals when the sort field changes

