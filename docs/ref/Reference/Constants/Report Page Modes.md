# Report Page Modes

The report page mode affects when page breaks occur while a report is printing (`$pagemode`):

| Constant | Description |
|----------|-------------|
| `kNobreak` | No page break |
| `kNewpage` | Always start new page |
| `kTestspace` | Start page if less than `$pagespacing` available |