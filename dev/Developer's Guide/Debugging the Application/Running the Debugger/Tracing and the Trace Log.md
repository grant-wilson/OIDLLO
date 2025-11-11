# Stepping Through Procedures

To step through a procedure, you need to be in step mode instead of go/stop mode. Choose the **Debug >> Step** menu item or right-click/option-click on the Go button. The Go button now becomes the Step button. Every time you click on the button, Omnis executes the line at the go point and sets the go point to the next line to execute. If the go point is on a procedure call, the debugger loads the called procedure on the procedure stack and puts the go point at the first line in that procedure.

## Step Over Mode

Instead of **Debug >> Step**, you can select **Debug >> Step Over**. This changes the Go button to Step Over. In this variety of step mode, when the go point is a procedure call, the debugger executes the procedure and puts the go point at the next line in the calling procedure, "stepping over" the called procedure. This can speed up debugging if you have a lot of procedure calls and you know you don't need to see everything that happens in the called procedures.

# Tracing and the Trace Log

Instead of stepping through the code, you can run your procedure but have the debugger display each line as it executes, a kind of animated program execution. This is tracing. To trace through your procedure, get into trace mode by choosing the **Debug >> Trace** menu item or by right-clicking/option-clicking on the Step Over button. The Step Over button now becomes the Trace button. Click on that to trace from the go point. The button now becomes the Stop button, which you click to stop tracing. As with stepping, when the current line calls another procedure, you trace into that procedure.

## Trace Log

The trace log maintains a record of each line the debugger executes in trace or step mode. You open the log with the **Options >> Open Trace Log** menu item. You can print or clear the trace log. When you double-click on a line in the log, the debugger highlights that procedure line.

You can specify the maximum number of lines in the log in the **Max lines** entry field (by default, it is 200). When the log contains that many lines, it throws away lines at the beginning as it logs additional lines.