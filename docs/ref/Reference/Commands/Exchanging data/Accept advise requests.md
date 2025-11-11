# Accept advise requests

This command enables or disables responses to request advice messages from DDE clients when Omnis is acting as a DDE server.

**Platform:** Windows

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```
Accept advise requests [(Accept)]
```

When the `Accept` option is selected, Omnis will respond to an Advise request message specifying a valid field name by repeatedly sending the field value to the client at appropriate times. 

If this option is disabled, all conversations with Advises in force will be terminated unless the command is part of a reversible command block.

**Examples:**

```omnis
Accept advise requests (Accept)
; remember to check the Accept box
```