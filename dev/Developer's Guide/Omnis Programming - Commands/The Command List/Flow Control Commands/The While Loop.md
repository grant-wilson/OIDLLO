# The While Loop

The While loop tests an expression at the beginning of a loop. The `While` command may not run the code block at all if the expression is false immediately. You would use a `While` command when you want to loop while an expression is true and you don't need a counter (see For Loops below).

For example, to raise an integer to an integer power, you can repeatedly multiply the object by itself:

```omnis
Parameter PAR_Base (Long integer)
Parameter PAR_Exp (Long integer)
Local variable LV_Result (Long integer)=1

While PAR_Exp>0
   If mod(PAR_Exp,2)<>0 ; exponent is odd
      ; multiply base by result
      Calculate LV_Result as PAR_Base*LV_Result
   End If
   ; square the base and reduce the exponent
   Calculate PAR_Base as PAR_Base*PAR_Base
   Calculate PAR_Exp as PAR_Exp/2
End While
```