# DDE Communication

## Send Advises Now

Omnis advises the client programs of all the field values for all the fields for which it has received Advise requests in the order the client requested the values.

## Message Timeout

Omnis waits a specified length of time for responses to messages sent to other programs (default value of 30 seconds).

## Set Advise Options

You use the Set advise options to specify events that cause Omnis to send values to a client (in addition to an active request, as above):

### Find/Next/Previous

Omnis sends the requested advise values on Find, Next, Previous, or Clear.

### OK

Omnis sends the requested advise values when an Enter data or Prompted Find command ends with an OK event.

### Redraw

Omnis sends the requested advise values when it redraws.

## Printing Reports to a DDE Channel

You can send reports to an open channel either by selecting Channel in the Report Destination hierarchical menu or by issuing a `Send to DDE channel` command. Each use of the command adds a field name to an internal list so that when you print the report, each field in the record section goes to a corresponding field in the server.

This procedure exports a report to a DDE channel using the tab-delimited format:

```omnis
Set DDE channel number {2}
Open DDE channel {Omnis 7|CLIENTS}
;  Check flag etc
Send to DDE channel
Set export format {Delimited (tabs)}
Set report name DDEReport
Clear DDE channel item names
Set DDE channel item name {Name}
Set DDE channel item name {Address}
Set DDE channel item name {Telephone}
Set DDE channel item name {Town}
Print report
Close DDE channel
```

## The System Topic

You must set up the server mode for Omnis to respond as a server. But DDE has a special feature that is an exception to this: the system topic. This is a tab-delimited `CF_TEXT` document containing several generic items. Whatever server mode Omnis is in, when an Initiate message contains the name of the system topic, Omnis will always accept requests to act as server.

Omnis responds to any one of the four following items under the system topic:

### SysItems

Omnis returns a list containing the three items below in a Data message.

### Topics

Omnis returns the name of the current library if there is one, otherwise a blank is returned.

### Formats

Omnis returns a list of the clipboard format numbers which can be implemented.

### Status

Omnis returns a DDE data item with one of the following strings, indicating Omnis's current state:

- Topic open
- You have control status message
- No control status message
- Enter data
- Prompted find
- Import data

If Omnis is in Enter data, Prompted find or Import data mode, then the appropriate status is returned. If the client requesting the status has DDE control, Omnis sends the status message "You have control". If no