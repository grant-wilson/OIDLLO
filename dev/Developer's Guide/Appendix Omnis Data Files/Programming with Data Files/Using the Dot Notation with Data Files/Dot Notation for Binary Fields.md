# Data File Objects

The following object types are available for data files:

- Open Data File
- Data File Slot
- Data File Segment
- Index
- Index Part

See the Omnis Reference for the attributes for these object types.

## The Object Tree for Data Files

The Omnis object tree lets you manipulate open data files using dot notation expressions. See the section on The Object Tree in Omnis Programming—Data Structures for the paths to data files, slots, segments, and indexes.

## Dot Notation for Binary Fields

Binary fields have a maximum length specified by the file format editor (or using the notation) in the same way as this is done for character fields. Existing binary fields have a maximum length set to a very large number.

When Omnis reads a record from disk, Omnis truncates the CRB values of binary fields to their maximum length. Whenever a truncation occurs, Omnis sets the `$truncated` attribute of the field to `kTrue`. The `Update files` command tests the `$truncated` attribute of the binary fields and leaves the disk values unchanged for any fields with `$truncated` set to `kTrue`. This means that if you partially read in a long binary field and you issue an `Update files` command, Omnis does not truncate the value on disk.

### Reading and Writing Binary Fields in Chunks

Long binary fields can be read and written in chunks. This is done using the following attributes:

#### $readbinary

```omnis
File1.field1.$readbinary(offset, length)
```

Reads `length` bytes at offset `offset` from the current value of `field1` on disk for the current record of `file1`. This attribute returns the number of bytes actually read, so it returns less than `length` if the total length of the field's value is less than `offset + length`. 

After calling `$readbinary`, the current value of `field1` as stored in the CRB is the data read from disk by the `$readbinary` call (i.e., the current value of `field1` will usually be a partial value) and `$truncated` for that field is set to `kTrue`.

#### $writebinary

```omnis
File1.field1.$writebinary(offset, islast)
```

Writes the current contents of the CRB value of `field1` into the current data file value for `field1` at the specified offset. If the previous length of data was less than `offset`, Omnis pads the data with bytes with ASCII value zero. Otherwise `$writebinary` overwrites part of the original data. 

If `islast` is `kTrue`, Omnis truncates the data to its new length; otherwise if the data originally had a longer length it retains its original length. `$writebinary` returns the number of bytes written (that is, the length of the CRB value when `$writebinary` is called).

#### $disksize

```omnis
File1.field1.$disksize
```

Returns the length of the current data file value for `field1`. This can be used for any field type; it is not necessarily an efficient operation.

### Usage Notes

Normally, you use `$readbinary` and `$writebinary` during Prepare for update mode, since otherwise there is no protection against another workstation interfering with the disk value during the chunking operation. They both return the usual errors or warnings if the command does not complete successfully.