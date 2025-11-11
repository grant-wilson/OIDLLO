# CASE Bridge Import

The CASE Bridge uses coded names during import. You may use the **Displayed Descriptor** hierarchical menu under the **Presentation** menu to display the coded names of your schema elements.

## Imported Information

Omnis imports only the following information from the SILVERRUN data model:

- **Tables**: name and comment
- **Columns**: name, data type, length and decimal positions, null specification, and comment
- **Indexes**: name, uniqueness, indexed column names, and comment

## Setting Up Domains

To prepare the export, you need to set up your domains:

1. Select the **Project > Generate Base Types and Domains** menu item
2. Click off the **Domains Generation** check box to preserve your predefined domains
   
   > **Note**: It is probably best to turn on **Delete Existing Base Types Before**, but you don't have to.

3. Click on the **Open** pushbutton, navigate to the `DBMS Types` folder or directory and open the `Omnis7.TYP` file
4. Click the **Generate** pushbutton to generate the Omnis base types