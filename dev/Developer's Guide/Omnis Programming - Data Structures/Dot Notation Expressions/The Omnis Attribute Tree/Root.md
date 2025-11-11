# Root

The root object type has only one instance: the Omnis root object. This object is the root of the object tree outlined in the next section. The root object contains most of the groups of objects and the current objects that make up the Omnis application in operation. Compare this with the Format names window, which lists most of these items.

## Root Object Contents

- Hash variables and their definitions (`$hashvars`, `$hashvardefs`)
- Local, format, and library variables (`$lvars`, `$fvars`, `$libvars`)
- Constants (`$constants`)
- Open libraries, data files, and windows (`$libs`, `$datas`, `$winds`)
- Omnis preferences (`$prefs`)
- Current modes (`$modes`), procedure (`$cproc`), format detail (`$cobj`), format (`$cformat`), library (`$clib`), open data file (`$cdata`), and open window (`$cwind`)
- Top open window (`$topwind`)
- Design library (`$dlib`)

## Root Object Structure

```omnis
Root
├── $hashvars
├── $hashvardefs
├── $lvars
├── $fvars
├── $libvars
├── $constants
├── $libs
├── $datas
├── $winds
├── $prefs
├── $modes
├── $cproc
├── $cobj
├── $cformat
├── $clib
├── $cdata
├── $cwind
├── $topwind
└── $dlib
```