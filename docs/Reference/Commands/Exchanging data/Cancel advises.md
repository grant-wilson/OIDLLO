# Cancel advises

Cancels one or more Request advises from the current DDE channel when Omnis is operating as a DDE client.

**Platform:** Windows

**Parameters:**
- `field-name` (optional) - The name of the field for which to cancel Request advises
- `All channels` (optional) - Cancels Request advises on all channels

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Cancel advises [field-name] [(All channels)]
```

## Description

This DDE command is used when Omnis is operating as a client. It cancels one or more Request advises from the current channel.

If no field name is specified, all Request advises to the current channel are canceled. If a field name is specified, only the Request advises to the current channel that refer to that field name are canceled.

The command is addressed to the current channel only. If the current channel is not open, an error occurs. However, no error occurs if there are no Request advises commands to cancel.

If the `All channels` option is selected, Request advises on all channels are canceled. There is no need to use a `Cancel advises` command before a `Close DDE channel` command.

When Omnis issues a `Request advises` to a DDE server, Omnis is effectively saying "notify me if this value changes and send me an update". The `Enter data` command must be running to allow incoming data to pass through, and the `#SENT` condition indicates when the data arrives in your control procedures.

**See also:** `Request advises`