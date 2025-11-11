SELECT
select_statement ::=

SELECT [ ALL | DISTINCT ] { value_expression_comma_list | * }
from_clause
[ where_clause ]
[ group_by_clause ]
[order_by_clause ]
[FOR UPDATE ]

The SELECT statement is the basic query statement in Omnis SQL.  It by-and-large matches the ANSI
SELECT statement except in certain details.

One missing element is the having clause, which in Omnis SQL is part of the group by clause instead of
being a separate clause in the select statement.  That is, in Omnis SQL you cannot have a HAVING clause
separate from the GROUP BY clause.

The FOR UPDATE clause initiates special locking for the records in the query.  When you fetch a row from
a cursor containing a SELECT statement with a FOR UPDATE clause, Omnis locks the row for update.
One of three things can then happen:
q You update the record with an UPDATE ... WHERE CURRENT OF cursor_name (see below), which

on completion unlocks the row

q You fetch another row, which releases the lock on the previous row and locks the current one
q You terminate the transaction, which releases all locks

