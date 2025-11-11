# Tables

## Event Variables

The events for a table field operate on two levels. A procedure defined for a table field gets all the events associated with the table, and the fields inside the table get events associated with each field. The boolean variable `#INSIDE` is true when the focus or cursor is within the table and `#LCHANGED` is true if the current line is changed.

### #INSIDE

Read-only boolean variable which is only reported for table fields. `#INSIDE` is true whenever fields inside the table receive messages. It is also true when subsequent copies of these messages are sent to the table field procedure and control procedures. When messages are sent to fields outside the table, `#INSIDE` is false on the table itself.

### #LCHANGED

Read-only boolean variable which is only reported for table fields, and can only be tested on `#BEFORE`, `#BEFORE1`, `#BEFORE2`, `#AFTER` and `#CLICK` messages. `#LCHANGED` is true when `#BEFORE` or `#CLICK` is received (as a result of a tab or click) and the line in the table has been changed. It is also true when `#AFTER` is received and the line is about to be changed, for example, no SNA is generated to avoid the line changing.