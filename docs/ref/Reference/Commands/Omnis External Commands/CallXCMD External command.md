# CallXCMD

External command for loading and executing HyperCard external commands (XCMDs) and external functions (XFCNs).

**Platform:** macOS

**Parameters:**
- File name
- XCMD name
- Parameters list
- Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
CallXCMD (file-name,xcmd-name[,parameter1]...) with return value return-field
```

## Description

The `CallXCMD` external command gives access to the large selection of HyperCard add-ons available from many sources. There are thousands of HyperCard XCMDs and XFCNs available: commercial products, free and shareware products, and custom or in-house tools. Many HyperCard externals are available for downloading from information services such as AppleLink, CompuServe, Connect, and others.

Many of these XCMDs/XFCNs perform functions that are not specific to HyperCard, such as:
- Getting and setting various system information
- Manipulating files and folders
- String manipulation
- Sorting
- Numeric and statistical functions
- Printing
- Displaying pictures

With `CallXCMD` you can use these HyperCard externals without needing to re-write all of these functions as separate Omnis extensions.

The `CallXCMD` extension is installed into your "Omnis Extensions" folder by the Omnis installer. As it is part of a package, there is no need to load and unload it. The extension supplied contains many sample XCMDs and XFCNs.

The `file-name` parameter allows you to call an XCMD located in a file that is not the extension. Note that this method has overhead in opening and closing the file and is therefore not recommended. It is very easy and advisable to install additional XCMDs into the extension instead.