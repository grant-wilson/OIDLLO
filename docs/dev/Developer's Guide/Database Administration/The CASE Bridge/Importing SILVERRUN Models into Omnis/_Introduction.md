# Installing the CASE Bridge

To install the CASE Bridge:

- Place the CASE Bridge library in any folder or directory on your system

- Install the files `O7M_EXP.RTP` and `O7M_IMP.RTP`, which contain export and import parameters, in your SILVERRUN folder or directory

- Install the file `OMNIS7.TYP` in the DBMS Types folder or directory, which is below your SILVERRUN folder or directory

## Importing SILVERRUN Models into Omnis

The CASE Bridge can import SILVERRUN data models through a sequence of steps. First, you need to build your data model. See the SILVERRUN documentation for more information about using SILVERRUN.

> **Note:** You should use a relational model, not a full entity-relationship model, for importing into Omnis. The entity-relationship model has many features that a relational database does not, and the model makes use of many semantic features that you represent with additional relational tables and attributes. You should produce a relational version of your model that contains only tables, columns, and indexes before importing it into Omnis. The CASE Bridge will ignore all the semantic options and will not produce a complete relational database from the entity-relationship model.

Make sure that all tables, columns and indexes have coded names. The CASE Bridge uses coded names as the names to export to Omnis. You may either type them or use the **Schema >> Generate Coded Names** command.