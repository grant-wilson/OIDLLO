# Installed Menu Procedures

Installed menus often represent a subsystem of the application. You can make programming and maintenance easier for the subsystem if you reserve specific procedures in the menu object.

## Procedure Number Conventions

| Procedure Range | Purpose |
|----------------|---------|
| `0` | Initialization procedure |
| `440-459` | Initialization procedures called by procedure `0` |
| `460-469` | Help procedures relevant to the subsystem |
| `470-479` | Security procedures for enabling and disabling items based on security level |
| `480-489` | Reusable window control procedures |
| `490-494` | Reusable library control procedures |
| `495` | Format variable declarations |