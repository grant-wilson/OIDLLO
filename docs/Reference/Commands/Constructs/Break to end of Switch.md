Break to end of Switch

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

Break to end of Switch

This command causes Omnis to jump out of the current Case statement (i.e. terminate the Case before the
end of Case is reached), and resume procedure execution after the End Switch command. It is used in
conjunction with the Switch and Case commands.
Switch %R
Case 16

OK message {Got a 16}
Break to end of switch
OK message {I never run}

Case 4

OK message {Got a 4}
Break to end of switch
OK message {I never run}

Default

OK message {No case}

End Switch

