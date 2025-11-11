# Help External Commands

The Help external commands access the Help system for that platform. Under Windows, Omnis provides a "Windows style" Help system. On the Macintosh, a similar Help system is provided called E-Help. Such Help systems provide context-sensitive help with comprehensive searching and hypertext support. These commands can be used to integrate a help system with your library to provide hypertext help for the end-users of your library.

The external commands available are `Help search`, `Help key`, and `Help topic`.

---

## Help search

Calls the help file with a search string and tries to match it to a keyword. The code is passed as a string which is entered into the search line of the help system so that the user can pick a suitable topic.

**Platform:** All

**Parameters:**
- Help file name
- Search string

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Help search {helpfile-name,search-string}
```

The keywords are entered as K footnotes when the RTF files are compiled.

**Examples:**
```omnis
Help key ("OMNIS7.HLP","Sy")
Help key ("OMNIS7.HLP","#")
```

---

## Help key

Calls the help file with the specified keyword to find a topic with that keyword. The code is passed as a string.

**Platform:** All

**Parameters:**
- Help file name
- Keyword

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Help key {helpfile-name,keyword}
```

The keywords are entered as K footnotes when the RTF files are compiled.

**Examples:**
```omnis
Help key ("OMNIS7.HLP","Sys()")
```

---

## Help topic

Calls the help file with a specific topic code. The code is passed as a string and is converted into a long word. If you number the topics using HEX, use `0x` before the HEX topic number. If you pass the string `"Contents"`, WinHelp is passed the predefined context id for the Contents page.

**Platform:** All

**Parameters:**
- Help file name
- Topic code

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Help topic {helpfile-name,topic-code}
```

The Hex codes for the topics are set up within the HPJ file when the RTF files are compiled.

**Examples:**
```omnis
Help topic ("OMNIS7.HLP","0x402001F8")
```