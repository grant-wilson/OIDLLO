# Validation and Rules

Validation is the process of making sure your data is correct before storing it or using it further in your application. You implement validation as a sequence of rules, generally with conditional statements that test some combination of values with a logical test. Client/Server Programming discusses the concept of validation in detail; this section gives you some guidelines about procedures for validation.

## Organizing Rule Procedures

Generally, you should encapsulate your rules in procedures, then call the procedure to test the rule. Where you put the rule procedure depends on its scope in your application:

- Rules that apply to a single field belong with the field in the field control procedure
- Rules that apply to a group of fields belong with the group in the window control procedure
- Rules that apply to a group of fields spanning multiple windows belong in a menu procedure
- Rules that apply to a package (see Procedure Packages) belong with the package in a menu procedure
- Rules that apply to another procedure (something like an Insert or Update procedure, for example) belong in the same window or menu as that procedure

## Best Practices

**Note:** For readability and maintainability, you should place each rule in a separate procedure. You can then build wrapper procedures that call several rule procedures to validate several rules at a time, as for an Insert or Update.

Many relational databases now let you build rules and validation for database data into the database, and the rules execute on the server. Often using such facilities will both improve performance and centralize rule checking between applications that share the same database. See Client/Server Programming for more information.