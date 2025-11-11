# Checking In or Unlocking Objects

When you have finished making your changes to the locked objects, you need to check the changes back into the VCS repository through the Format Browser to let others make changes and to let others propagate your changes into their local libraries. See Deploying the Application for more information about deploying changes across a network automatically.

> **Note:** The section above on setting up your project shows how to use the **Check In** pushbutton on the Format Browser toolbar to set up the initial version of your project.

Checking in an object releases the lock on the object and makes it available for checkout. The VCS stores the changes in a binary format in its repository. It also updates the revision number. See the section above on putting your project under version control for details on revisions and versions.

> **Note:** You can see the current version and revision by clicking on the **Get Info** pushbutton after selecting the object. You can see the revision history by clicking on the **Revision History** pushbutton (see the section below for details).

You can also unlock the object without checking in a new version to make it available for others. You would do this if you decide you don't want to make any changes in the object after all, or if someone else needs to make immediate changes in the object that you have locked. In the latter case, you can unlock the object, then check it out again when the other person has checked it back in with their changes. Use the **Unlock Format** pushbutton in the VCS toolbar to unlock selected objects.

> **Note:** See the section below on Renaming Objects for one use for the **Unlock Format** pushbutton.

## To Check In Objects

- Select the objects in the Format Browser, then drag them over the **Check In** pushbutton on the Format Browser toolbar and drop them on it, or click on the pushbutton

The **Check In Items** dialog box appears. This window is similar in most details to the **Check Out Items** dialog box described in the last section. The details include a text field for notes about the changes, a mode option, and an option for instructing Omnis what to do after checking in the objects.

The check-in mode is one of two radio buttons:

- **Add new revision**