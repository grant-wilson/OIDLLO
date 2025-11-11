# Views and Searching

The `NSF Build View` command lets you move data from a view into an Omnis list in a way similar to `Build list from select table`. You can also search the primary index with a text key, using either a partial or full match on the index. The search is insensitive to diacritical marks.

## Parameters

The first two parameters are required:
- The name of the view
- The name of the list to hold the data

## Behavior

As Omnis opens each note, its fields are read into the Omnis CRB and then added to the list. Thus, the last note found in the view is always loaded into the mapped variables. There is no way to prevent the values from being added to the list unless you redefine the columns of the list to be different from the map.

## Basic Usage

```omnis
Set current list #L2

Define list (Store long data) {Note_ID,LastName,FirstName,PhoneNumber}

NSF Map Fields ('#L2') with return value %%Return

NSF Build View ('People','#L2') with return value #1

Redraw windows (All windows)
```

The `NSF Build View` command returns the number of notes found in the view in the specified return value.

## Searching

If you add a third parameter to the command, Notes searches for a matching value in the primary index for that view:

```omnis
NSF Build View ('People','#L2','Pon') with return value #1
```

A fourth parameter `Partial` searches for a partial match beginning with the text value in parameter 3.