# Defining Conditions

You can define several conditions and combine them with the **Found Records Must** logic (see below). A condition consists of three parts:

## Condition Components

### Comparison Field
The field in the file format that you want to compare to a value.

### Operator
The comparison operator (greater than, equal to, and so on). Operators vary depending on the data type of the comparison field.

### Comparison Value
The literal value to which you want to compare the values in the records.

## Comparison Value Behavior

The comparison value field changes with the types of the field and the operator. In some cases, the operator includes a comparison value in its syntax automatically, so there is no value. For example, when defining a condition based on a field of data type `DATETIME` with an operator of "yesterday", this implies the comparison value.

## Adding and Managing Conditions

- Specify a condition by selecting a field and operator from the dropdown lists and entering a value in the entry field, then click on the **Add Condition** pushbutton to add the condition to the list of conditions.
- Repeat the process to add more conditions.
- You can remove a condition from the list by selecting it and clicking on **Remove Conditions**.

## Combining Conditions

You combine the several conditions in the list using the **Found Records Must** radio buttons.