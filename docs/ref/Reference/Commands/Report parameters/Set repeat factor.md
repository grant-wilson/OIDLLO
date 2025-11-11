# Set repeat factor

Specifies the number of copies of the record section to be printed on a report.

**Platform:** All

**Parameters:** Number (the repeat factor)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set repeat factor [{number}]
```

This command specifies the number of copies of the record section to be printed. It overrides the repeat factor specified in the report parameters dialog for the current report. The `Set repeat factor` command is particularly useful when printing multiple labels. 

The setting remains in force until the next `Set report name` command. If the repeat factor is left blank (or evaluates to zero), then the printing of the record sections of a report is suppressed completely; all heading sections, totals and subtotals are still calculated correctly.

## Examples

```omnis
Set report main file {FLABELS}
Set report name RLABELS
Set labels across page {3}
Set repeat factor {2}
Set label width {3.4}
Print report
```