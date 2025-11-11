# Check In Preferences

The check in preferences group lets you set several preferences relating to checking in objects. These preferences control checking of the information you put in the check-in request and the handling of errors.

## Require Check-In Notes

The check box at the top of the window forces you to enter a note in the Check In Format dialog describing the changes you've made. If you don't, Omnis displays a warning.

## Error Handling Options

The radio buttons in the following three sections of the window all specify what to do if there is some kind of problem.

### When Target Does Not Exist

Under some circumstances, the VCS will deny you the ability to check material in. It may have no record of the library (target library does not exist) or it may not be able to find the original revision of the object you want to replace or update (target object does not exist). You have two choices:

- **Skip that item and go on**: The VCS skips over the object, going on to the next one

- **Apply additional logic**: See the other two sections below

### Target Library Does Not Exist

If the target library does not exist, you can add it to the project or prompt for whether to add it with a different name or just skip over the object.

### Target Object Does Not Exist

If the target object does not exist, you can add it to the library or prompt for whether to add it under a different name or to skip over the object.