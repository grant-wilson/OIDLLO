# DDE Control and Status Messages

When a program has DDE control, Omnis sends the status message "No control". Alternatively, the data message will contain an item indicating that Omnis's status is busy.

## Enter Data Variables during DDE

If a message to set an Omnis field value is received during Enter data with control, then two additional Enter data values for `#EM` and `#ER` are sent to the control procedure.

### #SENT - Data Update Indicator

`#SENT` is the message variable used to indicate that data has been updated via a DDE link. It maps to `#EM=8`.

### #ER=8 - New Field Value Receipt

This Enter data result value reports the receipt of a new field value via a Data or Poke message from another program. `#EN` is set to the Omnis field name referred to in the incoming message, and `#EF` to the Omnis field number, if the field is on the top window. If it is not, `#EF` is zero. `#ER=8` then generates the `#EM=8` message.

### #EM=8 - Value Transmission

A value has been sent via a Data or Poke message. `#EN` takes the name of the data item contained within the message, i.e. the other program's reference name for the values being transmitted. `#ER` is recalculated as 1000 + the Omnis field number, returning activity to the data field which was current before the message arrived. `#EF`, the field number of the current data field, is 1000 + the channel number for the message, or 1000 if the message was received by Omnis as a server.

`#EM=8` is equivalent to `#SENT=1`.

## Monitoring DDE Input

When field values are received, a control procedure monitors the DDE input as follows:

- **`#ER=8`**: Have received a field value, with `#EN`=Omnis field name and `#EF`=Omnis field number

- **`#EM=8`**: Have received value for field `#EN`, with `#EN`=data item name, `#ER`=1000+Omnis field number, and `#EF`=1000+channel number

- **`#EM=3`**: Data has just been entered with the field number `#EF` and the field name `#EN`

- **`#EM=2`**: About to enter data into field number `#EF` with name `#EN`

- **`#ER=1`**: Waiting for data entry at field number `#EF` with name `#EN`, with `#EN`=Omnis field name and `#EF`=Omnis field number

## Message Validation

If the Data or Poke message does not contain a valid Omnis field name, then Omnis rejects the message. The data item name need not correspond to an Omnis field name on the enter data window for the message to succeed, but if the field is visible on the window, then there is an automatic redraw.

## Control Procedure Example

This example control procedure detects the arrival of a particular field and triggers an Update: