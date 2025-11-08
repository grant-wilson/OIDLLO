Publish field

Platform: Mac only
Parameters:
Syntax:

Reversible:

YES

Flag affected:

YES

Field name  Edition name
Publish field field-name [{edition-name}]

This command publishes the specified Omnis field in the specified edition. A full pathname can be given
for the edition, that is, a specification for the volume and folder(s) in which you want to create the edition.
For example
If sys(113)

Publish field SALESTOTAL {HD80:Public Folder:Omnis-MyLbr-Sales Total}

End If

This creates the edition file "Omnis-MyLbr-Sales Total" in the folder "Public Folder" on the hard disk
volume HD80. If the edition already exists, the data is published using the existing edition. Before other
network users can "see" the edition, you must enable sharing for the Public Folder, this is possible only from
the System 7 Finder (see System 7 user guide).

If you do not specify an edition name, the existing edition for that field is used; if there is no existing edition
for that field, the default edition name "library name-field name" is used.

The flag is set if the field is already published in that edition or if the field is successfully published. The
command does nothing and clears the flag if System 7 is not running. If the command is used within a
reversible block, the edition is canceled when the command is reversed.

When a field is newly published, none of the publisher options are set, so a Publish now command must be
used to update the edition. If you want the edition to be updated automatically, the Set publisher options
command must be used.

Fields published with this command are not shown with borders and are invisible to the user, that is, the
Edit menu's Publisher options... cannot affect them. If you publish a local variable, its edition is canceled
when the procedure terminates. Lists are published as tab-delimited text and pictures as PICT.
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publisher options (Publish on save) {CNAME,CTOTAL}
Prepare for edit
Enter data
Update files if flag set

