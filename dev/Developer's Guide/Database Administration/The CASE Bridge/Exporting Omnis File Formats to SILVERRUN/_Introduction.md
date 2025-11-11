# Creating Formats

- Click the **Continue** pushbutton to create the formats

If a format already exists in a target library with the same name as a generated format, the CASE Bridge prompts you whether to overwrite it. Click **YES** or **NO**. It also prompts you about each format that exists already. Clicking the **Yes to all** pushbutton overwrites the current and all subsequent formats without prompting again.

> **Note:** The import requires a lot of processing, including doing queries that involve table joins. For performance reasons, this all takes place in memory. Therefore, very large models may cause the CASE Bridge to run out of memory. If this happens, you should increase the amount of memory allocated to the Omnis application.

## Exporting Omnis File Formats to SILVERRUN

You can export a more limited set of information from Omnis into a SILVERRUN data model. The CASE Bridge exports the following Omnis file format elements:

- Tables (name and comment)
- Columns (name, data type, length and decimal positions, null specification, and comment)

When exporting a file format that has a sequence field, the CASE Bridge converts the field to a column of type long integer.