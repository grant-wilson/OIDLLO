# Device Dependent Bitmaps

Omnis 5 v1.22 supported 256 color bitmaps as device dependent. These will not convert to Omnis 7. Cut and paste them from Omnis 5 to Omnis 7 by way of an intermediate metafile.

## OMNIS.INI

Omnis now stores such things as National Field sorting order in its own `OMNIS.INI` file, rather than filling up the `WIN.INI` file. There are two sections: National Field order and initial window position.

## Clear Range of Fields

The command:

```omnis
Clear range of fields #S1 to #60
```

clears all the global lists `#L1` to `#L8` in Omnis 7 and may break your Omnis 5 applications. Use the Find and Replace menu on the Design menu to locate the command and replace it with the following two commands:

```omnis
Clear range of fields #S1 to #S5
Clear range of fields #1 to #60
```

## Time Format Strings #FT

The formatting string for time fields, `#FT`, now requires the character `N` for minutes, not `M` as in Omnis 5. Omnis 7 reserves `M` for months and uses it together with `N` in `#FDT`. Use the Find and Replace menu to locate `#FT` in your Omnis 5 application.