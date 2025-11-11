q The number of the first and last selected characters or lines in the current contents ($firstsel, $lastsel)

and the first and last characters or lines visible ($firstvis, $lastvis)

(cid:73)(cid:32) $lastsel must have a value greater than the value of $firstsel, or Omnis will not select any

lines.

q Whether the detail has the focus
q Whether the list has dropped (combo box and dropdown list only) ($listdropped)
q Whether the detail is selected (that is, has grab handles) ($selected)

Search Format Detail
A search format detail is unlike all other detail types and has a very
simple set of attributes.  Each search object contains a set of search
lines with these attributes:

The type of search line (the comparison operator) ($linetype)

The field name to compare ($fieldname)

The text or expression in the search line ($text)

Search Format Detail

$linetype
$fieldname

$text

