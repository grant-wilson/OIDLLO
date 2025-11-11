# Building Libraries

Click on the **Build** pushbutton.

Omnis builds the library, displaying a temperature bar showing the completion status of the build.

## Labels

In long-term projects, the objects in a project's libraries usually undergo many releases. The VCS tracks these releases and can reproduce them from older revisions using labels. A label is a string of up to fifty characters that you assign to a library. The label applies to the library and to the most recent revision of all the objects in the library. So when you are ready to call a particular configuration of object revisions complete and release them, you label the library with the release name (for example, "PIM version 3", "TOURS v 2.1 Beta 2", or some similar name).

You can see the library's label and each object's label in the information windows for libraries and objects.

### Assigning a Label to Libraries

To assign a label to one or more libraries:

1. Select the library or libraries in the VCS window and click on the **Label** pushbutton
2. In the resulting dialog box, type in the label and click **OK**

The **Build** pushbutton lets you build a labeled library (see the section on Building Projects above). You can also copy a specific revision of an object by identifying it through its label. See the description of the **Copy Out** pushbutton in the section on Managing Objects below.