# Labeled Objects and Deletion

If you delete an object (see below), and it has a label, the object remains in the VCS. If you build a project using that label, Omnis finds and builds the object even though you have deleted it from later revisions of the library or project. The VCS does not include the object in any builds or labels that occur after the time the object is deleted.

In other words, if you label a library on Monday and delete a format from it on Tuesday, then a build on Wednesday of Monday's label still includes the format, but a build of the most recent VCS data will not include the format.

# Sharing Objects Between Libraries

You may decide to use a single object in many libraries (for example, a custom logon window, a client file, or a generic start-and-end-date search object). If you use the approach that Chapter 2 recommends, you will want to share the template windows and menus and any project-wide windows and menus, for example.

The VCS can associate an object with multiple libraries, storing the object only once but building it into the different libraries on demand. You revise the object in one place, rebuild the project, and propagate the changes to all the libraries that contain the object.

## Associating Objects with Multiple Libraries

You must have Read/Write or Read Only privileges for the object.

1. Select the object in the VCS window and click on the **Associate** pushbutton in the VCS toolbar

This displays the Choices dialog, which lets you select the libraries in the project to which to associate the object by clicking on the **Select** pushbutton.

> **Note:** The list contains only those libraries with which the object is not already associated. It also shows libraries in which the object is dissociated. You can re-associate a dissociated object this way.

The object now appears beneath each associated library in the VCS window.

## Deleting an Association

To delete an association:

1. Select the object under any library in the VCS window and click on the **Delete** pushbutton

If the object belongs to only a single library and does not have a label, the VCS deletes it after prompting you whether you really want to do that. If the object associates with several libraries, the VCS displays the Dissociate Format dialog.

2. Select the libraries from which to remove the object, or click the **All Libraries** check box to remove it from all the libraries, then click **Dissociate**

> **Note:** You must be the owner of the object to remove it from a library.