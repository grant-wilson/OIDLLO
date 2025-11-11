# Variable and Field Definition

## Overview

All variables and file format fields are objects that you can use in the dot notation expressions. All fields are variables, but fields have some additional attributes related to data file storage.

## Variable

Variable attributes define the type, subtype, and character length of the data:

- `$objtype` - The variable type
- `$objsubtype` - The variable subtype
- `$objsublen` - Character length (applies only to character data)
- `$objinitval` - Initial value of the variable

> **Note:** `$objinitval` applies only to library, format, and local variables, not to file format fields.

## Field

Fields have all the attributes of variables, plus some additional attributes related to data file storage:

- `$initnull` - Whether to initialize the data as NULL
- `$nonull` - Whether to allow NULL values at all
- `$truncated` - Whether Omnis truncated binary data in a binary field
- `$isindexed` - Whether the field has an index
- `$datadisklen` - The size of the data on disk
- `$datafieldlen` - The size of the data in memory

### Binary Data Methods

Fields provide two methods for handling binary data:

- `$readbinary` - Reads binary data from disk
- `$writebinary` - Writes binary data to disk

> **Note:** These attributes relate to Omnis data files only, not to SQL tables. See the appendix on Omnis Data Files for information about these attributes.

## List

A list is a variable that contains a variable number of lines, each of which consists of several columns of data. One line in the list is the current line, which lets you move through the list while keeping track of where you are.

List attributes:

- `$colcount` - The number of columns
- `$cols` - A group of the column names
- `$isfixed` - A flag for lists without store long data set
- `$line` - The current line of the list
- `$linecount` - The current number of lines in the list
- `$linemax` - The maximum number of lines the list can have

## Parameter

A parameter is a kind of variable with an additional attribute:

- `$parmno` - The parameter number in the procedure parameter list

All the attributes of variables, fields, and lists are available for a parameter; their effect depends on the value passed at runtime.