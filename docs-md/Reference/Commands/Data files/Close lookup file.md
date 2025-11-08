Close lookup file

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Lookup name

Close lookup file [{lookup-name}]

This command closes the lookup file which matches the reference name given in the parameters. Each
lookup file is given a reference label when it is opened. For example, "City" in:
Open lookup file {City/LOOKUP.DF1/FCITIES}
OK message

{The city you require is [lookup('City',#S1)]}

Close lookup file {City}

If the reference label given in the Open lookup file command is omitted, you can omit the lookup name in
the Close lookup file command. If the specified lookup file is closed, the flag is set; if the lookup file doesn't
exist, the flag is cleared.

