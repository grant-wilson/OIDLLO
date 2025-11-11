menu to generate them. The CASE Bridge uses these coded names during import. You may use the
Displayed Descriptor hierarchical menu under the Presentation menu to display the coded names of your
schema elements.

Omnis imports only the following information from the SILVERRUN data model:
q Tables (name and comment)
q Columns (name, data type, length and decimal positions,  null specification, and comment)
q Indexes (name, uniqueness, indexed column names, and comment)

Setting Up Domains
To prepare the export, you need to set up your domains, which you do with the following steps:
•  Select the Project>>Generate Base Types and Domains menu item
•  Click off the Domains Generation check box to preserve your predefined domains
(cid:73)(cid:32) It is probably best to turn on Delete Existing Base Types Before, but you don’t have to.
•  Click on the Open pushbutton, navigate to the DBMS Types folder or directory and open the

Omnis7.TYP file.

•  Click the Generate pushbutton to generate the Omnis base types

