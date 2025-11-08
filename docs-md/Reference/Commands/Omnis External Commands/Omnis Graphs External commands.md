Omnis Graphs External commands

Get selected object
Get graph attribute
Set graph attribute
These commands allow you to retrieve and set the attributes of the components within a graph. Graphs are
drawn on a window as extended area fields using the Graphit II external. The data for a graph is passed to
the extended area via an Omnis list.

Get selected object

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Window name
Field number
Object name
Series and Group

Syntax:

Get selected object ('window-name',field-number,object-name,series,group)

This command retrieves identifiers of a selected object within a graph. Get selected object allows you to
write procedures to take action depending on what was selected. The graph is specified by the window-name
it belongs to and its field-number, that is, the field number of the extended area field, followed by the fields
for the identifiers of the selected graphic object.

Get graph attribute

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Window name
Field number (of Extended area)
Attribute name
Field or list of fields

Syntax:

Get graph attribute ('window-name',field-number,'attribute-name',field1[,field2]...)

This command retrieves the attributes of a graph. The graph is specified by the window-name it belongs to
and its field-number, that is, the field number of the extended area field, followed by the attributes for the
graph.

Set graph attribute

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Window name
Field number (of Extended area)
Attribute name
Value or list of values

Syntax:

Set graph attribute ('window-name',field-number,'attribute-name',value1[,value2]...)

This command sets a single attribute for an object within the specified graph. This could be its background
color, the color and font style of a label, title, or legend, and so on. The graph is drawn within an Omnis
Extended area field on a window. The graph is specified by the window-name it belongs to and its field-
number, that is, the field number of the extended area field. The attributes for the graph object are quoted
followed by the value or values for that attribute which are represented by the various graph constants. See
chapter 4 in this manual for a complete list of graph constants.

To set the graph type, for example, you could use
Set graph attribute ("MyWin",5,"$a_graph_preset",kGraphBars,kAbsolute)
; refers to field 5 on MyWin (an extended area with Graph loaded) and
; sets the graph type to Bar chart with absolute representation

How to use this manual

The Omnis on-line documentation is designed to make the
task of identifying and accessing information about Omnis
as easy and intuitive as possible.

You can navigate this document, or find topics in a
number of different ways.

Bookmarks

Bookmarks mark each topic in a document. To view
the bookmarks in this document you should click on
the Bookmark icon on the Acrobat toolbar or select
the View>>Bookmarks and Page menu item.

Clicking on an arrow icon
 will open or close a topic,
and clicking on a topic name or double-clicking on the
page icon

 moves you directly to that topic.

Links

Links in this document connect related information. Links
are indicated with red italic text. To jump to related topics
you simply click on the link text.

To return to your original location you click on the Go

back

 button on the Acrobat toolbar.

Browsing

Move to
First page

Previous
page

Next page

Go back

Go forward

Move to
Last page

You can also click on the Browse buttons to move back and
forth through the document on a page by page basis.

Thumbnails

Thumbnails are small images of each page in the
document. To view the Thumbnails in this
document click on the Thumbnails button on the
Acrobat toolbar or select the View>>Thumbnails and
Page menu item.

You can click on a thumbnail to jump to that page. Also
you can adjust the view of the current page by moving
and/or sizing the page-view (gray) box shown on the
thumbnail for the current page.

Find

You can find a word or part of a word using the
Tools>>Find menu item. To find the next occurrence of
the same word you can use the Tools>>Find Again option.

Grabbing Text from the Screen

You can cut and paste text (code segments, for
example) from this document into the clipboard
using the text tool.

Getting Help

For more information about using Acrobat Reader see the
*.PDF documents installed along with the rest of the
Reader files or select the Help menu.

Start manual Ø

The software described in this document is furnished under a license agreement. The software may be used or copied only in accordance with the
terms of the agreement. Names of persons, corporations, or products used in the tutorials and examples of this manual are fictitious. No part of this
publication may be reproduced, transmitted, stored in a retrieval system or translated into any language in any form by any means without the written
permission of Blyth Software.

© 1994 by Blyth Holdings, Inc. and its licensors. All rights reserved.  No one may reproduce, transmit, store in a retrieval system, or translate into any
language in any form by any means any part of this publication without the written permission of Blyth Software.

Portions © Copyright Microsoft Corporation.

Omnis® is a registered trademark and Omnis Express™, Omnis Quartz™, Omnis 3 Plus™, Omnis 5™, and Omnis 7™ are trademarks of Blyth
Software, Inc.

IBM, IBM PC and AT are registered trademarks and OS/2 and PS/2 are trademarks of International Business Machines Corporation.

Microsoft and MS-DOS are registered trademarks, Microsoft Windows and Windows/386 are trademarks of Microsoft Corporation.
PC Paintbrush is a trademark of Z-Soft Corporation.

Micrografx Charisma is a trademark of Micrografx, Inc.

Apple, the Apple logo, AppleTalk, LaserWriter, ImageWriter, and Macintosh are registered trademarks and Appleshare, Finder and MultiFinder are
trademarks of Apple Computer, Inc.
Hypercard is a registered trademark of Apple Computer, Inc., licensed to Claris Corporation.

PostScript is a registered trademark and Acrobat is a trademarks of Adobe Systems, Inc.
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

