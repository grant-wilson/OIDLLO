Group item names for libraries are by default the file name.  You can make the name of a library you use in
your code independent of the name of the library file once you’ve opened it, so you need only know about
the file name in one place in your code:

Calculate $clib.$name as ‘MY_LIB’

This line in the STARTUP/0 procedure in your library means that you can code every reference to the
library as “MY_LIB” regardless of its file name, such as MYLIB.LBR on windows versus “My Library
version 3.0.2” on the Macintosh.  You can also change the library file name, then change the one reference
that loads that file, and you don’t have to worry about the other references in your code.

Working with Open Windows
There are several attributes that access open windows:
q $cwind

the current open user-defined window,  the one that owns the procedure line containing the reference to
$cwind
q $topwind

the topmost open user-defined window

q $winds

the group of all open, user-defined windows

$winds.$first is the topmost window, and so on.  Adding an item into this group, $winds.$add(Win1), opens
a window, while removing an item closes the window.

You can find out if a window is open with the following example:

If $winds.findname(‘W_Window_Name’)

OK Message { ‘Window [W_Window_Name] is open’ }

End if

You can use the dot notation to prevent a window from being resized too small or too large in the window
control procedure:

If #RESIZE

If $cwind.$width>850

Calculate $cwind.$width as 850

;; max 850 pixels

End if

If $cwind.$width<400

Calculate $cwind.$width as 400

;; min 400 pixels

End if

End if
(cid:73)(cid:32) Open window objects are copies of the window formats held in memory.  Any changes you

make will not affect the window format in the library file unless you first run the Store
window command, which stores the changes in memory, and then you run the Save format
command, which saves the format to disk:

Calculate %R as $cwind.$objs.FIELD1.$forecolor.$assign(5)

; Could use $winds.MYWIND.$objs.FIELD1, etc.

Store window {MYWIND/MYWIND}

Save format {MYWIND}

