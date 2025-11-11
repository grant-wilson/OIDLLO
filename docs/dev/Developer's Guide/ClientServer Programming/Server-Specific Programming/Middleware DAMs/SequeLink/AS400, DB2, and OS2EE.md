# Database Compatibility

This is compatible with DB2 and OS/2EE.

## DB2

DB2 requires that you create a tablespace before creating a table. Use the `CREATE TABLESPACE` statement to do this.

## AS/400, DB2, and OS/2EE

The SequeLink DAM accepts incoming select variables in the following formats:

- `YYYY-MM-DD-HH.MM.SS.NNNNNN`
- `MM@DD@YYYY` (with `<USADATE>`)
- `DD@MM@YYYY` (with `<EURODATE>`, the default)
- `HH@MM@SS`

where `@` translates to one of the characters backslash, colon, or period.

**Note:** The second and third formats are ambiguous. Use the server-specific keywords `<USADATE>` and `<EURODATE>` to tell Omnis which formats to use. If you specify no format, the DAM uses `<EURODATE>` (Day/Month/Year) as the default.