# Retrieve Rows to File

The **Retrieve rows to file** command lets you retrieve a select table directly into a file on disk.

> **Note:** You should make sure that there are no intervening commands that might move the current cursor if you want to retrieve all of the select table rows into the file.

## Process Overview

To retrieve a select table into a file, follow these steps:

1. Set the client import file
2. Delete any existing file if you don't want to append records
3. Open the file
4. Retrieve the records
5. Close the file

You must close the file in order to import it into another tool.

## File Handling Behavior

When you read a select table into an import file with the `Retrieve rows to file` command, you must have the import file open and ready to receive it.

- If the file already exists, Omnis opens it and moves to the end of the file, where it will append the incoming data
- If the file does not already exist, Omnis creates and opens it

By preceding the `Open client import file` command with a `Delete client import file` command, you are guaranteed an empty file for the next SQL transaction.