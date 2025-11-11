# Set search as calculation

This command sets the current search to a single-line calculation. The calculation replaces the current search format if one has been set. A subsequent report, Search list, or Find command with the Use search option will then use the search calculation.

**Platform:** All

**Parameters:** `Calculation` - A single-line calculation expression

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set search as calculation [{calculation}]
```

## Description

Search calculations allow the index optimization routine in Omnis to select a suitable index, provided that such an index is available. This enables more efficient data retrieval when the calculation matches an available index.

Leaving the calculation blank has the effect of clearing the previous search calculation.

## Examples

```omnis
Set main file {f_client}
Open window w_Address
Set search as calculation {SURNAME = 'Smith'}
Find on TOWN {'London'}(Exact match,Use search)
; Uses TOWN index, locates Londoners, and uses
; search to locate Smiths
; Exact match applies to the 'London' match
Redraw windows
```