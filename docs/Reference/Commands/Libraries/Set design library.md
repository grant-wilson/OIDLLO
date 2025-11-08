Set design library

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

Internal name

Set design library {internal-name}

This command sets the design library when working with multiple libraries. When you have more than one
library open, the Password options (File>>Password...) and the Library File Tools... in Utilities all act
only on those formats in the library designated as  the "design library". Moreover, when the Format Browser
is selected (Design>>Format Browser...), the formats displayed are only those in the design library, plus
any external formats in other libraries. As each library is opened, using Open library, the design library can
be set or changed using this command.

The internal name of the new design library is specified. A runtime error occurs if the name is not the
internal name of an open library. The command is reversible, that is, the previous design library is restored,
and the flag is unaffected.
Open library {INVOICES.LBR}
Open library {C:\OMNISL\OLE.LBR/OLE}
Set design library {OLE}

