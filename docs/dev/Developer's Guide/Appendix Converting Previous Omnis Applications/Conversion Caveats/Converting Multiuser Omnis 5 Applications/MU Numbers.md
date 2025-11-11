# #CLIST

`#CLIST` is now a string field, so you will need to change comparisons such as `If #CLIST=1` to `If #CLIST='#L1'`.

## Button Areas

Omnis 7 detects clicks on a higher numbered button area in preference to a lower numbered button area. This means that you must renumber overlapping button areas if they are to work in the same way as in Omnis 5.

## Control Procedures and #CLOSE

In Omnis 5, some applications had control procedures that trapped `#CLOSE` and did the following:

```omnis
If #CLOSE
   {Code to close window and
   other housekeeping activities}
End If
```

This apparently worked. In Omnis 7 you must cancel the `#CLOSE` event with an SNA (do not perform default action) command in order to execute the 'housekeeping' code on the intended window.

## MU Numbers

If you deploy your application with the standard system of one workstation per one serial number, you will find that the `#MU` numbers assigned to users jump from 1 to 513 to 1025 and so on. Omnis 7 assigns each