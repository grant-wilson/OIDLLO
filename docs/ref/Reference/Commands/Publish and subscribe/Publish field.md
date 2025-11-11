# Publish field

Publishes an Omnis field to a System 7 edition file, enabling data sharing between applications and across a network.

**Platform:** macOS only (System 7)

**Parameters:**
- `field-name` â€“ The name of the field to publish
- `edition-name` â€“ Optional. The pathname and name for the edition file

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Publish field field-name [{edition-name}]
```

## Description

This command publishes the specified Omnis field in the specified edition. A full pathname can be given for the edition, that is, a specification for the volume and folder(s) in which you want to create the edition.

If the edition already exists, the data is published using the existing edition. Before other network users can "see" the edition, you must enable sharing for the Public Folder. This is possible only from the System 7 Finder (see System 7 user guide).

If you do not specify an `edition-name`, the existing edition for that field is used. If there is no existing edition for that field, the default edition name "library name-field name" is used.

The flag is set if the field is already published in that edition or if the field is successfully published. The command does nothing and clears the flag if System 7 is not running. If the command is used within a reversible block, the edition is canceled when the command is reversed.

When a field is newly published, none of the publisher options are set, so a `Publish now` command must be used to update the edition. If you want the edition to be updated automatically, the `Set publisher options` command must be used.

Fields published with this command are not shown with borders and are invisible to the user, that is, the Edit menu's Publisher options... cannot affect them. If you publish a local variable, its edition is canceled when the procedure terminates. Lists are published as tab-delimited text and pictures as PICT.

## Examples

```omnis
If sys(113)
   Publish field SALESTOTAL {HD80:Public Folder:Omnis-MyLbr-Sales Total}
End If
```

This creates the edition file "Omnis-MyLbr-Sales Total" in the folder "Public Folder" on the hard disk volume HD80.

```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publisher options (Publish on save) {CNAME,CTOTAL}
Prepare for edit
Enter data
Update files if flag set
```

## See also

- `Publish now`
- `Set publisher options`