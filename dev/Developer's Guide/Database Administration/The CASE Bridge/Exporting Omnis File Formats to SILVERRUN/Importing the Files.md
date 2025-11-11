# CASE Bridge Export

(cid:73)(cid:32) You cannot duplicate format names in the left-hand list. That is, if two libraries have file formats with the same name, you can only select one of them for export.

- Click the **Continue** button, type a name into the resulting Save As dialog (no extension), and click on **Save**

The CASE Bridge creates four SILVERRUN import files with the name you specify and a different, predefined file extension.

## Importing the Files

Launch SILVERRUN and create a new empty model. Import the Omnis file format information in the following steps:

1. Select **Util >> Import-Export**, ignore the Transfer Parameters dialog, and choose **Open Parameters** from the Import-Export menu

2. Navigate to the Macintosh folder that contains the file `O7M_IMP.RTP` or the Windows directory that contains the file `O7W_IMP.RTP`

3. Select **Import-Export >> Import** and, in the standard Open dialog displayed, open any one of the four import files you exported from Omnis

SILVERRUN prompts you with a Save As dialog for the name of the transfer log. You must enter a name and click **Save**. Clicking **Cancel** will cancel the import process. Close the Transfer Parameters dialog when the import is complete.

All imported tables will be in the center of the model, one on top of the other.

4. Drag each table to a different location in the diagram

5. Select all tables and press `Ctrl/Cmnd-F` to adjust each table to a "best fit" size to display the column names