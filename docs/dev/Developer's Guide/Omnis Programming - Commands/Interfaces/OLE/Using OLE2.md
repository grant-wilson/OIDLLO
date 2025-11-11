# OLE2 Applet

## Compatibility Notes

- The OLE2 applet can create objects from an OLE1 server application, for example, PaintBrush.

- The OLE1 and OLE2 applets cannot both be placed in the Omnis `APPLETS` subdirectory at the same time. 

- The OLE2 applet will convert OLE1 applet produced objects irreversibly.

## Using OLE2

To use OLE2, the Dynamic Link Library `OMNI2OLE.DLL` must be present in the `APPLETS` subdirectory of the `OMNIS7\EXTERNAL` subdirectory. The Omnis installer installs the OLE2 applet by default.

### Required System Files

You must copy the following OLE2 files to your Windows System directory (for example, `C:\WINDOWS\SYSTEM`). You will find them under the subdirectory `OMNIS7\OLE\OLE2`:

- `COMPOBJ.DLL`
- `OLE2NLS.DLL`
- `COMMDLG.DLL`
- `OLE2PROX.DLL`
- `OLE2.DLL`
- `TYPELIB.DLL`
- `STORAGE.DLL`
- `STDOLE.TLB`
- `OLE2CONV.DLL`
- `OMNI2UI.DLL` (User Interface Library File)
- `OLE2DISP.DLL`