# Importing Data

## Constructing the Field List and Starting the Import

1. Construct the field list using one of the three methods outlined earlier for exporting data
2. Select either the **Insert records** or the **Update records** option by clicking on the appropriate radio button (the Update records option is explained later)
3. Select **Start**

The number of records imported is displayed in an OK box when the process is complete.

## The Insert and Update Options

### Insert Records

If the **Insert records** option is chosen, new records are created from the imported fields just as you would expect.

### Update Records

The **Update records** option is more complicated because it is used to update the fields within existing records in the data file. This means that for each record read from the file, a matching record is sought in the Omnis data file. The first field in each record of the imported file is used to carry out an exact match find on the data file, and the matching record is updated with the incoming values. This is why Omnis always places an index field first in an export field list when you choose **Load Fields From File Format**.

Records for which there are no matching records in the data file are ignored.

This method of updating files makes it possible for two or more users to work on a file independently and then update one data file from the other.