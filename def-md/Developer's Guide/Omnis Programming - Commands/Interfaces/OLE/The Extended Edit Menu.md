The Extended Edit Menu
When you have selected
an OLE object in Omnis,
Omnis extends the Edit
menu with OLE verbs,
operations the server
application supports on
the object.  This is usually
just the simple Edit
Object choice, which has
the same effect as double-
clicking on the object.

OLE Object

(cid:73)(cid:32) Omnis runs the procedure behind the picture field before sending the object to the server.
Some programs such as Excel allow you to link rather than embed an object.  The Paste Link option in the
Edit menu pastes an image of the object plus a pointer to the file that stores the object.  Thus you can see
the spreadsheet, but if someone deletes the file from the disk, you can’t edit it any more.  The Edit>>Links
menu item displays the Links window, a list of the links in your Omnis library.

When you first link to an object, Omnis sets the link to manual update.  To update, click on the Update
Now button.  To start the application, click on the Open Source button.  To change the link to another
source, click on the Change Source button and use the resulting dialog to specify a new link as before.  You
can change manual updating to automatic updating by selecting the Automatic radio button.

(cid:83)(cid:32) If the linked object is large, automatic updating can take quite some time, and this can

happen at unexpected moments.

You can copy the object to the clipboard by selecting the object while in enter data mode, then clicking on
the Edit>>Copy menu item.

When the current field contains an OLE2 object, the Edit menu contains an item corresponding to the
object (Picture or Linked Picture).  This is a hierarchical menu that allows up to four verbs—such as Edit,
Play and so on—that you can choose.  It also shows a Convert item that lets you convert the type of the
OLE2 object to another server application if a suitable one is available.

The Edit or Open item on the Edit menu always opens the server application as a separate application
rather than activating the object in-place.

You can double-click on an object to activate the object in-place if the server application permits this.  You
can edit the object, then click outside the object in Omnis to save the change and display the changed object.
When you edit in-place, the Omnis menu bar becomes partially controlled by the server application, with
Omnis supplying only the File menu .

