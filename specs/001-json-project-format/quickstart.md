# Quickstart Guide: JSON-Based Omnis Project Format

**Feature**: JSON-Based Omnis Project Format  
**Branch**: `001-json-project-format`  
**Audience**: Omnis developers implementing or using the JSON project format

## Overview

This guide helps you get started with the JSON-based Omnis project format, which enables version control, collaboration, and external editing for Omnis Studio 7 applications.

## Prerequisites

- Omnis Studio 7.0 or later
- Text editor for procedure files (VS Code, Sublime Text, Notepad++, etc.)
- Optional: Git or other version control system
- Optional: JSON Schema validator (e.g., ajv-cli)

## Quick Start: Exporting an Existing Library

### 1. Install the Import/Export Library

```omnis
# In Omnis Studio 7:
# 1. Open the OIDLLO import/export library
# 2. The library adds menu commands to the main menu
```

### 2. Export Your Library

```omnis
# 1. Open your existing Omnis library
# 2. Select: Menu > OIDLLO > Export to JSON Project
# 3. Choose destination directory
# 4. Export process generates:
#    - .omnisproj root file
#    - Component directories (windows/, menus/, tables/, etc.)
#    - Procedure files (.omh)
#    - Resource files (images, icons)
```

### 3. Explore the Generated Structure

```
MyProject/
├── .omnisproj                          # Root project file
├── windows/
│   ├── MainWindow.json                 # Window definition
│   └── procedures/
│       ├── MainWindow_construct.omh    # Window constructor
│       └── MainWindow_evClick.omh      # Click event handler
├── menus/
│   ├── FileMenu.json
│   └── procedures/
│       └── FileMenu_SelectItem.omh
├── tables/
│   ├── Customers.json                  # Table structure
│   └── procedures/
│       └── Customers_validate.omh
├── reports/
│   └── InvoiceReport.json
├── searches/
│   └── CustomerSearch.json
└── resources/
    └── images/
        └── logo.png
```

### 4. View in Text Editor

Open any JSON file or procedure file (.omh) in your text editor:

```json
// .omnisproj example
{
  "schemaVersion": "1.0.0",
  "projectName": "MyProject",
  "omnisVersion": "7.0",
  "metadata": {
    "createdDate": "2025-11-11T10:00:00Z",
    "modifiedDate": "2025-11-11T10:00:00Z",
    "author": "Developer Name"
  },
  "components": {
    "windows": ["windows/MainWindow.json"],
    "menus": ["menus/FileMenu.json"],
    "tables": ["tables/Customers.json"],
    "reports": [],
    "searches": []
  }
}
```

## Quick Start: Creating a New Project

### 1. Use Template Files

```bash
# Copy provided templates to new directory
cp -r templates/minimal-project/ MyNewProject/
cd MyNewProject/
```

### 2. Edit Root Project File

Edit `.omnisproj`:

```json
{
  "schemaVersion": "1.0.0",
  "projectName": "MyNewProject",
  "omnisVersion": "7.0",
  "metadata": {
    "createdDate": "2025-11-11T10:00:00Z",
    "modifiedDate": "2025-11-11T10:00:00Z",
    "author": "Your Name"
  },
  "libraryAttributes": {
    "$author": "Your Name",
    "$desc": "My new Omnis project"
  },
  "components": {
    "windows": ["windows/MainWindow.json"],
    "menus": [],
    "tables": [],
    "reports": [],
    "searches": []
  }
}
```

### 3. Create a Window

Create `windows/MainWindow.json`:

```json
{
  "schemaVersion": "1.0.0",
  "componentType": "window",
  "name": "MainWindow",
  "metadata": {
    "createdDate": "2025-11-11T10:00:00Z",
    "modifiedDate": "2025-11-11T10:00:00Z"
  },
  "attributes": {
    "windowType": "client",
    "width": 800,
    "height": 600,
    "visible": true,
    "resizable": true
  },
  "fields": [],
  "buttons": [],
  "procedures": [
    {
      "name": "construct",
      "procedureType": "method",
      "filePath": "windows/procedures/MainWindow_construct.omh"
    }
  ]
}
```

### 4. Add Procedure Code

Create `windows/procedures/MainWindow_construct.omh`:

```omnis
; MainWindow constructor
Calculate $cinst.$title as 'My New Project'
```

### 5. Import to Omnis

```omnis
# In Omnis Studio 7:
# 1. Select: Menu > OIDLLO > Import JSON Project
# 2. Select your .omnisproj file
# 3. Import creates a new library
# 4. Open and test your window
```

## Common Workflows

### Edit Procedure Code Externally

1. **Export project** to JSON
2. **Open procedure file** in text editor
3. **Edit code** and save
4. **Import project** back to Omnis
5. **Test changes** in Omnis Studio

### Version Control with Git

```bash
# Initialize repository
git init
git add .
git commit -m "Initial commit of Omnis project"

# Create feature branch
git checkout -b feature/new-window

# Make changes to JSON files or procedures
# Commit changes
git add windows/NewWindow.json
git add windows/procedures/NewWindow_*.omh
git commit -m "Add new window for customer management"

# Push to remote
git push origin feature/new-window
```

### Review Changes in Diff Tool

```bash
# View changes to window definition
git diff windows/MainWindow.json

# View changes to procedure code
git diff windows/procedures/MainWindow_evClick.omh
```

### Collaborate with Team

1. **Team member 1** exports library to JSON
2. **Commit to Git** and push
3. **Team member 2** pulls changes
4. **Reviews diffs** in text editor or Git UI
5. **Imports updated project** to Omnis
6. **Tests changes** locally

### Add New Component

1. **Create component JSON file** (e.g., `windows/NewWindow.json`)
2. **Add procedure files** in component's procedures directory
3. **Update `.omnisproj`** to reference new component:

```json
{
  "components": {
    "windows": [
      "windows/MainWindow.json",
      "windows/NewWindow.json"  // Add this line
    ],
    ...
  }
}
```

4. **Import project** to see new component

## Validation

### Validate Schema Compliance

Using ajv-cli:

```bash
# Install ajv-cli globally
npm install -g ajv-cli

# Validate root project file
ajv validate -s contracts/omnisproj.schema.json -d .omnisproj

# Validate window file
ajv validate -s contracts/window.schema.json -d windows/MainWindow.json

# Validate all component files
ajv validate -s contracts/window.schema.json -d "windows/*.json"
```

### Common Validation Errors

**Missing required field:**
```
Error: data must have required property 'schemaVersion'
Fix: Add "schemaVersion": "1.0.0" to JSON
```

**Invalid identifier:**
```
Error: data.name must match pattern "^[a-zA-Z][a-zA-Z0-9_]{0,31}$"
Fix: Ensure name starts with letter, only alphanumeric/underscore, max 32 chars
```

**Invalid file path:**
```
Error: data.procedures[0].filePath must match pattern
Fix: Use forward slashes, ensure .omh extension
```

## Tips and Best Practices

### Naming Conventions

- **Components**: Use PascalCase (e.g., `MainWindow`, `CustomerTable`)
- **Procedures**: Component name + method name (e.g., `MainWindow_construct.omh`)
- **Directories**: Lowercase plural (e.g., `windows/`, `menus/`)

### File Organization

```
windows/
├── MainWindow.json
├── SettingsWindow.json
└── procedures/
    ├── MainWindow_construct.omh
    ├── MainWindow_evClick.omh
    ├── SettingsWindow_construct.omh
    └── SettingsWindow_evClick.omh
```

Keep all procedures for a component type in one procedures directory.

### Version Control

**Do commit:**
- All JSON files (.omnisproj, component files)
- All procedure files (.omh)
- Schema files
- Documentation

**Don't commit:**
- Omnis .lbs library files
- Temporary files
- Build artifacts
- Data files (unless needed for testing)

### Code Formatting

- **Indent JSON files** with 2 spaces
- **Use UTF-8 with BOM** for procedure files
- **Normalize line endings** to LF in repository

### Testing Changes

After editing externally:
1. Validate schemas
2. Import to test library (not production)
3. Test all modified components
4. Run round-trip export to verify integrity

## Troubleshooting

### Import Fails with Schema Error

**Problem**: JSON file doesn't validate against schema

**Solution**:
1. Run schema validator to identify issue
2. Check required fields present
3. Verify data types match schema
4. Fix validation errors and retry

### Procedure Code Not Imported

**Problem**: Procedure file referenced but not found

**Solution**:
1. Verify file path in JSON matches actual file location
2. Check forward slashes used in path
3. Ensure .omh extension present
4. Verify UTF-8 with BOM encoding

### Component Relationships Broken

**Problem**: Window inherits from parent, but parent not found

**Solution**:
1. Verify parent component referenced in .omnisproj
2. Check parent component file exists
3. Import parent component before child
4. Verify component names match exactly

### Binary Resources Missing

**Problem**: Images or icons not loaded

**Solution**:
1. Verify resource files in resources/ directory
2. Check JSON references use correct relative paths
3. Ensure resource files in supported formats (PNG, ICO, etc.)
4. Verify resource files copied during export

## Next Steps

- **Read the data model**: See `data-model.md` for complete entity definitions
- **Review schemas**: See `contracts/` directory for JSON Schema definitions
- **Study examples**: See `examples/` directory for sample project files
- **Implement import/export**: See implementation guide for Omnis coding details

## Support

- **Documentation**: `/specs/001-json-project-format/`
- **Schema Reference**: `/specs/001-json-project-format/contracts/`
- **Issues**: Report problems via project issue tracker

## Related Documentation

- [Feature Specification](spec.md) - Complete requirements and user stories
- [Data Model](data-model.md) - Detailed entity definitions
- [Research Findings](research.md) - Technical decisions and rationale
- [Schema Contracts](contracts/README.md) - JSON Schema documentation
