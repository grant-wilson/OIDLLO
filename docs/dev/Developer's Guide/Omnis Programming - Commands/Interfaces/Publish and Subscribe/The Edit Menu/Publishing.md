# Publishing and Subscribing

## Menu Options

- Subscribe to
- Publisher options
- Subscriber options

The last option changes from Publisher to Subscriber according to whether you tab into a field which has been published or into one which has been subscribed. When a field is published or subscribed, it is the value in the current record buffer which is used, not the value shown on the window. The value typed into a field is written to the buffer as the user tabs out of the field.

## Publishing

### Publishing an Entry Field

To publish an entry field on a window:

1. Get into enter data mode, then Tab to or click in the required field

2. While in the field, select **Create publisher** from the Edit menu

3. The edition name can be left at the default value

4. Select the **Publish** button

The field is shown with a 50% gray border when the user tabs into it.

### Configuring Publisher Options

The next action that needs to be taken is to set up the publisher options:

- Open the Edit menu and select **Publisher options**, or double-click on the published field

The publisher options dialog allows you to manually update the edition with the latest value of the field by clicking on the **Send Edition Now** button. Alternatively, you can select the **On Save** option which causes the field to be published when the value in the current record buffer is modified. In this case, that would be whenever the user tabs out of the entry field.

### Publishing Lists

Lists can be published in tab-delimited character format. The process is exactly the same as for an entry field except that you don't have to select enter data mode or tab to the field to select it. Simply click on the list field and select the **Create publisher** item as before. It is the data held in the underlying list data structure that is published; the fields displayed on the window list are not relevant.

The format for the published data is suitable for importing to a spreadsheet, i.e. each row of the list is converted to text and forms a line of text in the edition, and each field is separated from the last by a tab character.

For a list, **Publish On Save** means at a `#AFTER` event for that list.

### Publishing Reports

Reports can also be published as tab-delimited character format. Each library can have only one report edition open at a time; this is the same edition as used for ad hoc reports. The default edition name is `LibraryName-report`. If another name is chosen, the previous report edition is canceled.

Before printing the report:

1. Use the **Set Report Destination** option in the File menu to choose the **Publish** radio button
2. Select the **Publish** pushbutton to accept the default name for the publisher
3. Print the report in the usual way (a default file name will be offered)

### Publishing Ad Hoc Reports

Ad hoc reports can be published by using the **Export** option. Clicking on the disc icon brings up the export dialog so you can select an export format and destination.