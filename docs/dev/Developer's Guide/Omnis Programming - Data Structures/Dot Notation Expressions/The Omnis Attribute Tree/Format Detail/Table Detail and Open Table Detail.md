# Table Detail and Open Table Detail

Table details are a special kind of window detail with a special set of attributes, and open table details inherit from them. A table detail object contains a series of details itself in a scrolling window that lets you make a window within a window. See the section in Building Windows for information about using table fields.

## Table Detail Attributes

Table details have a series of attributes for the check boxes in the tool box for table fields:

- Fixed left column (`$fixedcolumn`)
- Whether there are table or column headers or a row section (`$tableheader`, `$colheader`, `$rowsection`)
- Autoextendable (`$extendable`)
- Enterable (`$enterable`)

### Complete Attribute List

- `$colheader`
- `$enterable`
- `$extendable`
- `$fixedcolumn`
- `$horzdividers`
- `$rowsection`
- `$tabcbobjs`
- `$tabcheight`
- `$tabclinestyle`
- `$tabcobjs`
- `$tabhbobjs`
- `$tabhheight`
- `$tabhlinestyle`
- `$tabhobjs`
- `$tableheader`
- `$tabrbobjs`
- `$tabrheight`
- `$tabrlinestyle`
- `$tabrobjs`
- `$vertdividers`

### Section-Specific Attributes

There are also a series of attributes to hold the detail objects within the sections of the table detail, one group per section:

- **Table heading section**: foreground and background objects (`$tabhobjs` and `$tabhbobjs`), height (`$tabhheight`), and linestyle (`$tabhlinestyle`)
- **Column heading section**: foreground and background objects (`$tabhobjs` and `$tabhbobjs`), height (`$tabhheight`), and linestyle (`$tabhlinestyle`)

## Open Table Detail

### Attributes

- `$exceptions`
- `$clearexceptions`