# Data Files

Omnis data files store all the records and indexes either entered by the user or downloaded from a server. The number of files and indexes per data file is unlimited. Similarly, there is no limit to the number of open data files.

A data file consists of up to 15 segments. The segments are named with `.DFn` extensions where n starts from 1, 2 to 8, 9, 0 and then B to F, for example, `MYDATA.DF1`, `MYDATA.DF2`, ..., `MYDATA.DFF`.

## Current Data File

When a data file is opened, it becomes the "current" data file. From then on, references to file formats are assumed to refer to that data file unless overridden by `Set default data file` or `Set current data file`, or unless prefixed by a data file name, for example, `Data1.Files`.

## Related Commands

- `Open data file`
- `Prompt for data file`
- `Create data file`
- `Close data file`
- `Set current data file`
- `Set default data file`
- `Floating default data file`
- `Open lookup file`
- `Close lookup file`