QuickTime External commands

The QuickTime external commands access the QuickTime libraries of software and play QuickTime movies
directly in your Omnis applications. There is one basic command called QuickTime that accepts several
different command switches that determine its function. You must load the event handler QuickTime
(Windows) or QT (Macintosh) using the Load event handler command before using the QuickTime
command.

On the Macintosh, the PostEvent (PE) extension must be present. Together with the QuickTime extension,
it allows access to some of the QuickTime libraries of software. Post event is an external command that
wraps the parameters it is passed into a package and posts them to QuickTime. QuickTime is an event
handler which is loaded on startup and does most of the work. PostEvent is called if you want to affect the
playing of movies. This technique is only one way to pass information to an event handler extension.
Another technique is through a variable which the event handler can access.

QuickTime

Platform:
Parameters:

All

Flag affected:

NO

Reversible:

NO

Window name
Field number
Movie name
Command (see below)

Syntax:

QuickTime (window-name,field-number[,movie-name[,command]])

This command loads a QuickTime movie into the specified field on an Omnis window. The movie-name
and command switch are optional. If the movie-name is omitted, the user is presented with a standard Open
dialog from which to select a movie.

The movie does not play automatically. It is shown with the standard controller which you can use to
control the movie. The movie can be controlled using one of the following command switches.

command
Play
Pause
Reverse

StepFwd
StepRev
CopyFrame
CopyMovie
CopyPoster
CopyThumb
HideController
ShowController
GoToFront
GoToBack
Close

Movie Commands

action
Play forward (set the speed to the last rate set)
Pause the movie
Play Reverse (negate the last rate set, and play at
that speed)
Step forward one frame
Step backward one frame
Copy current frame onto the clipboard
Copy movie onto the clipboard
Copy poster frame onto the clipboard
Copies the standard thumbnail to the clipboard
Hide the play controller
Show the play controller
Go to beginning of movie
Go to end of movie
Close movie and redraw screen

Getting and Setting Properties of Movies
A QuickTime movie has many properties, such as audio level, looping, and so on. The QuickTime
extension provides commands for “getting” and “setting” these properties. The syntax for getting and
setting is

Syntax:

Syntax:

QuickTime (window-name,field-number[,movie-name],"Set",property,value)

QuickTime (window-name,field-number[,movie-name],"Get",property,field-number)

For the different values of property see the table below. value is the new value for the specified property,
and field-number is where to place the value. The QuickTime properties that can be retrieved or set are:

property
audioLevel
mute
loop
badge
showEveryFrame

QuickTime properties
action
the current audio level
turn on or off muting (set to true or false)
turn on or off loop mode (set to true or false)
use badge when controller is hidden
turn on or off show Every Frame Mode

