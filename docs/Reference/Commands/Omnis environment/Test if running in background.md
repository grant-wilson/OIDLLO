Test if running in background

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Test if running in background

This command tests if Omnis is running in the background, that is, it sets the flag if Omnis is not the top
application window.

The Windows environment and Macintosh MultiFinder both provide Omnis users with multi-tasking
facilities. When another program is running, with Omnis in the background, tasks such as importing data
can be continued although the processor's time becomes shared between the current tasks. This test can be
used to alter the behavior of the library when it becomes the background task.
Test if running in background
If flag false

Open window WMONITOR

End If

