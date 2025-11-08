Close port

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Close port

This command closes the current port. It should be used after the data has been transferred.
Set port name {1 (Modem port)}
Set port parameters {1200,n,7,2}
Repeat

Import field from port into #S1

Until #S1='start data'
Call procedure MENU2/20 {M_importdata}
Close port

