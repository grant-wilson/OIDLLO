Set search as calculation

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Calculation
Set search as calculation [{calculation}]

This command sets the current search as the single line calculation specified. The calculation replaces the
current search format if one has been set. A subsequent report, Search list or a Find command with the Use
search option will then use the search calculation.

Search calculations allow the index optimization routine in Omnis to select a suitable index, provided that
such an index is available. Leaving the calculation blank has the effect of clearing the previous search
calculation.
Set main file {f_client}
Open window w_Address
Set search as calculation {SURNAME = 'Smith'}
Find on TOWN {'London'}(Exact match,Use search)
; Uses TOWN index, locates Londoners, and uses
; search to locate Smiths
; Exact match applies to the 'London' match
Redraw windows

