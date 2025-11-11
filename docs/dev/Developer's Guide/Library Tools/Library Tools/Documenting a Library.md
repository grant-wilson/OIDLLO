# Checking and Sizing a Library File

To check a library file for disk errors or other inconsistencies, choose the **Library file >> Check Library** menu item. Omnis scans the library file and reports any problems such as inconsistencies in indexes.

## Managing Library File Size

Normally, the library file grows as you add new objects. However, this can lead to fragmentation of the file: the file contains an ever-larger percentage of non-contiguous disk sectors. File fragmentation makes the library run more slowly.

One solution to this problem is to size the library file large enough to hold all the objects while the disk is relatively unfragmented.

- Choose the **Library file >> Change Library File Size** menu item and enter the number of bytes you want the new file to have

Alternatively, you can copy the file to a newly formatted disk, or you can copy the formats to a new library on such a disk when you finish building the library.

# Documenting a Library

You can print a formatted report listing all the objects in the design library:

- Choose the **Library file >> Print Format List** menu item

You can also print the details of individual objects in the library:

- Select the objects you want to document in the Library File window
- Click on the **Print** pushbutton