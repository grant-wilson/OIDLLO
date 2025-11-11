# Multi-line Search Logic

With long search formats using several lines, it is important to understand how the logical grouping is interpreted.

## Rules

- Adjacent lines without `AND` or `OR` are treated as groups, and within each group the lines are evaluated in the order in which the comparison fields appear in the File Format
- Within each group, the lines are assumed to be connected by `AND` unless they start with the same comparison field and a comparison type of equal to, begins, or contains
- Calculated lines are evaluated last in the group and are assumed to be connected by `AND` logic

## Examples

### CITY equal to 'MIAMI' OR 'NEW YORK'

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| 1 CITY | = | MIAMI |
| 2 CITY | = | NEW YORK |

Because each field is the same and the comparison is Equal to, the connecting logic is `OR`.

### TITLE equal to 'Secretary' AND SALARY greater than $10,000

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| 1 TITLE | = | Secretary |
| 2 SALARY | > | 10000 |

Because the comparison fields are different, you don't need to put in the `AND` between the lines.

### CITY equal to MIAMI AND (TITLE='MANAGER')

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| 1 CITY | = | MIAMI |
| 2 | CAL | TITLE='MANAGER' |

The second search line is a calculation, so the connecting logic is assumed to be `AND`.