# JSON Schema Contracts

This directory contains JSON Schema definitions for the Omnis JSON project format.

## Schema Organization

### Base Schemas (`base/`)

Common schemas shared across component types:

- **`metadata.schema.json`** - Creation and modification timestamps
- **`component.schema.json`** - Abstract base for all component types
- **`procedure-ref.schema.json`** - Procedure file references
- **`field-layout.schema.json`** - UI element positioning and sizing

### Root Schema

- **`omnisproj.schema.json`** - Root `.omnisproj` project file

### Component Schemas

- **`window.schema.json`** - Window class definitions
- **`menu.schema.json`** - Menu definitions
- **`table.schema.json`** - Table/file (data structure) definitions
- **`report.schema.json`** - Report definitions
- **`search.schema.json`** - Search format definitions

## Schema Version

**Current Version**: 1.0.0

All schemas use JSON Schema Draft-07.

## Schema Inheritance

Component schemas use `allOf` to extend the base `component.schema.json`:

```
component.schema.json (abstract base)
├── window.schema.json
├── menu.schema.json
├── table.schema.json
├── report.schema.json
└── search.schema.json
```

## Usage

### Validation

These schemas are designed for:

1. **Manual validation** - Use JSON Schema validators to verify project files
2. **IDE support** - Enable IntelliSense and validation in VS Code and other editors
3. **Omnis import validation** - Custom validator in Omnis uses these as reference

### Schema References

Schemas use relative `$ref` paths:
- Base schemas: `base/component.schema.json`
- Internal definitions: `#/definitions/menuItem`

### Schema IDs

All schemas have `$id` URIs following the pattern:
```
https://oidllo.org/schemas/{schema-name}.schema.json
```

## Validation Rules

### Required Fields

All component schemas enforce:
- `schemaVersion` - Format version (e.g., "1.0.0")
- `componentType` - Must match schema type
- `name` - Valid Omnis identifier
- `metadata` - Creation/modification timestamps
- `attributes` - Component-specific properties
- `procedures` - Procedure references array

### Omnis Identifiers

Pattern: `^[a-zA-Z][a-zA-Z0-9_]{0,31}$`
- Start with letter
- Alphanumeric and underscore only
- Maximum 32 characters

### File Paths

Pattern: `^[^\\\\]+\\.{ext}$`
- No backslashes (use forward slashes)
- Must have correct extension (.json or .omh)

### Data Types

Omnis data type enums:
- Character: `kCharacter`
- Numeric: `kNumber`, `kInteger`, `kLongint`
- Date/Time: `kDate`, `kTime`, `kDateTime`
- Other: `kBoolean`, `kBinary`, `kPicture`, `kList`, `kRow`, `kObject`

## Forward Compatibility

Schemas use `additionalProperties: true` in extensible objects to allow:
- New Omnis attributes in future versions
- Custom attributes for tooling
- Unknown fields generate warnings, not errors

## Example References

For example JSON files demonstrating these schemas, see:
- `/specs/001-json-project-format/examples/`

## Schema Evolution

Breaking changes require MAJOR version increment:
- Removing required fields
- Changing field types
- Renaming properties

Non-breaking changes allow MINOR version increment:
- Adding optional fields
- Adding new enum values
- Relaxing validation rules

## Validation Tooling

### Online Validators
- [JSON Schema Validator](https://www.jsonschemavalidator.net/)

### Command Line
```bash
# Install ajv-cli
npm install -g ajv-cli

# Validate a file
ajv validate -s omnisproj.schema.json -d path/to/.omnisproj
```

### VS Code

Add to workspace `.vscode/settings.json`:
```json
{
  "json.schemas": [
    {
      "fileMatch": ["**/.omnisproj"],
      "url": "./specs/001-json-project-format/contracts/omnisproj.schema.json"
    },
    {
      "fileMatch": ["**/windows/*.json"],
      "url": "./specs/001-json-project-format/contracts/window.schema.json"
    }
  ]
}
```

## Schema Testing

Test schemas with:
1. Valid examples (should pass)
2. Invalid examples (should fail with specific errors)
3. Edge cases (boundary conditions)
4. Round-trip validation (export → import)

## Contributing

When modifying schemas:
1. Update schema version if breaking changes
2. Document changes in this README
3. Update example files
4. Test with validator tools
5. Update Omnis import validation code
