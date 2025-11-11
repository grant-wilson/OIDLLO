Internal and External Objects

If you are developing multiple libraries in your project, you may want to refer to objects in other libraries.
As Chapter 7 above mentioned, you cannot refer to objects in other libraries unless you make them have
external scope.  You do this by selecting the object and clicking on the External pushbutton.  You can also
do this by checking a check box in the VCS or by setting the $external dot notation attribute for the object to
Yes.
(cid:73)(cid:32) You cannot make a protected object external.
Internal objects are not available to other libraries.  You cannot open or change an internal object from
another library.

You can use the $ignoreexternal attribute while designing procedures to browse the objects of another
library's internal  objects.  This only operates on unprotected objects.

Locking a Library

Locking a library prevents Omnis from listing the objects in the Format Browser and in the Library File
window. However, with the notation, you can still examine, delete, and change the components of a locked
library.  You can lock a library in two ways:

q Choose the Library file>>Lock Library File menu item

q Click on the Format Browser pushbutton Get Info with the library selected in the Browser window,

then check the Locked check box in the Library Info window

(cid:83)(cid:32) Once you lock a library, you can no longer make changes to it.  Please make a copy of the

library for later maintenance and enhancement before locking it.  Omnis prompts you to
make sure you do this.

(cid:73)(cid:32) Locking a library is only a small protection against the determined code vandal.  If you
really want your objects to be completely closed to prying eyes, lock the library only after
doing the following things:
•  Select the objects in the Library File window
•  Click on the Internal pushbutton.  This prevents other libraries from reading your procedures and

object attributes.

•  Click on the Protect pushbutton.  This stops another library from altering anything, including the

internal status of the objects.

(cid:73)(cid:32) You can only use a locked library if there is a menu called STARTUP in it; see Building

Menus.

