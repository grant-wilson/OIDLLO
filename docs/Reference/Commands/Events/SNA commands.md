# Queued Events and SNA Commands

Omnis is structured as an event processing system. Each mouse click or keyboard stroke generates an event which Omnis responds to by calling an internal routine to deal with the event. The action triggered by an event is known as the "default action" for that event. Control procedures can be written to intercept events and change the default action for that event.

## Queued Events

A queued event is an event which is appended to the current event queue, and which will execute after the repercussions of the currently executing event have concluded. This is in contrast to the SNA events, which cause the currently executing event to be "redirected" or replaced with the given SNA event. 

Several events can be queued in succession, all events being added to the internal event stack. All events on the event stack are not executed until all procedures have finished or the control returns to an `Enter Data` command. The execution of events is in order of generation.

## SNA Commands

The Set Next Action (or SNA) commands are used within a window or library control procedure or a procedure associated with a field to determine the next action when in enter data mode. The action specified by an SNA command does not take place until control returns to the Enter data window. 

A `Quit to enter data` command can be included after an SNA command to stop the event being passed to any other control procedures. If more than one SNA command is included in a procedure, only the last one has any effect.

**See also:** `Enter data`, `Set window control procedure`