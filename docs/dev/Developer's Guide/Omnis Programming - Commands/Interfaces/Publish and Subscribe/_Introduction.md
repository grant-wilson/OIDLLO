# Form List Management

## Building a Form List

```omnis
Set current list FormList

Clear list

NSF Find forms ('FormList','Form') with return value #F

For each line in list from 1 to #LN step 1

If pos(';',lst(Form))

Calculate FormList('Form',#L) as
mid(lst(Form),1,pos(';',lst(Form))-1)

End If

End For
```

## Building a Field List

This procedure builds a list of field objects on the form:

```omnis
NSF Describe fields on form (Form,'FieldsList','Field','Type') with return value #F
```

# Publish and Subscribe

Publish and Subscribe is a feature of Macintosh System 7 that lets you make data available to other applications or access such data.

A publisher in Omnis is a field, list, or report whose contents you have made available to other System 7 programs.