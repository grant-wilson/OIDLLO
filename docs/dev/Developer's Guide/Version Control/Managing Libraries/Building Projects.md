# Managing Libraries

Having set up the users and their privileges on the objects in the project, you now need to work with libraries. Many of the things you do with libraries are maintenance activities, but some are quite common for all users.

## Getting Library Information

To get information about a library, use the **Get Info** pushbutton on the tool bar. See the section on Object Services below.

## Renaming and Deleting Libraries

You can rename and delete libraries using the **Rename** and **Delete** pushbuttons on the VCS window tool bar.

- Clicking on **Rename** displays the Rename Library dialog, which lets you enter the new library name
- Clicking on **Delete** deletes the library from the project

> **Note:** Deleting a library does not remove any objects associated with other libraries (see below).

> **Important:** Renaming a library in the VCS does not cause other libraries that refer to it to change because the VCS stores untokenized names.

## Building Projects

The VCS lets you build a project on your local workstation from the libraries and objects stored in the VCS. To work on objects in a library, you need to have the library available on your local workstation. Building the library from the VCS guarantees that all the objects in the library are up to date. Building all the libraries in a project from the VCS guarantees that your application is up to date.

> **Note:** You also need to build the project when you are ready to deploy your application; again, building from the VCS ensures that everything is correct. Also, using the revision labeling features, you can build previous versions of the libraries in the project for comparison, problem reproduction, or debugging.

### Building a Library from the VCS

You can build the project by selecting the libraries in the VCS window and clicking on the **Build** pushbutton in the VCS window tool bar. This displays the Build Project window, which lets you configure the project build in detail.

The Build Project window lists the libraries in the project. To build a library as part of the project build:

1. Check the check box next to the library
   - This displays the Build Library dialog, which lets you specify a library file
2. Select an existing file or type in the name of a new file for the library, then click the **Save** pushbutton
   - The file you specify appears in the **Target Path** field for the library in the Build Project window

### Build Options

There are two check boxes on the library line:

- **Lock Library** - locks the library after building it
- **Overwrite Objects** - overwrites the library in the target path file if checked, otherwise updates the objects in the library

If you check the **Overwrite Objects** check box, the VCS removes and completely rebuilds all formats in the target library. Otherwise, it only updates formats that are different from the built format. This is useful for quickly bringing an existing library up to date with the current checked-in formats in the VCS.

The library line also displays any label associated with the library, or `<current>` for the current revision.

### Library Security

> **Note:** Locking a library lets you prevent Omnis from listing the formats in the Format Browser and in the Library File Tools window. Effectively, Omnis can no longer see the library through its menus. Protecting the format objects in a library prevents updating, deleting, copying, or duplicating formats through menus or commands. Locking a library and protecting its formats renders it more or less secure from changes by users.

> **Warning:** These protections are similar in security to compilation into object code. A determined programmer can make changes to locked, protected libraries. See Library Tools for advice on security for libraries.

When you are ready to build the library,