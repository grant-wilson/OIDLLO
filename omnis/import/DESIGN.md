# Omnis 7 Import Program Architecture

**Format**: `omnis/import/import-program.omnisproj`
**Status**: Phase 3 implementation
**Reference**: `docs/dev/Developer's Guide/Library Tools/`, `docs/ref/Reference/Commands/`

---

## Overview

The import program is itself an Omnis 7 library, distributed as a hand-authored
`.omnisproj` file. The first time it is used it must be loaded into Omnis manually
(File → Open Library, or by dragging the generated `.lbr` onto Omnis). After that,
it runs as a normal Omnis library and can import any other `.omnisproj` file.

On startup the `STARTUP` menu is auto-installed and opens `W_Import`.

---

## JSON File Reading

Omnis 7 has no native JSON API. The program reads the `.omnisproj` file as plain
text using the Omnis import mechanism with a single-column memory file format
(`F_JsonLine`):

```omnis
Set main file {F_JsonLine}
Set import file name {[gJsonPath]}
Prepare for import from file
Calculate gJson as ''
While flag true
  Prepare for insert
  Import data
  If flag false
    Break to end of loop
  End If
  Calculate gJson as con(gJson, F_JsonLine.TEXT, chr(10))
End While
Close import file
```

The complete JSON text is held in the library variable `gJson`.

---

## JSON Parsing Strategy

Because the `.omnisproj` format is a known, regular schema, parsing uses
pattern-matching rather than a general recursive-descent parser:

| Helper procedure | Purpose |
|---|---|
| `P_JsonSkipWS` | Advance `gJsonPos` past whitespace |
| `P_JsonReadString` | Read JSON string at `gJsonPos`; sets `gLastStr` |
| `P_JsonFindKey` | Scan forward from `gJsonPos` for `"key":` pattern; repositions `gJsonPos` to start of value |
| `P_JsonExtractStrVal` | Wrapper: find key, call `P_JsonReadString`; `gLastStr` = value |
| `P_JsonExtractIntVal` | Wrapper: find key, read digits; `gLastNum` = value |
| `P_JsonExtractBoolVal` | Wrapper: find key, read `true`/`false`; `gLastNum` = 1/0 |
| `P_JsonEnterArray` | Position `gJsonPos` at the `[` of a named array key |
| `P_JsonNextObject` | Scan to next `{`, extract balanced `...}` into `gLastStr`; `gJsonPos` → after `}` |
| `P_JsonError` | Record in `gErrMsg`, set `gAborted` |

Key library variables used as parse state:

| Variable | Type | Purpose |
|---|---|---|
| `gJson` | Character | Full JSON content |
| `gJsonLen` | Long integer | `len(gJson)` |
| `gJsonPos` | Long integer | Current read position (1-based) |
| `gLastStr` | Character 500 | Return value for string helpers |
| `gLastNum` | Number 0 dp | Return value for numeric/bool helpers |
| `gErrMsg` | Character 200 | Most recent error text |
| `gAborted` | Boolean | Set true on fatal error |

---

## Library Object Construction

Omnis 7 commands and notation used to construct library objects:

### Create formats

```omnis
New format {Window/[wname]}
New format {Menu/[mname]}
New format {File/[fname]}
New format {Report/[rname]}
New format {Search/[sname]}
```

The target library must be the design library before `New format`:

```omnis
Create library (Do not close other libraries) {[gTargetPath]/[gTargetLib]}
Set design library {[gTargetLib]}
```

### Set window header attributes

```omnis
Calculate #L1 as $windows.[wname].$head.$title.$assign(gTitle)
Calculate #L1 as $windows.[wname].$head.$left.$assign(gX)
Calculate #L1 as $windows.[wname].$head.$top.$assign(gY)
Calculate #L1 as $windows.[wname].$head.$width.$assign(gW)
Calculate #L1 as $windows.[wname].$head.$height.$assign(gH)
Calculate #L1 as $windows.[wname].$head.$flags.$ismodal.$assign(gModal)
```

### Add fields to a window

```omnis
Calculate gNewObj as $windows.[wname].$objs.$add([fieldTypeConst])
Calculate #L1 as gNewObj.$left.$assign(gX)
Calculate #L1 as gNewObj.$top.$assign(gY)
Calculate #L1 as gNewObj.$width.$assign(gW)
Calculate #L1 as gNewObj.$height.$assign(gH)
Calculate #L1 as gNewObj.$number.$assign(gFieldNum)
Calculate #L1 as gNewObj.$title.$assign(gLabel)
```

Field type constants (`$objtype` in Window Detail Types):

| Schema `type` | Omnis constant |
|---|---|
| `Entry` | `kEntry` |
| `Display` | `kEntry` + `$displayonly := kTrue` |
| `Check box` | `kCheckbox` |
| `Radio button` | `kRadio` |
| `Pushbutton` | `kPushbutton` |
| `Button area` | `kButtonarea` |
| `List` | `kListobj` |
| `Picture` | `kPictureobj` |
| `Popup menu` | `kPopmenu` |
| `Dropdown list` | `kDroplist` |
| `Popup list` | `kPoplist` |
| `Combo Box` | `kCombo` |
| `Table` | `kTableobj` |
| `External area` | `kExternalarea` |
| `Unknown` | `kEntry` (stub) + warning logged |

Background object type constants (`$objtype` in Window Detail Types):

| Schema `type` | Omnis constant |
|---|---|
| `Text` | `kText` |
| `Rectangle` | `kRect` |
| `Rounded rectangle` | `kRoundrect` |
| `Circle` | `kOval` |
| `Line` | `kLine` |
| `Unknown` | `kText` (stub) + warning logged |

### Add procedures to a window or menu

```omnis
Calculate gNewProc as $windows.[wname].$procs.$add()
Calculate #L1 as gNewProc.$number.$assign(gProcNum)
Calculate #L1 as gNewProc.$name.$assign(gProcLabel)
Calculate #L1 as gNewProc.$proctext.$assign(gProcBody)
```

> **Note**: `$proctext` is the standard Omnis 7 attribute that holds the procedure
> source as a single character string with lines separated by `chr(13)`.

For menus, replace `$windows.[mname]` with `$menus.[mname]`.

### Add format variables

```omnis
Calculate gNewVarDef as $windows.[wname].$fvardefs.$add()
Calculate #L1 as gNewVarDef.$name.$assign(gVarName)
Calculate #L1 as gNewVarDef.$objtype.$assign(kCharacter)   ;; or kInteger etc.
Calculate #L1 as gNewVarDef.$objsublen.$assign(gVarLen)
```

### Add library variables

```omnis
Calculate gNewVarDef as $root.$libs.[libname].$libvardefs.$add()
Calculate #L1 as gNewVarDef.$name.$assign(gVarName)
Calculate #L1 as gNewVarDef.$objtype.$assign(kCharacter)
Calculate #L1 as gNewVarDef.$objsublen.$assign(gVarLen)
```

### Add file format fields

```omnis
Calculate gNewField as $files.[fname].$objs.$add()
Calculate #L1 as gNewField.$name.$assign(gFieldName)
Calculate #L1 as gNewField.$objtype.$assign(kCharacter)
Calculate #L1 as gNewField.$objsublen.$assign(gFieldLen)
```

### Persist to disk

```omnis
Save format {[formatName]}
```

Formats modified entirely through notation do **not** need `Open window` /
`Store window` — they are already in memory and `Save format` writes them to the
`.lbr` file directly.

---

## Error Handling

Every create/assign notation call is checked:

```omnis
If #L1 = 0
  Call procedure STARTUP/P_JsonError {[con('Failed to set attribute on ', gCurFormatName)]}
  Quit procedure (flag clear)
End If
```

`P_JsonError` sets `gAborted = kTrue` and appends to `gErrMsg`. The main
`P_LoadOmnisProj` procedure checks `gAborted` after each phase and stops early
if set, leaving the partially-constructed library intact but flagging it as incomplete.

---

## Schema Version Check

```omnis
Call procedure STARTUP/P_JsonFindKey {"version"}
Call procedure STARTUP/P_JsonReadString
If gLastStr <> '1.0'
  Call procedure STARTUP/P_JsonError {con('Unsupported version: ', gLastStr, '. Expected 1.0')}
  Quit procedure (flag clear)
End If
```

---

## Bootstrapping

The `import-program.omnisproj` is hand-authored. To load it for the first time:

1. From Omnis, choose **File → Open Library**.
2. Run `oidllo-importer.lbr` (generated by compiling the `.omnisproj` with a future
   build tool, or manually created in Omnis 7 design mode).
3. After first load, the import program can load any other `.omnisproj`.

---

## Limitations

- Procedure source injection via `$proctext` is a standard Omnis 7 attribute;
  no version-specific adjustment is required.
- Omnis data-type string mapping (`"Character 20"` → `kCharacter` + `$objsublen=20`)
  is handled by `P_MapOmnisType` (STARTUP/50). Unsupported type strings fall back
  to `kCharacter 100` with a warning.
- The JSON parser is synchronous and may be slow for very large libraries (>500 formats).
  Progress is reported via `gStatusMsg` and the `FLD_Status` display field.
