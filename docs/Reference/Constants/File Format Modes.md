# File Format Modes

The file format mode determines how Omnis accesses the data for that file (`$filemode`). The default mode for file formats is read/write.

| Constant | Description |
|----------|-------------|
| `kReadwrite` | Read/write access |
| `kReadonly` | Read-only access |
| `kMemory` | A memory only file |
| `kClosed` | A closed file |