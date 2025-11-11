# DDE Integration Examples

## Basic Application

```omnis
Sub MAIN

Shell "OMNIS7.EXE  \O7\DDE\DDE2.LBR"

; Wait for Omnis to start

For x = 1 to 1000

Next

Beep

ChanNum = DDEInitiate("OMNIS7", "DDE2")

Print ChanNum

Print DDERequest$(ChanNum, "C_FRSTNAME")

DDEExecute ChanNum, "Next"

Print DDERequest$(ChanNum, "C_FRSTNAME")

DDETerminate ChanNum

End Sub
```

**Important:** Remember to put OMNIS on the PATH to ensure that it can be found by Windows.

## DDE with ToolBook

ToolBook is an application modeled on HyperCard that you can use to front-end Omnis data with DDE.

### Reading an Omnis Field Value

The script for reading an Omnis field value is:

```omnis
GetRemote "C_COMPANY" application "Omnis7" topic "DDE2"
```

### Sample Scripts

```omnis
To handle buttonUp

SetRemote "C_COMPANY" to text of field COMPANY application "Omnis7" topic "DDE2"

executeRemote "Open window W_TEST" application "Omnis7" topic "DDE2"

executeRemote "Next" application "OMNIS7" topic "DDE2"

getRemote "C_FRSTNAME" application "OMNIS7" topic "DDE2"

put it into text of field GOTTEXT

end buttonUp
```