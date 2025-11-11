# Set server mode

Sets up Omnis to act as a DDE server and specifies which DDE commands it will accept.

**Platform:** Windows only

**Parameters:**
- Field requests
- Field values
- Advise requests
- Commands

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set server mode [([Field requests][,Field values][,Advise requests][,Commands])]
```

## Description

This command sets up Omnis to act as a DDE server and determines which DDE commands it will accept. With one or more of the server mode options selected, Omnis will respond to the corresponding commands and demands from a client. If none is selected, server mode is deselected.

All four server mode options have equivalent DDE commands which are described separately: `Accept field requests`, `Accept field values`, `Accept advise requests`, and `Accept commands`.

Irrespective of the mode selected, Omnis will only accept field values and commands when in enter data mode, and accept commands when no procedures are running.

Omnis will only respond to a request to act as a server if the Initiate message from the client contains at least the name of the program, that is, `OMNIS7`. If the client specifies a topic, it must be equal to the Omnis library name without the `.LBR` extension. Omnis responds with the current library name if the client does not specify the topic.

If no options are set, Omnis is disabled as a server except for the System Topic. If Omnis is already a server when the options under `Set server mode` are disabled, one of two things will happen:

1. If the options have been disabled during a reversible command block, then the client sending the Initiate message will get busy acknowledgments until the reversible command procedure finishes. No new conversations can be initiated during this time.

2. Omnis will end the communication by sending the client a Terminate message.

## See also

- `Accept field requests`
- `Accept field values`
- `Accept advise requests`
- `Accept commands`