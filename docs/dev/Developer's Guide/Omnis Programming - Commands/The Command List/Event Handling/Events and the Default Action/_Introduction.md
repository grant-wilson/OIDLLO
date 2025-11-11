# Events and the Default Action

The Omnis program is an event processing system. Each mouse click or keypress generates an event that Omnis responds to by calling an internal routine to deal with the event. Each event results in an action, which does something to the Omnis environment. You can either accept the standard action for each event, or you can change it with an `SNA` (Set next action) command. You can also queue an event to execute after the current event using one of the Queue commands.

## The Event-Handling Process

To recapitulate the event-handling process discussed in Chapter 1, Omnis:

- Detects an event
- Sets up message variables
- Calls the field procedure
- Calls the window control procedure
- Calls the library control procedure
- Takes the default action
- Detects another event

This event loop is the basis for all event handling in Omnis. Chapter 2 discussed these different control procedures and how you use them to manipulate the event handling for a specific object.

## Event Processing Flow

```
Key, Mouse, or
Timer Event
        ↓
    Event Queue ← Queue command
        ↓           Queue event
    Event
        ↓
Set Up Message Variables
        ↓
    Messages
    /       \
Messages    Messages
(Table)     (No Table)
    |           |
Run Table   Run Window Control Procedure
Procedure   (Set window control procedure)
    |           |
    └─────┬─────┘
          ↓
Run Field Procedure
          ↓
Run Library Control Procedures
(Set library control procedure)
          ↓
SNA, SNA Do not perform default action,
or Do not pass event command
          ↓
Perform Default Action
          ↓
Omnis Application
```