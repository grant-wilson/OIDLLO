Calculate #1 as table1.$tabrobjs.$clearexceptions

Using the Notation with Formats in Library File
This example checks the size of a window format before allowing it to be duplicated.  The attribute
$disksize can be used for any format.

If $windows.WindowMain.$disksize>5000

OK message {WindowMain occupies too much disk space to  duplicate}

Else

Duplicate format {WindowMain/WinCopy}

End If

This renames the report format “Report1” to “Report2”.

If $reports.Report1.$name.$assign('Report2')

Ok message {Report renamed}

Else

Ok message {Can't rename report}

End If

