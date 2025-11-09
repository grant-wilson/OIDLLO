# Set SQL blob preferences

This command controls the way pictures, large strings, and BLOBs (Binary Large Objects) are read across the DA Module interface. The capabilities of each DA Module dictates how the blob is handled. `Set SQL blob preferences` sets the preferences for the current cursor.

**Platform:** All

**Parameters:**
- Default, Load all, Segment, or Threshold
- Chunk size/Threshold

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Set SQL blob preferences (Default|Load all|Segment|Threshold) {chunk-size/threshold}
```

## Description

Blob buffering is the ability of the API to bring a blob to or from the server in "chunks". Although Omnis and many servers support blob sizes of up to 2 gigabytes, the size that may be totally buffered in memory is limited. This command allows you to pass a blob as a series of smaller chunks. Only strings, pictures, and binaries over 256 bytes can be split into chunks.

`Set SQL blob preferences` has four options:

**Default**  
With this option the DA Module deals with splitting the blob.

**Load all**  
With this option the blob is passed as one chunk. The DA Module currently attached may not be able to pass chunks of that size.

**Segment**  
With this option you specify the chunk size.

**Threshold**  
With this option you specify the threshold/chunk size.