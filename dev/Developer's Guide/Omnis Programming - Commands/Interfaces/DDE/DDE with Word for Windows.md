# DDE with Word for Windows

Word for Windows has good support for DDE as a client through its DDE Field facility and its macro programming language. The easiest way to get a field value from Omnis into Word is:

## Setting Up DDE Field

1. Start Omnis and switch on the server options with **Accept advise requests (Accept)** and **Advise on Redraw (Advise)**

2. In the Word document, select the **Insert >> Field** menu item

3. From the list of Word field types, choose **DDE Auto**

4. Add the name of Omnis, the Omnis library and Omnis field to the parameter line for the Word field:

```omnis
ddeauto Omnis7 DDE2 C_COMPANY
```

With the **Show field codes** option turned off, Word displays the Omnis field and updates it when the value changes. This method uses Word as the client, and you just need to enable Omnis as a DDE server. Word issues the 'advise request' when you create the field or when you open the document containing the field.

## Word Basic Integration

You can use Word Basic to set up DDE links to Omnis. Here is a simple example: