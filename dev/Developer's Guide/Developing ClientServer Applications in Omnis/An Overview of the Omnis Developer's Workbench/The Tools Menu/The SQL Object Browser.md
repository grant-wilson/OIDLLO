# The SQL Object Browser

When you load the Workbench, Omnis not only displays the Format Browser, it also displays the SQL Object Browser (depending on the Development Shell Preferences you set). This browser lets you start a SQL session and look at and manage SQL objects in that session on a server. See Client/Server Programming for a detailed discussion of sessions.

You can use the SQL Object Browser as a general-purpose database administration tool for your server databases (ORACLE and SYBASE in this version). You can create databases, manage users, and manage the objects those users own. Of course, you have access only to those objects for which the owners have granted you access, unless you have administrator privileges.

## Overview

The browser starts one or more SQL sessions by logging on to a server. The browser displays all the open sessions and (for SQL Server) the databases within those sessions. It also displays the SQL objects for a selected session or database.

You can open the Logon Manager (see The Tools Menu below) from this browser.

## Functionality

You can create new sessions, modify them, or close them. You can manage database users and groups with a window appropriate to the particular server. You can create, modify, rename, and drop SQL objects. Each specific server type may have object-specific commands available, such as making a window from the object.

See The SQL Object Browser for more details.