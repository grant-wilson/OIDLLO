# Procedure Packages

Using object-oriented design techniques can help you to organize your procedures and keep them simple, self-contained, and easy to modify. In object-oriented design, you first classify the objects in your system into types of objects: classes. You then associate data and procedures with the appropriate classes, encapsulating the class and its behavior in a single unit.

## Benefits of Object-Oriented Design

This approach makes the procedures more cohesive, since they deal only with the specific, well-defined functions associated with the kind of object. Usually, you will find that you don't have to duplicate as much code because you've put it in a single place associated with the object, and you can ensure that code changes do not affect other parts of a library or application. Also, each individual procedure tends to be a lot less complex.

## Trade-offs

On the other hand, this approach results in a large number of procedures and increases the number of procedure calls in the system, which in turn leads to increasing navigation through the code in the debugger and a potential performance decrease due to the large number of `Call procedure` commands.

## Practical Example

For example, if your application has several features (windows, commands, and so on) relating to customers, you could organize all the features into a single menu object, `M_CUSTOMERS`, and a single file format, `F_CUSTOMERS`. You could then place all the procedures in the system that write to fields in that file format in the `M_CUSTOMERS` menu (aside from the specific window field procedures for entering data into the fields). Then wherever you need to refer to a customer, you call procedures in that menu to process the data.