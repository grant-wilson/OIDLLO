# Print report

Prints a full copy of the report to the selected output using the current report format.

**Platform:** All

**Parameters:**
- `Use search` â€“ Only prints records matching the current search format
- `Ask for job setup` â€“ (Macintosh only) Prompts for job setup

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Print report [([Use search][,Ask for job setup])]
```

This command prints a full copy of the report to the selected output using the current report format. The current sort fields and main file or main list are specified as part of the report parameters. If the main file has not been set in the report format, then the current main file is used. This command cannot be used to generate Client/server reports (see `Print record`, example 2).

`Print report` does not use the current record buffer but a special memory buffer to load in and sort records. Thus, `Print report` does not affect `Prepare for` mode and does not lose current records. If the report is printed from a list, data is read directly from the report main list, as specified in the parameters for the report. `#L` is unaffected.

All the parameters in the format can be overridden using the appropriate commands, for example, `Set left margin`.

All records are printed unless the `Use search` option is specified. In this case, only the records matching the current search format are printed. It is not necessary to use `Prepare for print` before `Print report`.

The flag is cleared if the report is canceled before completion by the user or in the event of an error. Most errors will display a message but will not cause Omnis to quit all procedures.

## Examples

```omnis
Set report main file {f_client}
Set report name r_letters
Clear sort fields
Set sort field ORDERCODE
Send to screen
Print report
```

## See also

`Set report main file`, `Set sort field`