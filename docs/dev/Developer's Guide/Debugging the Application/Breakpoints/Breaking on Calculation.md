# Breaking on Calculation

You can also create a field value breakpoint with a calculation. For example, to stop a procedure when a local variable `LV_Lines` becomes equal to the number of lines in list `FV_List`, the calculation is entered as:

```omnis
LV_Lines=lst(FV_List,#LN)
```

The **Break On Calculation** menu item in the Field menu sets the breakpoint and the following line, **Set Calculation**, lets you enter the calculation. The debugger treats the calculation value as a Boolean value where zero corresponds to No and anything else corresponds to Yes. The debugger breaks when the calculation evaluates to Yes, with a qualification: the break happens only when the calculation changes from No to Yes. This means that if the calculation is always Yes, the break never happens; it also means that the break only happens when the change from No to Yes occurs, not every time the calculation evaluates to Yes.

For example, you can use a calculation break with the following to ensure that the local variable `LV_Number` never goes out of range 10-20:

```omnis
(LV_Number<10)|(LV_Number>20)
```

Each field can have one calculation breakpoint. There is no requirement that the calculation refers to the field.

Breaks on calculation are marked with "C" in values lists.