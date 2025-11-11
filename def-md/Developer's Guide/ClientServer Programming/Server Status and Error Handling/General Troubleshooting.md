Reset cursor

The Reset cursor command resets communication with the server to a stable state.  It clears or empties the
SQL buffer, the error status, and the select table for one or more cursors.
q Reset cursor (Session)

resets the cursors in the session containing the current cursor

q Reset cursor  (Current)
resets the current cursor

q Reset cursor (All)

resets all the open cursors

General Troubleshooting

To ease server troubleshooting, you should completely separate the installation and operation of your server
from Omnis.  Many problems with servers have to do with installation.  See your DBMS and network
installation instructions for guidelines and problem solving.

You should try to connect to the server from your workstation with a DBMS tool of some kind to make sure
the client software, network connections, and server are all functioning before you try to connect to the
server through an Omnis DAM.  This will ensure that you've worked through all the server-related
problems before you run Omnis.

If you have problems connecting to a server, try three things:

