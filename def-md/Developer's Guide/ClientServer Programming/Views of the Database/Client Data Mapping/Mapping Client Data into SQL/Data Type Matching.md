(cid:73)(cid:32) Some remote database systems do not allow bind variables; in these cases Omnis will
behave as though they do, though performance will reflect text substitution overhead.

(cid:112)(cid:32) Generally, using bind variables performs better and is more flexible with respect to data

representation than square bracket notation.  You should use square bracket notation only
when the notation expression evaluates to a part of a SQL statement broader than just a
value reference (such as an entire WHERE clause, for example) or where you know that
simple value substitution is all you need.  This works best for numeric data; strings tend to
cause problems because of the issues with quoting.  You must include quotes when using
square bracket notation, but you don’t need to when using bind variables.  Also, if you are
inserting NULL data into the database, you should use bind variables, since square bracket
notation tends to insert empty strings into the SQL statement, not SQL nulls.  This also
applies to pictures, binary data, and very long text.

Data Type Matching

Omnis converts the data in an Omnis field or variable into the corresponding SQL data type.  Since each
DAM maps to a wide variety of data types on servers, the DAM determines the correct conversion.  See the
appendix DAM Data Type Mappings for details on how each DAM maps SQL data types into Omnis and
vice versa.

