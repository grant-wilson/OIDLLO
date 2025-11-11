# Logical Validation and Integrity Constraints

Some requirements for data validity go beyond simple data type constraints. The ANSI SQL extensions give you the power of SQL expressions in expressing these rules, which SQL calls integrity constraints. If your chosen database manager software implements SQL constraints, you can easily implement logical constraints in the database. This is preferable to the alternative, which is to code the constraints into application template procedures. You can either code the SQL expressions into your application, or you can use native Omnis expressions to validate the data you bring over from the server.

## Example: Constraints in F_BOOKINGS Table

For example, in the `F_BOOKINGS` table, the `B_CUST_ID` field must refer to the `F_CUSTOMERS` `C_CODE` field, the primary key of that table. Also, the `B_TOT_PRICE` field must be (as a policy matter) between $50 and $5,000.

### SQL Implementation

In standard SQL, you can express these two constraints as follows in the `CREATE TABLE` statement that creates the `F_BOOKINGS` table:

```sql
CREATE TABLE F_BOOKINGS (
    B_DATE TIMESTAMP,
    B_AG_ID VARCHAR(4) REFERENCES F_AGENTS(AG_ID),
    B_TO_ID VARCHAR(4) REFERENCES F_TOURS(TO_ID),
    B_CUST_ID VARCHAR(6) REFERENCES F_CUSTOMERS(C_CODE),
    B_SIZE SMALLINT,
    B_TOT_PRICE FLOAT(2)
        CHECK (B_TOT_PRICE BETWEEN 50 and 5000),
    B_PAID SMALLINT,
    PRIMARY KEY (B_AG_ID, B_TO_ID, B_CUST_ID)
)
```

### Database Procedure Implementation

Alternatively, you could code a procedure, rule, or trigger in ORACLE or SYBASE to enforce the constraint with a simple expression, taking a real number as a parameter:

```sql
CheckPrice(price)
```

### Omnis Procedure Implementation

Finally, you could code a simple Omnis procedure to correct the value up or down.