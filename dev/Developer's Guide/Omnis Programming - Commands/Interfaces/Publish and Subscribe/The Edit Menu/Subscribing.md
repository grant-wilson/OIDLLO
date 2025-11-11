# Subscribing

**Subscribe to** and **Subscriber options** on the Edit menu let you subscribe Omnis fields to published data. The editions to which you can subscribe a field can be on the same workstation or on a shared network volume. System 7 allows any user to share data with other users via the network.

## Subscribing an Entry Field

To subscribe an entry field on a window:

1. Get into enter data mode and Tab to the required field
2. Select **Subscribe to** from the Edit menu

The Subscribe to dialog lists all the available editions. Selecting the **Desktop** button allows you to select editions from network volumes. As you click on each edition name, the contents of the edition are shown in the preview area. When you have located the data:

3. Select the **Subscribe** button

The field is shown with a 75% gray border when the user tabs into it. The next action that needs to be taken is to set up the subscriber options.

4. Open the Edit menu and select **Subscriber options** or double-click on the subscribed field

The subscriber options dialog allows you to manually update the field with the latest value of the edition by clicking on the **Get Edition Now** button. Alternatively, you can select the **Automatically** option, which causes the field to be updated when the value in the edition is modified. When there is a window open which contains subscribed fields, they are redrawn automatically when the field is updated.

Option-clicking on a subscriber field is the same as selecting the **Open publisher** pushbutton on the subscriber options dialog window, i.e., it launches the library responsible for publishing the edition, with the appropriate document. Take, for example, the case where you have subscribed a character field to a word-processor document. Option-clicking on the subscribed field opens the word-processor with the document as the top window.

## Subscribing Lists

Lists can be subscribed to an edition which uses tab-delimited character format. The process is exactly the same as for an entry field except that you don't have to select enter data mode or tab to the field to select it. Simply click on the list field and select the **Subscribe to...** option as before. It is the underlying list data structure that is subscribed; the order of the columns shown in the window are not relevant, except in that they determine what is made visible on the window.

The data is read into the list in the same way as it would with a spreadsheet, i.e. a line of text which forms a row in the list. If the fields used in the Omnis list definition are not character fields, the text will be converted to the correct data type.

## Events

The `#SENT` event is generated when a subscriber is updated.

If a window is open and there is a current field, the following events are sent to the current field:

- `#AFTER` event with `#ER` set to 8
- `#SENT` with `#EF=0` and `#EN` equal to the fieldname of the subscriber
- `#BEFORE`

Using a simple library control procedure, you can ensure that the user is notified when a subscribed field changes:

```omnis
If #SENT
   OK Message {Subscriber [#EN] has been updated}
End If
```