# Lotus Notes

Lotus Notes is a client server package that lets you share data with other users. It contains a database facility, email, and other facilities for sharing objects. In particular, you can replicate data on different Notes servers, and Notes automatically keeps the replicated data synchronized.

## Requirements

You must have the Dynamic Link Library `NOTES2O7.DLL` in your `EXTERNAL` directory. Omnis supports Lotus Notes version 3.0 and later.

## Data Types

The Notes data types map to specific Omnis types:

| Notes | Omnis |
|-------|-------|
| Text | Character (15000) |
| Date range | Character |
| Number range | Character |
| RTF | Character |
| Text List | first column of a single char column list in Omnis |
| Date-time | date time |
| Number | Number |
| Note ID | Number |

### Limitations

There are some limitations on transferring data from Notes to Omnis: