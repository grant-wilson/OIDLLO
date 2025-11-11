# Omnis SQL

## Set Batch Size

```omnis
Set batch size { 35 }
```

## Database Name Conventions

**Note:** INGRES converts all table and column names to lower case and is case-insensitive.

## Connection Configuration

Omnis SQL does not use the `Set username` or `Set password` commands. Use the `Set hostname` command to identify the data file that contains the tables you want to access.

```omnis
Set hostname { data file path and name }
```