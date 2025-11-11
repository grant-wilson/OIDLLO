# Branch Commands

The `If` command lets you test the flag, a calculation, or a Cancel event. The `Else` command lets you take an alternative action when the `If` evaluates to false. The `Else if` command lets you have a series of tests. The `End if` command terminates the `If` command.

## Simple Flag Test

A simple test of the flag looks like this:

```omnis
If flag true
   Call procedure STARTUP/50
End if
```

## Sequential Value Checking

You can do a sequential checking of values using a calculation expression:

```omnis
; Choose action on value of field LV_Tour_Country
; and LV_Tour_Duration

If LV_Tour_Country='USA'
   ; tour within USA
   Call procedure Tours/50
Else If LV_Tour_Duration<21
   ; tour is foreign and less than 3 weeks
   Call procedure STARTUP/51 {LV_Tour_Duration}
Else
   ; tour is foreign and >= 3 weeks
   OK message {'You will need a visa for this tour.'}
End If
```