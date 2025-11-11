# Security

Omnis gives you several ways to implement security, including rule checking and security levels for menus.

> **Note:** As with validation, most DBMS software provides a set of security features. You should use these to the maximum extent possible; security in the database usually involves far less coding and is more centralized than a single library or application. You can resolve most security issues with SQL views, SQL access privileges (`GRANT` and `REVOKE`), and database logon security (logon passwords). You can also use stored procedures on the server to enforce security rules. See Client/Server Programming for more information.

There are some ways to design libraries to add another level of security. You should do this only if you need to, because it is easier to get around client-level security, and it adds to the complexity of your application programming, reducing readability and maintainability. For example, your code might easily have a mistake that allows someone to see data they shouldn't, or users could use other tools that access the server database to bypass your application-level security.

Many of the techniques for managing security in a library are specific to the type of library you are building and also to the type of security you need to put in place. Some systems may simply require that other users cannot see the records you enter. Other systems may require that you can view and edit columns 1 to 5 while another user can only use columns 1 to 4. The best way to handle this is to put the appropriate views in place in your SQL database, but if this isn't possible, you can do it through application design.

## Security Models

There are two fundamental security models:

- Object permissions
- Security levels

### Object Permissions

ANSI SQL implements a standard object-permission security system. When you create objects (tables, columns, and views, as well as system-specific objects), you associate them with an owner of some kind. That owner then grants access to the object to other users or to `PUBLIC`. When you logon to the database server, the user name and password you use determines the set of objects you can see. Some recent databases such as ORACLE7 add an intermediate group level that lets you grant permissions to a group of users. Permissions for SQL include `SELECT`, `INSERT`, `UPDATE`, and `DELETE` plus any server-specific permissions (`ALTER`, `DROP`, and so on).

#### Designing a Permission-Based System

To design a permission-based system:

- Identify the objects in your system (tables and views in the database; windows, menus, reports, and file formats in the client application)
- Identify the users or groups of users
- Map the users to the objects using the available permissions
- Build access to the permissions for the client application to determine permissions for client objects
- Build any additional permission data to complete the permission profile for client objects

### Security Levels

A security-level system associates security levels with users and with objects. The security levels have an order (for example, Ultra Secret, Top Secret, Classified, Unclassified), and a user at a particular level can see all objects at that level or below. For example, a user with Top Secret clearance could see all Top Secret, Classified, and Unclassified objects, while a user with Unclassified clearance could see only Unclassified objects.

#### Designing a Security-Level System

To design a security-level system:

- Identify the security levels
- Associate security levels with each client and server object
- Associate security levels with each user or group of users
- Implement security-level checking in the database (with stored procedures, for example) and in the client application (with procedures)

> **Tip:** It's generally a good idea to have separate user names for each real user of the server rather than having group user names that multiple users share. This lets you use the server database auditing facilities for tracking who is using what resources in the database, either for security reasons or for performance analysis or similar reasons.

## Omnis Library Security

Omnis library security (see the section on using Omnis passwords through the **File > Password** menu item in Password Access) implements a form of security-level access, though the levels have no order. You have up to eight separate groups, each with its own password, and you can automatically restrict access to menu items by groups. You also have access to the security group information with the `#UL` variable (user level) for the current library and the `$userlevel` dot notation expression for each library (see the section on dot notation in Omnis Programming—Data Structures for details).

## Implementing System Security

You can design your system security around one or all of these security approaches. You can implement SQL security, then implement Omnis security around your menus using user levels, then add security levels based on the user levels. You could also build a complete security system yourself, maintaining the tables of permissions or levels in a server database with a separate DBA client application for maintaining the security data.

> **Important:** Bear in mind that client-level security is always less strong than server-level security, so the extent to which you can make use of SQL security or stored procedures for maintaining security strongly determines the level of real security in your system.