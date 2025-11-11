# Many-to-Many Relationships

Many-to-many relationships require a separate table comprising the primary keys of the related table. For example, take the relationship between customers and tours. Several customers may book places in a tour, and each tour consists of several customers. The Customers table represents the customers; the Tours table represents the tours; and the Bookings table represents the many-to-many relationship between them.

The Bookings table consists of the primary keys from the Customers and Tours tables (`To_ID` and `Cu_ID`) plus additional attributes describing the booking. Each part of the primary key of the Bookings table is thus a foreign key mapping to the key in one of the related tables.

After constructing your tables with their primary and foreign keys, add in the rest of the columns to contain the rest of the information in the tables. When you've added all the information you can think of, it's time to consider whether you need to further normalize your data.

# Normalization

Database normalization is the process of reducing the redundancy in your design to the point where you can be guaranteed that a value exists in only one place (aside from representing the relationship information in foreign keys, of course). You do this so that client applications don't need to worry about putting the data in multiple places; designs that force clients to do this are particularly error prone. You should find that, if you have designed your database so far around things and processes and relationships, your database is already normalized. Redundancy of this sort comes from dependencies, relationships between data, that you have not represented with keys and tables.

## Normalization Rule

To normalize your data, follow this rule:

> No column should depend on any other column except for the entire primary key

This rule has a couple of parts. "Depend" means that changing the value in one row means changing data in other rows as well. First, if your primary key has more than one column, no subset of those columns should also be a key (no overlapping keys, in other words). Second, none of the columns that are not part of the key should have any relationship to one another. That is, you shouldn't have to describe any special constraints between columns that aren't part of the primary key.

If you violate this rule, you will find that data crops up in more than one place in a table or that your application needs to worry about enforcing constraints unnecessarily.

## Resolving Normalization Violations

To get rid of any constraints that violate the rule, break the table up into parts with the dependent columns becoming part of the primary key of the new table. For example, say you started your tours database design with a single tours table and no travel agent information. You then added travel agents into the database by adding columns to the Tours table (agent name and address). After completing the initial design, you look at the relationships between the columns in the Tours table and realize that an agent can have several tours, and hence the agent address column depends on the agent name column as well as on the primary key. This violates the normalization rule, resulting in duplication of the address in rows with the same agent name.

| ID | Name          | Country  | Ag_Name          | Ag_Addr1     | Ag_City |
|----|---------------|----------|------------------|--------------|---------|
| 1  | Samaki Beach  | Kenya    | World-Wide Tours | Safari House | London  |
| 4  | Smugglers Bay | Jamaica  | World-Wide Tours | Safari House | London  |
| 8  | Siafu Safaris | Tanzania | World-Wide Tours | Safari House | London  |