# Modeless Enter Data versus Enter Data Mode

In Omnis applications that use only Omnis data files as opposed to the client/server interface, Omnis needs to ensure that two users cannot edit the same record. It does this with enter data mode, a style of window behavior that forces procedures to activate controls on the window to allow data entry. Omnis provides special pushbutton controls (Edit, Insert, Find, and so on) in this mode of data entry and also installs a Commands menu with these commands when a user opens the window.

Client/server applications, however, have transaction management built into the server and do not require this extensive, client-side locking management. When prototyping for client/server applications, you should instead choose modeless enter data, an alternative style of window behavior that leaves all fields enterable at all times, subject to the attributes of the field. You need to code the SQL to query, insert, update, or delete rows from the server as procedures on the appropriate window controls.

## Options

**Modeless enter data**  
Creates a modeless window instead of an enter data mode window.

**Show commands menu**  
Installs the Commands menu for this window.

> **Note:** If you leave **Modeless enter data** disabled and enable **Show commands menu**, you should be familiar with Omnis data file and enter data mode processing. See the appendix on Omnis Data Files for details on these topics.