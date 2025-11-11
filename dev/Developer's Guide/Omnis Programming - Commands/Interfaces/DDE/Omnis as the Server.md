# 240. Trap DDE Changes

```omnis
; This is the Window Control Procedure

If #SENT & (#EN='ADDRESS')
   ; Last field has been sent
   Update files
   SNA perform a Cancel
   Redraw window
End If
```

The control procedure traps each DDE event (`#SENT`) caused by the incoming field values. The fields are sent in the order they were requested, i.e. `TEL`, `NAME`, `ADDRESS`. When the `ADDRESS` field has been received, the control procedure updates the files and cancels Enter data mode. The example is an interesting way of transferring data from one Omnis library to another, and can be driven from the server library by using the `Send advises now` command to specify when to send the field values.

## Omnis as the Server

When Omnis is to act as the server, the server mode must be specified by using a procedure command such as `Set server mode`. By default, Omnis accepts all commands and data from a DDE client. Under some circumstances the number of DDE messages can become too large for the Omnis message queue, and you may have to increase the size of the queue by putting an entry in `OMNIS.INI`:

```
MessageQueueSize=32
```

Omnis accepts these DDE commands:

### Accept advise requests

Lets Omnis respond to a client program with values of requested advise messages.

### Accept field requests

Omnis responds to a Request message specifying a valid field name by sending the field value to the client program.

### Accept field values

Omnis responds to a Poke message specifying a valid field name by setting the value of that field to the value transmitted by the client program; the CRB stores the value, and if it is a field on the top window, Omnis redraws that window. Values are stored in the current record buffer and if the relevant field is on the top window, Omnis redraws it.

### Accept commands

Omnis will execute a command string sent by the client program.

> **Note:** Whenever `Accept field values` or `Accept commands` is enabled, either as an option under `Set server mode`, or by enabling or disabling the appropriate command, Omnis will process the `Take control` command from the client. All conversations are terminated when the Omnis library is closed.