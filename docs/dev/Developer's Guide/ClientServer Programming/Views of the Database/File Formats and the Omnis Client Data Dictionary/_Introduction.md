# WHERE Clause Field Lists

If you build a list of the fields you want to use in the WHERE clause, you can use the `^` notation to specify a list of fields:

```omnis
; LIST1 contains two lines with the field names PCODE and PTOWN

wherenames('>',^LIST1)
```

This becomes:

```omnis
WHERE PCODE > @[PCODE] AND PTOWN > @[PTOWN]
```

## File Formats and the Omnis Client Data Dictionary

In order to construct a data dictionary of the user views in your client library, you should build a series of file format objects that structure the data into tables. See *Developing Client/Server Applications in Omnis* for an overview of Omnis client architecture and the material above on user views in this chapter as background.

> **Note:** A file format used with an Omnis data file defines the template for the types and lengths of the data to be stored in the data file. Several features of file format definition below are directly relevant only for data files, not for client/server libraries. The material below will summarize these features but full details are in the data file appendix.

You can define an unlimited number of file formats for a single library, each format consisting of up to 400 fields. A file format name can be up to 255 characters, of mixed case, and there is an option in the Preferences dialog (**File >> Omnis Preferences**) to make the name case-insensitive.