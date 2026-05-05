# Omnis Programming Language Documentation Index

## Welcome to the Omnis Programming Environment

This index serves as the primary entry point for LLM copilot assistants to understand and navigate the Omnis Programming environment documentation. Omnis is a powerful client/server application development platform with over 450 built-in commands and comprehensive database connectivity.

## Documentation Structure

The documentation is organized into two main sections:

### 1. Reference Documentation ([`/docs/ref/`](/docs/ref/))
Technical reference for looking up specific commands, functions, attributes, and constants.

### 2. Developer's Guide ([`/docs/dev/`](/docs/dev/))
Conceptual guides, tutorials, and best practices for developing Omnis applications.

---

## Quick Start Guide for LLM Assistants

### Essential Concepts

1. **Omnis is a Client/Server Development Platform**
   - Builds database-driven applications
   - Supports multiple database backends (Oracle, SQL Server, Informix, Ingres, Rdb, SequeLink)
   - Uses a Pascal-like interpreted programming language
   - Event-driven architecture with forms, windows, and reports

2. **Core Programming Paradigm**
   - **Commands**: English-like imperatives (e.g., `Calculate`, `Open window`, `Perform SQL`)
   - **Procedures**: Reusable code blocks attached to windows, menus, and forms
   - **Events**: User interface actions that trigger procedures
   - **Variables**: Local, format, and hash variables with various scopes

3. **Database Connectivity**
   - Direct access through Data Access Modules (DAMs)
   - SQL commands integrated into the language
   - Transaction management support
   - Session-based connection handling

---

## Navigation Guide by Task

### When helping users with specific tasks, reference these sections:

#### Building User Interfaces
- **Windows & Forms**: [`/docs/dev/Developer's Guide/Building Windows/`](/docs/dev/Developer's%20Guide/Building%20Windows/)
- **Menus**: [`/docs/dev/Developer's Guide/Building Menus/`](/docs/dev/Developer's%20Guide/Building%20Menus/)
- **Reports**: [`/docs/dev/Developer's Guide/Developing Reports/`](/docs/dev/Developer's%20Guide/Developing%20Reports/)
- **Window Attributes**: [`/docs/ref/Reference/Attributes/Window*.md`](/docs/ref/Reference/Attributes/)

#### Database Programming
- **Client/Server Programming**: [`/docs/dev/Developer's Guide/ClientServer Programming/`](/docs/dev/Developer's%20Guide/ClientServer%20Programming/) (98 files - LARGEST SECTION)
- **SQL Commands**: [`/docs/ref/Reference/Commands/Sessions and Cursors/`](/docs/ref/Reference/Commands/Sessions%20and%20Cursors/)
- **Database Administration**: [`/docs/dev/Developer's Guide/Database Administration/`](/docs/dev/Developer's%20Guide/Database%20Administration/)
- **Data Type Mappings**: [`/docs/dev/Developer's Guide/Appendix DAM Data Type Mappings/`](/docs/dev/Developer's%20Guide/Appendix%20DAM%20Data%20Type%20Mappings/)

#### Core Programming
- **Commands Overview**: [`/docs/ref/Reference/Commands/About the Omnis Commands.md`](/docs/ref/Reference/Commands/About%20the%20Omnis%20Commands.md)
- **Command Structure**: [`/docs/dev/Developer's Guide/Omnis Programming - Commands/`](/docs/dev/Developer's%20Guide/Omnis%20Programming%20-%20Commands/)
- **Data Structures**: [`/docs/dev/Developer's Guide/Omnis Programming - Data Structures/`](/docs/dev/Developer's%20Guide/Omnis%20Programming%20-%20Data%20Structures/)
- **Functions**: [`/docs/ref/Reference/Functions/`](/docs/ref/Reference/Functions/)
- **Variables & Parameters**: [`/docs/ref/Reference/Commands/Parameters and variables/`](/docs/ref/Reference/Commands/Parameters%20and%20variables/)

#### Control Flow & Logic
- **Constructs**: [`/docs/ref/Reference/Commands/Constructs/`](/docs/ref/Reference/Commands/Constructs/) (If-Then-Else, Loops, Switch)
- **Procedures**: [`/docs/ref/Reference/Commands/Procedures/`](/docs/ref/Reference/Commands/Procedures/)
- **Events**: [`/docs/ref/Reference/Commands/Events/`](/docs/ref/Reference/Commands/Events/)
- **Error Handlers**: [`/docs/ref/Reference/Commands/Error handlers/`](/docs/ref/Reference/Commands/Error%20handlers/)

#### Data Manipulation
- **Lists**: [`/docs/ref/Reference/Commands/Lists/`](/docs/ref/Reference/Commands/Lists/)
- **Fields**: [`/docs/ref/Reference/Commands/Fields/`](/docs/ref/Reference/Commands/Fields/)
- **Calculations**: [`/docs/ref/Reference/Commands/Calculations/`](/docs/ref/Reference/Commands/Calculations/)
- **Changing Data**: [`/docs/ref/Reference/Commands/Changing data/`](/docs/ref/Reference/Commands/Changing%20data/)

---

## Command Categories Reference

The Omnis language includes 43 command categories. Here are the most important ones:

### Database & SQL
- **Sessions and Cursors**: Database connection management
- **Select tables**: SQL SELECT operations
- **SQL scripts**: Execute SQL scripts
- **Logon**: Database authentication
- **Client import files**: Import data from files

### User Interface
- **Windows**: Window manipulation commands
- **Menus**: Menu creation and control
- **Enter data**: Data entry forms
- **Toolbars**: Toolbar management
- **Messages**: User notifications

### Data Processing
- **Lists**: List manipulation (arrays/collections)
- **List lines**: Individual list row operations
- **Fields**: Field-level operations
- **Calculations**: Expression evaluation
- **Finding data**: Search operations
- **Sort fields**: Data sorting

### Program Control
- **Constructs**: If/Then/Else, Loops, Switch statements
- **Procedures**: Procedure calls and returns
- **Events**: Event handling
- **Error handlers**: Error management
- **Debugger**: Debugging support

### File & System
- **Data files**: Omnis data file operations
- **Data file management**: File maintenance
- **Files**: General file operations
- **Libraries**: Library management
- **Operating system**: OS-level commands
- **Clipboard**: Copy/paste operations

### Import/Export
- **Importing and Exporting**: Data transfer
- **Exchanging data**: Inter-application data exchange
- **Formats**: Data formatting
- **Reports and Printing**: Report generation
- **Report destinations**: Output options

---

## Key Reference Sections

### Attributes ([`/docs/ref/Reference/Attributes/`](/docs/ref/Reference/Attributes/))
- **Standard attributes**: Common object properties
- **$root attributes**: Global system attributes
- **Library attributes**: Library-specific properties
- **Window/Report/List attributes**: UI component properties

### Functions ([`/docs/ref/Reference/Functions/`](/docs/ref/Reference/Functions/))
Over 100 built-in functions for:
- String manipulation
- Mathematical operations
- Date/time handling
- List operations
- System information

### Constants ([`/docs/ref/Reference/Constants/`](/docs/ref/Reference/Constants/))
Predefined constants for:
- System values
- Error codes
- Data types
- UI elements

### Hash Variables ([`/docs/ref/Reference/Hash Variables/`](/docs/ref/Reference/Hash%20Variables/))
System variables providing:
- Runtime information
- Error states
- System configuration
- User context

---

## Common Programming Patterns

### Basic Database Query
```omnis
Set current session { session_name }
Start session { DATABASE_TYPE }
Perform SQL { SELECT * FROM table_name }
Build list from select table
```

### Window Creation
```omnis
Open window { window_name }
Enter data
Update files
Close window { window_name }
```

### List Processing
```omnis
Set current list #L1
Define list { column1, column2 }
For each line in list
  Calculate lv_value as #L1.column1 + #L1.column2
End For
```

### Error Handling
```omnis
On error goto error_handler
; ... code that might error ...
Quit procedure
error_handler:
OK message { Error: [#ERRTEXT] }
```

---

## Developer Guide Structure

### Core Development (Start Here)
1. [`/docs/dev/Developer's Guide/Building Windows/`](/docs/dev/Developer's%20Guide/Building%20Windows/) - UI development basics
2. [`/docs/dev/Developer's Guide/Developing ClientServer Applications in Omnis/`](/docs/dev/Developer's%20Guide/Developing%20ClientServer%20Applications%20in%20Omnis/) - Application architecture
3. [`/docs/dev/Developer's Guide/ClientServer Programming/`](/docs/dev/Developer's%20Guide/ClientServer%20Programming/) - Database programming (98 files)
4. [`/docs/dev/Developer's Guide/Omnis Programming - Data Structures/`](/docs/dev/Developer's%20Guide/Omnis%20Programming%20-%20Data%20Structures/) - Variables and data types
5. [`/docs/dev/Developer's Guide/Omnis Programming - Commands/`](/docs/dev/Developer's%20Guide/Omnis%20Programming%20-%20Commands/) - Command usage

### Advanced Topics
- [`/docs/dev/Developer's Guide/Database Administration/`](/docs/dev/Developer's%20Guide/Database%20Administration/) - DBA tasks
- [`/docs/dev/Developer's Guide/Debugging the Application/`](/docs/dev/Developer's%20Guide/Debugging%20the%20Application/) - Debugging tools
- [`/docs/dev/Developer's Guide/Version Control/`](/docs/dev/Developer's%20Guide/Version%20Control/) - Source control
- [`/docs/dev/Developer's Guide/Deploying the Application/`](/docs/dev/Developer's%20Guide/Deploying%20the%20Application/) - Deployment

### Appendices (Reference Material)
- [`/docs/dev/Developer's Guide/Appendix Omnis Data Files/`](/docs/dev/Developer's%20Guide/Appendix%20Omnis%20Data%20Files/) - Native file format
- [`/docs/dev/Developer's Guide/Appendix Ad Hoc Reports/`](/docs/dev/Developer's%20Guide/Appendix%20Ad%20Hoc%20Reports/) - Report generation
- [`/docs/dev/Developer's Guide/Appendix DAM Data Type Mappings/`](/docs/dev/Developer's%20Guide/Appendix%20DAM%20Data%20Type%20Mappings/) - Database type mappings
- [`/docs/dev/Developer's Guide/Appendix Converting Previous Omnis Applications/`](/docs/dev/Developer's%20Guide/Appendix%20Converting%20Previous%20Omnis%20Applications/) - Migration guides

---

## Omnis 7 Engine Constraints (OIDLLO Project)

> Critical behaviours that differ from intuition. Violating these causes silent failures or runtime errors.

### Format Creation in Another Library

**`New format {Type/Name}` always creates in the running (source) library**, regardless of `Set design library`. To create a format in a different library, use the notation method:

```omnis
;; Correct — creates the format directly in the target library
Calculate gNewObj as $libs.[gCurrentLib].$formats.$add(kMenu,'MyMenu')
```

Valid type constants: `kMenu`, `kWindow`, `kFile`, `kReport`, `kSearch`.

### Unqualified Format Collection References

**Unqualified `$menus.[x]`, `$windows.[x]`, `$files.[x]`, `$searchs.[x]`, `$reports.[x]` resolve to the *design* library**, not the running library. Always qualify with the target library when working across libraries:

```omnis
;; Wrong — silently targets design library
Calculate gNewProc as $menus.[lMenuName].$procs.$add()

;; Correct — explicitly targets the intended library
Calculate gNewProc as $libs.[gCurrentLib].$menus.[lMenuName].$procs.$add()
```

### `Save format` and the Design Library

`Save format {name}` saves the named format in the **design library**. Call `Set design library {[libName]}` before any `Save format` calls, or — better — always use `$libs.[gCurrentLib]` qualified paths so there is no hidden dependency on the design library setting.

### Procedure Length Limit

**Maximum 120 commands per procedure.** Split longer procedures into numbered sub-procedures called from the parent.

---

## Best Practices for LLM Assistants

### When Answering Questions:

1. **For Command Syntax**: Reference [`/docs/ref/Reference/Commands/[category]/[command].md`](/docs/ref/Reference/Commands/)
2. **For Concepts**: Start with [`/docs/dev/Developer's Guide/`](/docs/dev/Developer's%20Guide/) relevant section
3. **For Attributes**: Check [`/docs/ref/Reference/Attributes/`](/docs/ref/Reference/Attributes/)
4. **For Functions**: Look in [`/docs/ref/Reference/Functions/`](/docs/ref/Reference/Functions/)

### Common User Needs:

1. **"How do I connect to a database?"**
   - Direct to: [`/docs/dev/Developer's Guide/ClientServer Programming/`](/docs/dev/Developer's%20Guide/ClientServer%20Programming/)
   - Key commands: `Set current session`, `Start session`, `Logon`

2. **"How do I create a window/form?"**
   - Direct to: [`/docs/dev/Developer's Guide/Building Windows/`](/docs/dev/Developer's%20Guide/Building%20Windows/)
   - Key commands: `Open window`, `Enter data`

3. **"How do I run SQL queries?"**
   - Direct to: [`/docs/ref/Reference/Commands/Sessions and Cursors/`](/docs/ref/Reference/Commands/Sessions%20and%20Cursors/)
   - Key command: `Perform SQL`

4. **"How do I handle lists/arrays?"**
   - Direct to: [`/docs/ref/Reference/Commands/Lists/`](/docs/ref/Reference/Commands/Lists/)
   - Key commands: `Define list`, `Build list`, `For each line in list`

5. **"How do I debug my code?"**
   - Direct to: [`/docs/dev/Developer's Guide/Debugging the Application/`](/docs/dev/Developer's%20Guide/Debugging%20the%20Application/)
   - Key commands: Debugger command group

---

## Language Characteristics

### Syntax Style
- Pascal-like structure
- English-like commands
- Case-insensitive
- Uses curly braces `{}` for parameters
- Comments use semicolon `;`

### Variable Types
- **Local variables**: `lv_varname` - Procedure scope
- **Format variables**: `fv_varname` - Window/report scope
- **Hash variables**: `#varname` - System/global scope
- **Lists**: `#L1, #L2...` - Array/collection structures

### Control Structures
```omnis
If condition
  ; code
Else If another_condition
  ; code
Else
  ; code
End If

While condition
  ; code
End While

For lv_counter from 1 to 10
  ; code
End For
```

---

## Database Systems Support

### Direct Access Modules (Native Drivers)
- **Oracle**: Full stored procedure and PL/SQL support
- **SQL Server**: T-SQL and stored procedures
- **Informix**: ESQL/C interface
- **Ingres**: OpenSQL support
- **Rdb**: VMS database support

### Middleware Support
- **ODBC**: Generic database access
- **SequeLink**: Multi-platform connectivity
- **DAL**: Database Access Library
- **EDASQL**: Enterprise data access

---

## Quick Command Reference

### Most Used Commands

#### Database
- `Set current session`
- `Start session`
- `Logon`
- `Perform SQL`
- `Build list from select table`
- `Fetch next row`

#### UI
- `Open window`
- `Enter data`
- `Close window`
- `OK message`
- `Yes/No message`

#### Data
- `Calculate`
- `Define list`
- `For each line in list`
- `Update files`
- `Delete`

#### Control
- `If... End If`
- `While... End While`
- `Call procedure`
- `Quit procedure`
- `On error goto`

---

## Navigation Tips

1. **File paths follow pattern**: [`/docs/[ref|dev]/[Category]/[Subcategory]/[Topic].md`](/docs/)
2. **Commands are grouped**: [`/docs/ref/Reference/Commands/[Group]/[Command].md`](/docs/ref/Reference/Commands/)
3. **Developer guides are task-oriented**: [`/docs/dev/Developer's Guide/[Task]/`](/docs/dev/Developer's%20Guide/)
4. **Appendices contain specialized info**: [`/docs/dev/Developer's Guide/Appendix [Topic]/`](/docs/dev/Developer's%20Guide/)

---

## Additional Resources

### For Complex Topics:
- **Client/Server Architecture**: See entire [`/docs/dev/Developer's Guide/ClientServer Programming/`](/docs/dev/Developer's%20Guide/ClientServer%20Programming/) section
- **Migration from Other Systems**: [`/docs/dev/Developer's Guide/Appendix Converting Previous Omnis Applications/`](/docs/dev/Developer's%20Guide/Appendix%20Converting%20Previous%20Omnis%20Applications/)
- **Database-Specific Features**: [`/docs/dev/Developer's Guide/Appendix DAM Data Type Mappings/[Database]/`](/docs/dev/Developer's%20Guide/Appendix%20DAM%20Data%20Type%20Mappings/)

### For Troubleshooting:
- **Debugging**: [`/docs/dev/Developer's Guide/Debugging the Application/`](/docs/dev/Developer's%20Guide/Debugging%20the%20Application/)
- **Error Handling**: [`/docs/ref/Reference/Commands/Error handlers/`](/docs/ref/Reference/Commands/Error%20handlers/)
- **System Variables**: [`/docs/ref/Reference/Hash Variables/`](/docs/ref/Reference/Hash%20Variables/)

---

## Summary

The Omnis Programming environment is a comprehensive client/server development platform. This index provides LLM assistants with:

1. **Quick access** to the most important documentation sections
2. **Understanding** of the language structure and paradigms
3. **Navigation paths** to answer specific user questions
4. **Code patterns** for common tasks
5. **Reference locations** for detailed information

When assisting users, always consider:
- Their current task (UI, database, logic, etc.)
- The appropriate documentation section (reference vs. developer guide)
- The specific command category or attribute group needed
- Common patterns and best practices from the developer guide

Use this index as your primary navigation tool to help users effectively program in the Omnis environment.