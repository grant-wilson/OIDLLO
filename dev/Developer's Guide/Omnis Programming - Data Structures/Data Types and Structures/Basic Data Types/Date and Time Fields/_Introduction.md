# Date and Time Fields

The date and time group of field types contains three basic subtypes: a four-byte (short) date, a two-byte (short) time, and an eight-byte (long) date and time. The following table summarizes the date and time subtypes:

## Date Time Subtypes

| Subtype | Storage (bytes) | Range |
|---------|----------------|-------|
| short date | 4 | 1900..1999 |
| short date | 4 | 1980..2079 |
| short date | 4 | 2000..2099 |
| short time | 2 | Minute resolution |
| `date time(#FDT)` | 8 | Formatted `#FDT`, to centiseconds |
| `date time(D m Y)` | 8 | Formatted `D m Y`, to centiseconds |

## Formatting Dates

You can format dates using the display formats you define with the field attributes tool box for windows or reports. You can also set these in the **Change date formats** dialog, which you can display through the **File >> Omnis Preferences >> Change Date Formats** menu item.

> **Note:** The long date and time subtypes are identical in value, only displaying differently in fields.