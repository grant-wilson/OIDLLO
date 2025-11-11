# Using Multi-line Search Logic

When a search that makes more than one comparison or calculation is defined, multiple lines are used. For example, you may want to print records of your clients who live in New York or Washington and spend more than $10,000 per year on your products.

The search for this is:

```omnis
FIELD            MODE    VALUE/CALCULATION

1 TOWN           =       Washington

2
                 OR

3 TOWN           =       New York

4
                 AND

5 ACC_TOT        >       10000
```

## Entering AND or OR Operators

To enter an `AND` or `OR` operator on a search line:

- Click on the blank line
- Select `AND` or `OR` from the Mode box

The evaluation of multi-line search logic is discussed in more detail later in this chapter.