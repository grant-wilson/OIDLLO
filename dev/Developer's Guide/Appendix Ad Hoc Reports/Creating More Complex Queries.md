# Creating More Complex Queries

The query line `SU_CODE contains A, begins with B` was introduced earlier, and it was interpreted as:

```omnis
(SU_CODE contains A) OR (SU_CODE begins with B)
```

In the case where you want the connecting logic to be `AND`, a second entry for the field must be created with the `AND` operator between them:

```omnis
SU_CODE contains A AND SU_CODE begins with B
```

To create this query structure:

1. Click on the `SU_CODE` line and select **Copy**
2. Click between the `SU_CODE` line and the next, to create an insert line
3. Select **Paste**
4. Click between the two `SU_CODE` lines
5. Open the Field popup menu and select the **Add AND** option
6. Edit the first `SU_CODE` line to be "contains A"
7. Edit the second `SU_CODE` line to be "begins with B"

## Adjusting Parentheses

To change the positions of parentheses, you select the Boolean operator line and click on the Operator pushbutton for **Promote "<"** or **Demote ">"**. Selecting the `AND` and `OR` line and selecting the `>` and `<` pushbuttons regroups the query so that the logic is:

```omnis
(SU_CODE begins with B AND SU_CODE contains U) OR SU_CODE contains I
```

The resulting table includes `SU_CODE`s with an "I" in them and also includes `SU_CODE`s beginning with a "B" and including the letter "U".

## Query Menu Options

The Query menu contains several options that can be used to make the logical groups within a complicated query clearer.

### Show Structure Only

The **Show structure only** option displays the query as a series of groups linked by the logical operators `AND` and `OR`.

### Do Not Show Indents

The **Do not show indents** option helps when reading long query lines by turning off the indentation of the groups.

### Normalize Query Structure

The **Normalize query structure** option indents the Field list so that logical groups are not ambiguous. You can then translate the query into a mathematical expression by placing a set of parentheses around each group of fields, starting with the most indented set and working out to the margin:

```
Group 1
    AND
    Group 2
        OR
        Group 3
            AND
            Group 4
```

becomes:

```omnis
(Group 1 AND (Group 2 OR (Group 3 AND Group 4)))
```