# Publishing and Subscribing

When you publish a field or report, you create a file called an **edition** that stores the latest value of the object. If the edition is placed in a shared folder, it becomes available to other users on the network. When an edition is published, you can specify a name for the edition. The default edition name is 'Document-Object name', for example 'MyLib-List1'.

A **subscriber** is an Omnis field or list whose value is obtained from an edition. When a field is subscribed (that is, turned into a subscriber), you specify an edition name which could be in a shared folder of another Macintosh.

## Visual Indicators

When fields (including lists) are published or subscribed, they are shown with a border when the user tabs or clicks into the field. The borders are gray and differ in darkness for publishers and subscribers.

## Data Transfer

Data is transferred as text or PICT. Lists are published as tab-delimited text and will directly transfer into a spreadsheet or graph plotting package. You can easily publish one list and subscribe another list to the published one.

## Managing Editions

The **Open Editions List** item on the Options menu of the Debugger (see Debugging the Application) opens a procedure window listing all the current publishers and subscribers. This shows in the PROC column those editions which have been set up by procedure command and are invisible to the user.

Publishers and subscribers are not canceled when the library terminates. The `#EDITIONS` system format in the library stores the list of publishers and subscribers.

## The Edit Menu

The Edit menu contains three items that allow you to publish and subscribe Omnis fields and reports:

- Create publisher