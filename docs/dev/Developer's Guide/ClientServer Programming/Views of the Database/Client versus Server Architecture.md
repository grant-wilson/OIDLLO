# Views of the Database

Having logged on to the server, what next?

## Client versus Server Architecture

This section presents the client architecture from the data perspective as opposed to the object perspective. There are three architectural levels of a client/server database: physical schema, conceptual schema, and user views.

```
User View 1    User View 2    User View 3    User View 4
                              |
                    Conceptual Schema
                              |
                      Physical Schema
```

The **physical schema** is the physical storage layout, such as the Omnis data files or a DBMS file scheme. The **conceptual schema** is the logical structure of the database as a whole. In a relational database, this schema consists of the tables and views of the database. The **user views** are the individual views each application has of the conceptual schema. In client/server computing, the server is concerned with the physical and conceptual schemas while the client sees only the user views of the database.

> **Note:** The SQL view is a query that you can treat as a kind of virtual table defined in the conceptual schema. The idea comes from the architectural user view; instead of being defined in the application, however, SQL defines the view in the conceptual schema and makes it available to all applications. You can use SQL views to simplify your mapping of application user views to the SQL conceptual schema.

### Multiple Application Views

Any given application may have multiple, overlapping views of the database; a set of applications may share views. In an environment with multiple databases, you might have views of different databases and conceptual schemas. Each conceptual schema corresponds (usually) to a data dictionary that describes the database. The section below on accessing information from the server data dictionary describes how Omnis commands access this information.

Moving to the user view level, you can conceive of your application as a set of user views as well as a set of windows, menus, and reports. Thinking of the application in this way clarifies the structure of data and its connections to the database server.

```
Direct Marketing Application    Travel Agent Application
Tour Management Application     Accounting Application
                    |                      |
        Marketing Contact Database    Tours Database
                    |                      |
              ORACLE.DB1                TOURS.DF1
```

### Omnis Client Data Dictionary

Recalling the Omnis architecture described alongside, the CRB contains all the file formats and other variables that an Omnis library uses. If you define the user views of the database as file formats, they become part of the CRB and form a comprehensive data dictionary for the application. You can then use Omnis commands to map data from the server into the CRB views in a straightforward, easily maintained manner. See the section below on Omnis File Formats for details on defining the Omnis client data dictionary.

### SQL Views Example

The server database, depending on the features provided, may present you with an intermediate view of the data defined in a set of relational views. For example, a database administrator could create a SQL view of a couple of private tables with the following SQL statement:

```omnis
CREATE VIEW AgentView (AgentID, AgentName, TourID,
    TourName, TourCountry, TourPrice) AS
SELECT a.ID, a.Name, t.ID, t.name, t.country, t.price
  FROM Agents a, Tours t
 WHERE a.ID = t.Ag_ID
```

Having created this view, the database administrator grants select access on the view to the user who logs on to the server through the application. This means that the user can see the data by selecting from the view but can't see the underlying tables, which are private.

Given this strategy, the application designer would create a file format, `F_AgentView`, with the following fields:

```omnis
File format TRAVEL.F_AGENTVIEW

AGENTID      Short number 0 dp
AGENTNAME    Character    20
TOURID       Short number 0 dp
TOURNAME     Character    30
TOURCOUNTRY  Character    20
TOURPRICE    Short number 2 dp
```