# Data Validation and Data Types

Data values must satisfy a logical predicate.

## Data Types

All SQL systems support basic types of data, but not all support the same types of data. There are three issues with SQL data types:

- Type constraints
- Differing types
- Missing types

Type constraints are limits you can impose on data through the data type. Numbers have precision and number of decimal places as part of the ANSI standard, and strings (`CHARACTER` or `VARYING CHARACTER` types) have a size. If all you dealt with was numbers and characters, this would be enough. But there are other data types that the ANSI standard does not provide that most applications need at one time or another. DBMSs either implement these types differently or not at all.

There are several such types:

- Dates, times, and timestamps
- Intervals and unit types
- Codes or enumerated types, including `BOOLEAN` types
- Binary types

All of these types present the application developer with a problem of one sort or another. You may find the type you need in a given DBMS but only as a proprietary feature not available in other DBMSs. Or the type may provide 80% of what you need but not everything. So you again have the choice of using database manager features and losing portability, or being portable and having more work to do in your application.

### Date and Time Types

Most DBMSs have date and time types, but not all provide the same types. Often there is a single date/time type (known as a timestamp) but not date or time alone. You may need to decide how you want to treat data about dates that carries along a time by setting the time to midnight or noon on a consistent basis. If you use date and time types, you should make sure you are using the appropriate types for your purpose.

### Interval and Unit Types

Intervals of time is one kind of unit type. If you subtract two dates, you get a certain number of days, but you can convert this to a certain number of months or hours. The unit of measurement affects the numeric representation. Unfortunately, most database managers don't have a way of storing units or converting between numbers using different but compatible units. Your application will need to maintain the code to do this (again, in templates in order to share the code between applications). You may want to have a separate column to store the unit of measurement for the data. You can then write template procedures to convert units in an appropriate way.

### Codes and Enumerated Types

Codes or enumerated types are types that consist of a finite set of possible values. The most common type is the `BOOLEAN` type, which consists of the set `{TRUE, FALSE}`. Another example is the set of months: `{JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC}`. Most database servers do not have any way to represent this kind of type directly, so you must make a choice of representing them with integers or character strings. If your biggest concern is the size of storage you take up, choose integers; if it is usability, choose strings. For example, the set of months could be done in either of two ways:

```omnis
CREATE TABLE Example (
    month1 INTEGER
        (CHECK month1 BETWEEN 1 and 12),
    month2 CHARACTER(3)
        (CHECK month2 IN ('JAN', 'FEB', 'MAR', 'APR',
                          'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT',
                          'NOV', 'DEC'))
);
```

If you choose numbers, you get better storage usage and faster data validation, but you need to write procedures to translate the numbers into strings and back again in your application template. If you choose strings, you don't have to translate the data, reports come out in English, but you incur more storage and slow down data validation a bit.

### Binary Types

Binary types include the various sorts of blob (binary large object) or picture fields. If you want to store pictures on a server, the database manager must provide support for binary fields. You can also use this type to store any kind of object from an external program.