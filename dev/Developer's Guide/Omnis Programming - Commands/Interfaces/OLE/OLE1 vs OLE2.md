# Interfaces

This section describes the commands associated with the various interfaces to outside applications that Omnis supports.

## OLE

Object Linking and Embedding (OLE) is a facility in Windows and NT that lets you link from one application to another or to embed objects from one application into another. Omnis is an OLE client, which means it can link and embed objects from other Windows programs in Omnis Picture fields.

If you link an object, Omnis stores a reference to that object. If you embed an object, Omnis embeds a representation of the object in the data file or database.

### OLE1 vs OLE2

Omnis 7 version 3.1 replaces the Windows OLE1 implementation featured in prior versions with an OLE2 implementation that provides much the same functionality but with additional OLE2 features such as in-place activation, drag and drop, and so on.

Both the OLE1 and OLE2 DLLs are supplied with Omnis 7 version 3.1. The `OMNI2OLE.DLL` file is installed in the `APPLETS` subdirectory (see below about using OLE2), whereas the `OMNISOLE.DLL` file is found in the `OMNIS7\OLE\OLE1` subdirectory. If you want to use OLE1 you must remove the `OMNI2OLE.DLL` file from the Omnis `APPLETS` subdirectory and replace it with the `OMNISOLE.DLL` file. Certain Windows System files, required for OLE2, are not needed when running OLE1.