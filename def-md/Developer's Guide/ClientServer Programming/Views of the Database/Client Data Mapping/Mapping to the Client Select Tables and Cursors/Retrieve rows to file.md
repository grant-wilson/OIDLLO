Retrieve rows to file

The Retrieve rows to file command lets you retrieve a select table directly into a file on disk.

(cid:83)(cid:32) You should make sure that there are no intervening commands that might move the
current cursor if you want to retrieve all of the select table rows into the file.

To retrieve a select table into a file, you first set the client import file, delete any existing file if you don't
want to append records, open the file, retrieve the records, then close the file.  You must close the file in
order to import it into another tool.

When you read a select table into an import file with the Retrieve rows to file command, you must have the
import file open and ready to receive it.  If the file already exists, Omnis opens it and moves to the end of
the file, where it will append the incoming data.  However, if the file does not already exist, Omnis creates
and opens it.  By preceding the Open client import file with a Delete client import file, you are guaranteed
an empty file for the next SQL transaction.

For example,

