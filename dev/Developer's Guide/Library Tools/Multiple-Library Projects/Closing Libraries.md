# Closing Libraries

Closing a library closes all windows, reports and menus, disposes of all the record buffers for that library and any format variables, and clears the procedure stack for that library causing any procedures to quit.

Closing the last running non-extension library places Omnis in the closed state where the only menus are the standard File and Edit.

## Data File Management

Omnis does not close data files automatically until you close the last library, including extension libraries. As the very last library closes, Omnis closes the data files and unloads any external routines such as event handlers.

> **Note:** If you have loaded extension libraries, switching to another library does not automatically close any data files.

> **Warning:** If you use Omnis data files, you should be sure you understand when the data file closes. You may find that data files are open even though you have closed the windows that use them, which can have consequences for file maintenance and concurrency.