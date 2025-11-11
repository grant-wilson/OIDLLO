Events and the Default Action
The Omnis program is an event processing system.  Each mouse click or keypress generates an event that
Omnis responds to by calling an internal routine to deal with the event.  Each event results in an action,
which does something to the Omnis environment.  You can either accept the standard action for each event,
or you can change it with an SNA (Set next action) command.  You can also queue an event to execute after
the current event using one of the Queue commands.

To recapitulate the event-handling process discussed in Chapter 1, Omnis
q Detects an event
q Sets up message variables
q Calls the field procedure
q Calls the window control procedure
q Calls the library control procedure
q Takes the default action
q Detects another event

This event loop is the basis for all event handling in Omnis.  Chapter 2 discussed these different control
procedures and how you use them to manipulate the event handling for a specific object.

Queue command

Queue event

Event

Event Queue

Event

Messages

Messages
(Table)

Omnis
Application

Key, Mouse, or
Timer Event

Set Up
Message
Variables

Perform
Default Action

Run Field
Procedure

Run Table
Procedure

Run Window
Control
Procedure

Run Library
Control
Procedures

Messages (No Table)

Set window
control
procedure

Set library
control
procedure

SNA, SNA Do not perform
default action, or Do not pass
event command

