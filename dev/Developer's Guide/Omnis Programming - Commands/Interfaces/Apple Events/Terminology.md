# Apple Event Groups

Apple events are divided by Apple into several categories, or "suites", and this is followed closely by the Omnis grouping. See Apple events in the command list. All applications that claim to handle Apple events must support the four required events: Open Application, Open Documents, Print Documents, and Quit.

In addition to these compulsory events, Omnis supports events in the following suites (Omnis command in brackets, detailed in the Omnis Reference manual):

- Core events (`Send Core event`)
- Database suite (`Send Database event`)
- Finder suite (`Send Finder event`)
- Word Services suite (`Send Word Services event`)

## Terminology

A number of Apple terms have been introduced into Omnis when dealing with Apple events, for example in error messages. However, some Omnis terms have been used to replace System 7 terms where these clash; the word "attribute" is an example.

Initially, the client application starts sending Apple events in order to use the services of the server application. Since Omnis can both send and receive Apple events, it can act as both client and server. Indeed, Omnis can send Apple events to itself, and in this case is both client and server. This is the default for many Omnis commands using Apple events; for example, `Set event recipient` without a parameter sends events from Omnis to itself.

### Source/Target

While the client will initially be the source of Apple events, and the server the target, the server can, in fact, send its response to an event back to the client, in the form of a further event. When this happens the source and target are reversed.

### Recipient

The recipient of an Apple event may be any object that can understand them: a named computer, a file in a server application, a field within that file. As noted above, Omnis can be the recipient of its own events. It can also be the recipient of Apple events created by other System 7 applications, such as Hypercard.

### Recipient Tag

This is a parameter that allows Omnis to store the path to a particular recipient with a name or tag, and so avoid constant re-prompting when using multiple recipients.

### Message/Parameter

Many commands include messages and parameters. For example:

```omnis
Send DataBase event {Set Field ('THERE','HERE')}
```

This Omnis command is a member of the `Send DataBase event` group. The message `Set Field` is selected from an option list, and the parameters are added, if required, in the Message box, including the plain brackets `()`.