# QuickTime

The QuickTime external commands access the QuickTime libraries of software and play QuickTime movies directly in your Omnis applications. There is one basic command called `QuickTime` that accepts several different command switches that determine its function. 

You must load the event handler `QuickTime` (Windows) or `QT` (Macintosh) using the `Load event handler` command before using the `QuickTime` command.

On the Macintosh, the PostEvent (PE) extension must be present. Together with the QuickTime extension, it allows access to some of the QuickTime libraries of software. Post event is an external command that wraps the parameters it is passed into a package and posts them to QuickTime. `QuickTime` is an event handler which is loaded on startup and does most of the work. `PostEvent` is called if you want to affect the playing of movies. This technique is only one way to pass information to an event handler extension. Another technique is through a variable which the event handler can access.

**Platform:** All

**Parameters:**
- Window name
- Field number
- Movie name
- Command (see below)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
QuickTime (window-name,field-number[,movie-name[,command]])
```

## Description

This command loads a QuickTime movie into the specified field on an Omnis window. The `movie-name` and `command` switch are optional. If the `movie-name` is omitted, the user is presented with a standard Open dialog from which to select a movie.

The movie does not play automatically. It is shown with the standard controller which you can use to control the movie. The movie can be controlled using one of the following command switches.

### Movie Commands

| Command | Action |
|---------|--------|
| `Play` | Play forward (set the speed to the last rate set) |
| `Pause` | Pause the movie |
| `Reverse` | Play Reverse (negate the last rate set, and play at that speed) |
| `StepFwd` | Step forward one frame |
| `StepRev` | Step backward one frame |
| `CopyFrame` | Copy current frame onto the clipboard |
| `CopyMovie` | Copy movie onto the clipboard |
| `CopyPoster` | Copy poster frame onto the clipboard |
| `CopyThumb` | Copies the standard thumbnail to the clipboard |
| `HideController` | Hide the play controller |
| `ShowController` | Show the play controller |
| `GoToFront` | Go to beginning of movie |
| `GoToBack` | Go to end of movie |
| `Close` | Close movie and redraw screen |

## Getting and Setting Properties of Movies

A QuickTime movie has many properties, such as audio level, looping, and so on. The QuickTime extension provides commands for "getting" and "setting" these properties.

**Syntax for Setting:**

```omnis
QuickTime (window-name,field-number[,movie-name],"Set",property,value)
```

**Syntax for Getting:**

```omnis
QuickTime (window-name,field-number[,movie-name],"Get",property,field-number)
```

For the different values of `property` see the table below. `value` is the new value for the specified property, and `field-number` is where to place the value.

### QuickTime Properties

| Property | Action |
|----------|--------|
| `audioLevel` | The current audio level |
| `mute` | Turn on or off muting (set to true or false) |
| `loop` | Turn on or off loop mode (set to true or false) |
| `badge` | Use badge when controller is hidden |
| `showEveryFrame` | Turn on or off show Every Frame Mode |