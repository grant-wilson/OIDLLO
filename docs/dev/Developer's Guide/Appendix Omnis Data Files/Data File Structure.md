# Appendix: Omnis Data Files

This appendix summarizes features of Omnis relating to direct use of Omnis data files as opposed to client/server access to data files through Omnis SQL. You should be familiar with the material in this chapter if you are maintaining direct data file applications from previous versions of Omnis or if you want to build a new Omnis application using the direct data file access interface of Omnis. Since Omnis is primarily a client/server interface product, the main body of the Developer's Guide does not deal with direct file access.

## Data File Structure

An Omnis data file contains a set of data records corresponding to one or more file formats, along with a set of indexes on those records. Omnis stores the data dictionary as a file format in a library with a copy in the data file.

An Omnis data file can store data for any number of file formats and has a maximum size of 3,840 MB. Each file format creates a slot in the data file. Omnis reserves some slots as system slots.

### Segments

An Omnis data file may comprise up to fifteen separate files. In this case, however, Omnis still treats these files as a continuous data file. The individual data files are called segments, and each segment has a maximum size of 256 MB. Omnis automatically expands the first segment of the data as it needs more space by adding unused disk blocks to the file.

### Block Types

The data file is divided into blocks of 512 bytes each. There are five types of blocks in a data file:

- Data blocks
- Index blocks
- File header blocks
- Free blocks
- The master block

#### Data Blocks

A block that stores the data for a database record is a data block. Depending on the size of an individual record, one data block may be large enough to store several records from a file, or Omnis might need several data blocks to store just one record.

#### Index Blocks

Index blocks store index values. You can index any combination of fields in the file format through the file format editor. Omnis indexes the data values in a sorted tree structure. Every insertion, change, or deletion of a record rearranges the tree. For this reason, the more complex the index structure for a file format, the longer it takes to process insertions, deletions, or changes to data file records with that file format structure.

#### Free Blocks

Free blocks are unused blocks in the data file. Omnis keeps track of the free blocks in a data file in a free chain. Omnis updates the free chain whenever it deletes a record from a specific file by marking the block or part block that the deleted record occupied as being available for new records.

#### File Header Blocks

Omnis maintains a file header block for each file format in the data file. File header blocks store information about the attributes of each field in the file. This lets Omnis determine whether a particular data file needs reorganization (see below). The file header block also maintains a pointer to the first block in the data chain for that file as well as a pointer to the first and last block of all indexes for that file (and other information).

#### Master Block

Block 0 is the master block of the data file, which contains critical information about the file. It holds a total block count for its own segment of the data file and, if there is more than one segment in the data file, also holds information about the sizes of the other segments. Block 0 also stores a pointer to the first block in the data set free chain, a directory of all files in the data file, and a pointer to each of the file header blocks.