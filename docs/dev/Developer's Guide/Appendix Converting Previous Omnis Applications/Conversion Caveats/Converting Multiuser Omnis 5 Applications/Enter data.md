# Omnis Documentation

## Serial Numbers and Multi-User Access

Serial number blocks in the data file assign consecutive numbers to each user logging on with the same multi user-enabled serial number within this range.

If you use the sequence number to identify users and to store logon parameters, you must add a new numeric field and insert records based on the MU number.

## Font Table

An application converted from Omnis 5 to Omnis 7 version 2 or version 3 loses its font table if it is not the default font table (i.e., the default has been changed). The only workaround is to rebuild the font table in the converted application or, if possible, convert the application first using Omnis 7 version 1, then convert to version 2.

## Enter Data

For standard enter data mode to work in version 3, there must be a window open. If enter data is running and all windows are closed, enter data will terminate.

For example:

```omnis
If #TAB & #AFTER
  Close window {window 1}
  ;all windows are closed, Enter data is lost
  Open window {window 2}
End If
```

should now be:

```omnis
If #TAB & #AFTER
  Open window {window 2}
  Close window {window 1}
End If
```

## How to Use This Manual

The Omnis on-line documentation is designed to make the task of identifying and accessing information about Omnis as easy and intuitive as possible.

You can navigate this document or find topics in a number of different ways.

### Bookmarks

Bookmarks mark each topic in a document. To view the bookmarks in this document, you should click on the Bookmark icon on the Acrobat toolbar or select the **View >> Bookmarks and Page** menu item.

Clicking on an arrow icon will open or close a topic, and clicking on a topic name or double-clicking on the page icon moves you directly to that topic.

### Links

Links in this document connect related information. Links are indicated with red italic text. To jump to related topics, you simply click on the link text.

To return to your original location, you click on the **Go back** button on the Acrobat toolbar.

### Browsing

You can click on the Browse buttons to move back and forth through the document on a page-by-page basis:

- Move to First page
- Previous page
- Next page
- Go back
- Go forward
- Move to Last page

### Thumbnails

Thumbnails are small images of each page in the document. To view the Thumbnails in this document, click on the Thumbnails button on the Acrobat toolbar or select the **View >> Thumbnails and Page** menu item.

You can click on a thumbnail to jump to that page. You can also adjust the view of the current page by moving and/or sizing the page-view (gray) box shown on the thumbnail for the current page.

### Find

You can find a word or part of a word using the **Tools >> Find** menu item. To find the next occurrence of the same word, you can use the **Tools >> Find Again** option.

### Grabbing Text from the Screen

You can cut and paste text (code segments, for example) from this document into the clipboard using the text tool.

### Getting Help

For more information about using Acrobat Reader, see the *.PDF documents installed along with the rest of the Reader files or select the Help menu.

---

## Legal Notice

The software described in this document is furnished under a license agreement. The software may be used or copied only in accordance with the terms of the agreement. Names of persons, corporations, or products used in the tutorials and examples of this manual are fictitious. No part of this publication may be reproduced, transmitted, stored in a retrieval system or translated into any language in any form by any means without the written permission of Blyth Software.

© 1994 by Blyth Holdings, Inc. and its licensors. All rights reserved. No one may reproduce, transmit, store in a retrieval system, or translate into any language in any form by any means any part of this publication without the written permission of Blyth Software.

Portions © Copyright Microsoft Corporation.

### Trademarks

Omnis® is a registered trademark and Omnis Express™, Omnis Quartz™, Omnis 3 Plus™, Omnis 5™, and Omnis 7™ are trademarks of Blyth Software, Inc.

IBM, IBM PC and AT are registered trademarks and OS/2 and PS/2 are trademarks of International Business Machines Corporation.

Microsoft and MS-DOS are registered trademarks, Microsoft Windows and Windows/386 are trademarks of Microsoft Corporation.

PC Paintbrush is a trademark of Z-Soft Corporation.

Micrografx Charisma is a trademark of Micrografx, Inc.

Apple, the Apple logo, AppleTalk, LaserWriter, ImageWriter, and Macintosh are registered trademarks and Appleshare, Finder and MultiFinder are trademarks of Apple Computer, Inc.

Hypercard is a registered trademark of Apple Computer, Inc., licensed to Claris Corporation.

PostScript is a registered trademark and Acrobat is a trademark of Adobe Systems, Inc.

PageMaker is a registered trademark of Aldus Corporation.

Ventura is a registered trademark of Ventura Software, Inc.

dBase and Ashton-Tate are trademarks of Ashton-Tate Corporation.

Novell is a registered trademark of Novell, Inc.

ORACLE is a registered trademark and SQL*NET is a trademark of Oracle Corporation.

TOPs is a registered trademark of Sun Microsystems, Inc.

386 and 486 are trademarks of Intel Corporation.

SequeLink is a registered trademark of Gnosis N.V.

INGRES is a registered trademark of Relational Technology.

SYBASE and SQL Server are registered trademarks of Sybase Inc.

Other products mentioned are trademarks or registered trademarks of their corporations.