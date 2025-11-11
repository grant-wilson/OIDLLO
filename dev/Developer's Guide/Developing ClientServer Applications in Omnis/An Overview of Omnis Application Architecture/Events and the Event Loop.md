# Building Applications in Omnis

In building an application, you work in exactly the same system, but with more tools. You have the tools built into Omnis (browsers, the programming editor, and the debugger, for example). You can make use of client/server tools for managing databases and libraries through the Omnis Workbench. You can use local data files to prototype your database access or even to build a complete system if you don't need a full client/server solution. You can use the Version Control System (VCS) to manage your library code and the Configuration Management System (CMS) to help you deploy library updates over your network to end users.

## Events and the Event Loop

Understanding events is key to understanding how to build an Omnis program. This section shows you how an event-based program works. It then outlines the Omnis event loop and how you use it as a programmer to do the work the user requests by causing the events.

### Event-Based Programming

The arrival of graphical user interfaces (GUIs) required application programs to react directly to your commands instead of waiting for preprogrammed instructions. A user interface is the way programs interact with the end user, the person who needs the work done. As interactive computing became possible with more powerful computers, user interfaces moved from interpreting input data to interpreting input actions—events. Event-based programs handle not only the events you submit through the GUI but also events the program generates (for example, time events, interrupts, or errors in the program).

### The Event Loop Architecture

Programming in event-based systems works best with a different architecture than standard programs. An event-based system is an application system driven by events rather than by processes or data. When an event happens, the system picks it up and takes the action associated with the event. Omnis implements this as a loop, the event loop, that constantly checks for events. Whenever it finds an event, Omnis turns the event into a series of messages (true-false Boolean variables) that describe the event. It then runs a series of procedures, eventually performing the action that changes the state of the application. After performing this action, Omnis waits for another event. The following diagram shows a simplified version of the event loop.

```
Omnis Application

Key, Mouse, or Timer
Event
    ↓
Set Up
Message
Variables
    ↓
Messages
    ↓
Run Field
Procedure → SNA, SNA Do not perform default
    ↓        action, or Do not pass event
Run Window   commands
Control
Procedure
    ↓
Perform Default
Action
```

### Building Event-Driven Procedures

You build your program as a set of procedures (groups of Omnis commands) associated with windows and menus. Everything that happens in Omnis happens within the event loop. As well, whenever an event happens, it usually happens in a particular field in a window. If there is a procedure associated with that field (a field procedure), Omnis executes it; it, in turn, executes other procedures, and so on. Some events, such as closing a window, aren't associated with a field.

You can also tell Omnis to execute a procedure as a part of the loop by making it a window control procedure. You have complete control over the execution of the control procedures, since they are optional, whereas the field procedures are not. After running these procedures, Omnis takes the default action, which changes what's happening on the screen, then waits for the next event.

### Controlling Default Actions

You have a great deal of control over the default action as well. The `SNA` commands (Set Next Action) let you set a specific action for Omnis to perform when it gets to that part of the loop. One of the `SNA` commands, `SNA Do not perform default action`, tells Omnis not to do anything at all here.

### Detailed Event Loop Flow

The following diagram shows the event loop in a bit more detail.

```
                    Queue command
                         ↓
                    Queue event
                         ↓
                       Event
                         ↓
                   Event Queue
                         ↓
              Key, Mouse, or
               Timer Event
                    ↓
                  Event
                    ↓
               Set Up
               Message
               Variables
                    ↓
                Messages
            ↙            ↘
    Messages              Messages (No Table)
     (Table)                     ↓
        ↓                  Run Field
    Run Table              Procedure
    Procedure                    ↓
        ↓                  Run Window         Set window
         ↘                 Control      ←    control
          ↘                Procedure          procedure
           ↘                     ↓
            ↘              Run Library        Set library
             ↘             Control      ←    control
              ↘            Procedures         procedure
               ↘                 ↓
                ↘          Perform
                 ↘         Default Action
                  ↘              ↓
                   →    SNA, SNA Do not perform
                        default action, or Do not pass
                        event command
                               ↓
                        Omnis
                        Application
```

### The Event Queue

The event queue is a list of events that makes each event available in the same order you put it into the queue (first-in, first-out). There are several `Queue` commands with which your procedures can queue events in the event queue. Omnis first checks for direct events, then for events in the event queue. This lets you have a very fine level of control over what happens in your application without having to write complicated procedures.