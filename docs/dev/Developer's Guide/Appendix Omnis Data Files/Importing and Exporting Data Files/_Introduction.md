# Importing and Exporting Data Files

The import/export facilities available in Omnis allow data to be imported from any existing database management software you may already have. Data can be imported from programs such as dBase, Excel, Lotus 123 and many other programs that support one of the eight file formats:

- Dif
- Sylk
- dBase
- Lotus WKS
- Delimited (commas)
- Delimited (tabs)
- One field per line
- Omnis data transfer

Armed with this array of import formats and the procedure command `Import field from file`, you can make use of any data files you may already have on another system. By exporting and then importing data to another data file, you can also amalgamate Omnis data files.

Data can be exported to programs such as word processors, spreadsheets, charting and data analysis software using the same eight export file formats. In addition, a report can be printed to a file, making it possible to devise your own formats.

## File Formats

### Delimited (commas)

Delimited (commas) format is commonly used when preparing address lists for mail merge programs such as Microsoft Word. Each field is separated by a comma and each record starts on a new line. The newline character is ASCII 10 followed by ASCII 13 on the PC. On the Macintosh, new line is simply ASCII 13.

Text fields can be enclosed with double quotes so that commas within the text data are not confused with field delimiters. The option for this facility is called **Enclose exported text in quotes** (**File >> Omnis Preferences >> Options**).

Long character fields are exported but control characters are replaced by spaces.

### Delimited (tabs)

Delimited (tabs) file format is similar to delimited commas except that tabs (ASCII 9) are used between fields instead of commas. Text fields are enclosed within double quotes and each record starts on a new line. Text fields can be enclosed with double quotes so that tabs within the text data are not confused with field delimiters. The option for this facility is called **Enclose exported text in quotes** (**File >> Omnis Preferences >> Options**).

Long character fields are exported but control characters are replaced by spaces.

### One field per line

One field per line format lets each field start a new line in this format. You should now be asking yourself how Omnis knows when each record starts. The answer is that it doesn't, so use this one with care. The number of fields in the file must be exactly the same as the number of fields into which the data is stored. If there are more fields in an export file than you want to import, specify some hash variables for the unwanted data so that the extra data is imported only as far as RAM and never stored in the data file.