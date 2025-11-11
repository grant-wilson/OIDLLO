# Menu Selection and Configuration

You can select and deselect items in these lists in the usual way by holding down the Shift key for multiple selections and the Cmnd/Ctrl key for discontinuous selections. The selected items appear in the example pulldown menu on the right.

The **Menu Name** field contains the text to display on the menu bar when you install the menu. The example pulldown menu shows this text. The **Format Name** field contains the name of the menu object in the library.

To generate (or save) your new (or modified) menu, click on the **OK** pushbutton; to exit without saving, click on the **Cancel** pushbutton.

# Reports Prototyping

The **Tools >> Prototype >> Report Format** menu item lets you prototype a report based on a data file using the Make report format dialog. See the Omnis Data Files appendix for more information.

# Version Control

The Version Control System (VCS) gives you the ability to manage revisions of format objects. It also helps you to manage the library objects that contain the format objects. See Version Control for detailed information.

## VCS Privileges

VCS privileges control how you can access objects:

- **Owning the objects**, giving you full access
- **Write access**, letting you modify the objects
- **Read access**, letting you see but not modify the objects

## Checking Objects In and Out

With write access, you can revise objects. First, you check an object out, locking out other programmers and preventing them from revising it before you do. When you're finished making your revisions, you check in the object as a revision.

## Revision Management Capabilities

You have several capabilities for managing revisions:

- Revision histories
- Copying a revision
- Deleting a revision
- Finding objects
- Deleting objects
- Renaming objects

## Library Management

Besides managing format objects, you also have several functions for managing libraries, collections of format objects. Since libraries represent collections of format objects, you can designate versions of libraries to be specific collections of revisions of the objects, which gives you a lot of control over the way the objects work together in an application.

You can label a library as a specific, named configuration of formats. You usually do this when you are ready to release the library to your users.

## Sharing Format Objects

Once you've checked a format object into the VCS, you can share that object among several libraries. This is useful because it lets you code a format object once but use it in more than one library, which means you don't have to physically copy it or test it separately for each library.