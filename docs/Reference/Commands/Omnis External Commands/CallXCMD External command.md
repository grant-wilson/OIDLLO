CallXCMD External command

The CallXCMD external command is available on the Macintosh only. It loads and executes Hypercard
external commands (XCMDs) and external functions (XFCNs).

CallXCMD

Platform: Mac only
Parameters:

Reversible:

NO

Flag affected:

NO

File name
XCMD name
Parameters list
Return field

Syntax:

CallXCMD (file-name,xcmd-name[,parameter1]...) with return value return-field

This command gives access to the large selection of Hypercard add-ons available from many sources. There
are thousands of Hypercard XCMDs and XFCNs: commercial products, free and shareware products, and
custom or in-house tools. Many Hypercard externals are available for downloading from information
services such as AppleLink, CompuServe, Connect, and so on. Many of these XCMDs/XFCNs do things
that are not specific to Hypercard, such as getting and setting various system information, manipulating
files and folders, string manipulation, sorting, numeric and statistical functions, printing, and displaying
pictures. With CallXCMD you can use these Hypercard externals: there is no need to re-write all of these
functions as separate Omnis extensions!

The CallXCMD extension is installed into your "Omnis Extensions" folder by the Omnis installer. As it is
part of a package, there is no need to load and unload it. The file-name parameter allows you to call an
XCMD located in a file that is not the external. With this method there is overhead in opening and closing
the file and is therefore not recommended. It is very easy and advisable to install additional XCMDs into the
extension.

The extension supplied contains many sample xcmds and xfncs.

