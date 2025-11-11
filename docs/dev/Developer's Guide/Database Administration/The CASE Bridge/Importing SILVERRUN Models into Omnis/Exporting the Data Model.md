# SILVERRUN Integration

## Assigning Domains to Omnis Base Types

Select **Project >> Domains** and modify each domain to assign it to an Omnis base type.

Usually when you build a SILVERRUN data model, you use the base types of a target DBMS such as ORACLE or SYBASE. This lets you generate the SQL to create the tables at the push of a button (or a menu item). The above instructions let you change the types to Omnis base types. You can simplify this by using domains and the SILVERRUN import tool.

### Simplified Workflow Using Domains

- Design a set of domains, then assign DBMS base types to them
- Export both the domains and base types
- Manually modify all domains to Omnis base types
- Export both the domains and base types

From then on, whenever you want to assign domains to either DBMS or Omnis base types, you just import the appropriate set of domains and base types. You can streamline the import procedure by saving an import parameters file that just imports domains and base types; see the SILVERRUN documentation.

## Exporting the Data Model

The SILVERRUN export tool exports the information in the data model into six text files containing information about the different SILVERRUN objects (tables, columns, indexes, and so on). All the files have the same name but a different three-letter file extension.