# Security

Omnis has a built-in system of security levels that lets you provide a measure of security based on passwords for your library. See the discussion of security in Client/Server Programming for a general discussion of the different approaches to application security.

## Security Levels

Omnis security levels let you build a set of up to eight access levels (levels 1-8), as well as a master security level (level 0), each of which may have its own password. When you first create a library, all passwords are empty.

Omnis security levels are unordered. That is, a user that has a particular security level does not necessarily have the access of any other level. Thus security levels define groups of users with access to certain parts of an Omnis library, but there is no necessary overlapping of those groups of users.

The Omnis master user is the only user who can set security level passwords. When you first create a library and load it, you are the master user, and you have no password. You can use the **File >> Password** menu item to give yourself a password (see the section below on Setting up Passwords for details). Once you do that, when someone loads the library through the Format Browser or **File >> Open Library** menu item, Omnis prompts for the password and does not load the library unless you supply the correct password.

The master user can assign passwords to any or all of the eight security levels. You can assign the same password to any number of levels, making those levels equivalent for security purposes. For example, you