# Exporting Text Files for DTP

To prepare a text file for use with desktop publishing (DTP) programs like PageMaker and Ventura Publisher, an ordinary report format can be printed to file. Use the **Send to file** command followed by **Print report** in the normal way, but make sure the left-hand margin is zero.

The fields in the record section can include the tag names for the styles used in the DTP system. For instance, the text field:

```omnis
<Bullet1>[NAME]
```

will export the `NAME` field and in PageMaker, it will take on the Bullet1 style. The equivalent for Ventura is:

```omnis
@Bullet1 = [NAME]
```

When DTP programs import text files, they usually give you an option to read the style tag names. Make sure that the option is selected before importing the file. Your tag names will not be recognized unless they start each paragraph.

# Rebuilding Connections

Sequence fields can be used to rebuild connections when importing connected files, provided that a suitable field is created to store them. Take, for example, a parent and child file where the only unique field in the parent is a sequence field `PSEQ`. When exporting, `PSEQ` is exported along with both parent and child data files.