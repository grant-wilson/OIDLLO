Client Interfaces

Besides the events, objects, and client/server interface, Omnis also provides interfaces to outside
applications running on the client through a series of client interfaces such as Lotus Notes, DDE, OLE,
Apple Events, and Publish and Subscribe.  These interfaces may be platform specific.

To interact with DDE (Microsoft's Dynamic Data Exchange software, Windows only), you establish a DDE
channel and use several commands to exchange data:
q Open or close a DDE channel
q Set a DDE channel number
q Request a field
q Request or cancel notice ("advise") when a field changes
q Send a field or command
q Set or clear DDE channel item names
q Set Omnis up as a DDE server
q Send notice of field changes now
q Accept commands, field values, or field or advise requests
q Advise on OK, find/next/previous, redraw

q Set timeout for DDE messages

For Apple Computer's Publish and Subscribe software (Macintosh only), you can
q Publish or subscribe fields or cancel publication or subscription
q Enable or disable automatic publications or subscriptions

For Apple Computer's Apple Events system (Macintosh only), you can
q Enable or disable Apple events
q Build a list of event recipients
q Set, prompt for, use, or cancel an event recipient
q Send Core, Database, or Finder events
q Use Word Services to check text

For Apple Computer's QuickTime, which you can use to play QuickTime movies directly in an Omnis
application, you can
q Load or close a movie
q Control the playback of the movie
q Get or set properties of movies

Lotus Notes (Windows and OS/2 only) is a groupware package from Lotus Development Corporation.
Notes is a client/server application that lets you share data with other users.  It has facilities for electronic
mail, data replication between servers, and data communications.  Omnis provides the following commands
to let you take advantage of a Notes facility:
q Set error field
q Open or close file
q Get information about Notes, the user, fields on forms, available forms, the mail file, or open files
q Make a server path
q Map fields to Notes
q Build a view
q Select, make, copy, mail, or delete a Note
q Write RTF (Rich Text Format)
q Add fields
q Attach and unpack a file

You can also register and call functions in any Windows DLL:
q Register a DLL
q Call an external function in the DLL

