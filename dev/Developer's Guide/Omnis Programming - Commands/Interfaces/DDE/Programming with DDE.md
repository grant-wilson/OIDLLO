# Programming with DDE

This section provides tips for Windows programmers programming DDE calls to Omnis.

## Initiating a Conversation

Any client wishing to initiate a conversation with Omnis must send a `WM_DDE_INITIATE` message with the Program name given as `Omnis7`. The topic name given in the message must be that of an Omnis 7 library without the `.LBR` extension.

For example, an Initiate message addressed to Omnis to open a conversation might read:

```omnis
WM_DDE_INITIATE   'Omnis7'   'PERSON'
```

The client wishes to start a conversation with Omnis on the topic of `PERSON.LBR`.

### Requirements for Positive Response

For Omnis to respond positively to an Initiate message, the name `Omnis7` must be present in the message.

### Null Topic Requests

It is possible to send an Initiate message to Omnis with the program name `Omnis7` and a null topic. 'Null' in this context means that no value has been given for the topic, i.e., no library name has been supplied. Omnis will respond with a positive ACK message containing the name `Omnis7` and the name of a currently supported Omnis 7 library. Omnis will send one positive ACK message for each library which it supports.

### Invalid Parameters

If any parameter value sent to Omnis as part of an Initiate message is invalid, Omnis will send a `TERMINATE` message to the client.

## Requesting Data from the Omnis CRB

To request data from the Omnis CRB, the field name in the Request message must be a valid Omnis field name as defined in the Omnis file formats. The clipboard format required in the Request message must be `CF_TEXT`.

## Sending Data to Omnis

To send data to Omnis via the Poke message, the field name must be currently valid in the Omnis file formats, and the text type must be one of the supported clipboard formats.