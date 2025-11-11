# Managing Objects

The VCS has an extensive array of object management functions:

- Granting users privileges on objects
- Checking objects in and out
- Managing revisions of objects (seeing histories of revisions, copying revisions, and deleting revisions)
- Finding objects using search criteria
- Deleting and renaming objects

## Checking Out or Copying Objects

When you check out an object into a local library, the VCS locks it, preventing other users from checking it out. You can copy a locked object, which means that you can always get the object, you just can't necessarily put it back in changed form.

The VCS window shows that the object is not available for checkout with a lock icon.

You can check out or copy out multiple objects at the same time. They may have the same or different target libraries.

- Select the objects in the VCS window, then click on the **Check Out** or **Copy Out** pushbutton

The two pushbuttons on the VCS tool bar, **Check Out** and **Copy Out**, both display the same Check Out Items window. The difference is the setting of the Mode radio button to **Check Out to Modify** or **Copy Out Read Only**, respectively.

### The Check Out Items Window

The Check Out Items window has a list of the objects and some optional details to fill out.

The **Select All**, **Deselect All**, and **Remove** pushbuttons let you select and manipulate the list of objects. You can set details for a single object by selecting it, or you can select all the objects and set details for the entire group. You can also remove objects from the list if you find you don't want to check them out after all. When you have the selection correct and the details entered, you click on the **Apply Details to Selection** pushbutton to set the details for the selected objects. Clicking **OK** checks or copies out the objects in the list into the target library.

### Target Library

The VCS preferences let you specify the target library as one of two choices:

- The design library
- The library containing the object in the VCS

See the section below on Setting Preferences for more information. If the VCS cannot locate the design library or the containing library, it will either skip over the object or prompt you for the target library. This also depends on preference settings.

### Details

The details include an optional description of the task for which you are checking out the object, an optional note, and the **Mode** and **When Replacing** options. The former lets you either check out the object or copy it out without locking; the latter overwrites an object with the same name in the target library or prompts you to enter a new name for the checked-out object.