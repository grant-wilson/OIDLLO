# Troubleshooting

## General Troubleshooting Steps

- Check the name of the DAM; make sure, for example, that you are using `O7DAL`, not `07DAL` (letter O, not number 0)

- Check your logon parameters; many problems come from not getting the host name, password, or connection string correct

- Check the `sys(131)` and `sys(132)` for errors and, if there are errors, look them up in your DBMS documentation; this will usually tell you why the server believes there is a problem, which will give you a clue about where to look for your problem

- For middleware DAMs, check to make sure you are using the correct argument to the `Set database version` command; this will often explain why you are not connecting to the server

## Direct DAMs

### INFORMIX

- This version of the INFORMIX DAM supports data fields up to 32,767 bytes in length. It does not support the use of INFORMIX binary large objects (blobs).

- INFORMIX I-Net PC has a problem with FTP TCP/IP Version 2.3. Version 2.3 appears to work, but during the logon sequence, a dialog box reading "SYSTEM ERROR: CANNOT WRITE TO DEVICE AUX" appears. Clicking on the Cancel pushbutton removes the dialog box and communications will continue normally. The dialog box results from FTP having Windows debug calls in the file `WINSOCK.DLL`. You can avoid this problem using the `WINSOCK.DLL` that came with FTP version 2.2 in place of the file that came with the FTP Version 2.3 software.