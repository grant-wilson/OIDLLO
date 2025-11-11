# Client Interfaces

Besides the events, objects, and client/server interface, Omnis also provides interfaces to outside applications running on the client through a series of client interfaces such as Lotus Notes, DDE, OLE, Apple Events, and Publish and Subscribe. These interfaces may be platform specific.

## DDE (Dynamic Data Exchange)

To interact with DDE (Microsoft's Dynamic Data Exchange software, Windows only), you establish a DDE channel and use several commands to exchange data:

- Open or close a DDE channel
- Set a DDE channel number
- Request a field
- Request or cancel notice ("advise") when a field changes
- Send a field or command
- Set or clear DDE channel item names
- Set Omnis up as a DDE server
- Send notice of field changes now
- Accept commands, field values, or field or advise requests
- Advise on OK, find/next/previous, redraw
- Set timeout for DDE messages

## Publish and Subscribe

For Apple Computer's Publish and Subscribe software (Macintosh only), you can:

- Publish or subscribe fields or cancel publication or subscription
- Enable or disable automatic publications or subscriptions

## Apple Events

For Apple Computer's Apple Events system (Macintosh only), you can:

- Enable or disable Apple events
- Build a list of event recipients
- Set, prompt for, use, or cancel an event recipient
- Send Core, Database, or Finder events
- Use Word Services to check text

## QuickTime

For Apple Computer's QuickTime, which you can use to play QuickTime movies directly in an Omnis application, you can:

- Load or close a movie
- Control the playback of the movie
- Get or set properties of movies

## Lotus Notes

Lotus Notes (Windows and OS/2 only) is a groupware package from Lotus Development Corporation. Notes is a client/server application that lets you share data with other users. It has facilities for electronic mail, data replication between servers, and data communications. Omnis provides the following commands to let you take advantage of a Notes facility:

- Set error field
- Open or close file
- Get information about Notes, the user, fields on forms, available forms, the mail file, or open files
- Make a server path
- Map fields to Notes
- Build a view
- Select, make, copy, mail, or delete a Note
- Write RTF (Rich Text Format)
- Add fields
- Attach and unpack a file

## Windows DLL Integration

You can also register and call functions in any Windows DLL:

- Register a DLL
- Call an external function in the DLL