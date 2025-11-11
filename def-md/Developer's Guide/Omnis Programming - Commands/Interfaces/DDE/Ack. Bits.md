If (#SENT)&#EN='C_FIRSTNAME'

OK message {Got first name}

Update files

SNA perform a Cancel

End If

Ack. Bits
When Omnis sends a Data message as server, the fAck bit is set which requests the client to send an
acknowledgment.

When receiving Data messages as a client, Omnis sends an acknowledgment if requested to do so by the
incoming fAck bit set in the incoming Data message from the server.  These acknowledgment bits are used
by Omnis to determine the value of the flag after DDE commands.

Omnis as server returns a busy message when it is running procedures, printing reports or running a menu
option.  This happens when field values are requested, poked or commands sent.

As a client, Omnis returns a 'busy' Ack when running a procedure, printing a report, or executing a
standard menu option.

Omnis will never return a 'busy' Ack message in response to data which is the result of a Request message
because Omnis will be waiting for the response.

