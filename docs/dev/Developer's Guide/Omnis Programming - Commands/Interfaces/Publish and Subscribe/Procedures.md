# Procedures

Publish and Subscribe can be built into your libraries at the design stage rather than having users find their way around the Edit menu options. The two basic mechanisms for use in procedures are:

- Publishing or subscribing fields (including lists and pictures)
- Publishing a report as tab-delimited text

The procedure commands are in the Publish and Subscribe group and are easy to use once you have mastered the basic concepts explained earlier. Please refer to the Omnis Reference manual for a full specification of each command. All these commands clear the flag and do nothing if System 7 is not running. For these commands, edition names can include a pathname (if a pathname is omitted, the usual searching rules apply). Field name lists have the same format as for the `Define list` command.

Any publishers and subscribers set up by a procedure command are invisible to the user. This means that no borders are shown for these fields on user-defined windows and it is not possible to change their options from the Edit menu. However, it is possible to change the options for editions set up from the Edit menu by procedure commands. If a local variable is published or subscribed, then that edition is canceled as soon as the procedure terminates.

## Publishing and Subscribing Fields

Each field has to be published or subscribed using a procedure command (one field at a time). For example:

```omnis
Publish LIST1 {HD:Public Folder:MyApp-LIST1}

; Check flag etc after each command

Publish TOTAL1 {HD:Public Folder:MyApp-TOTAL}

; Subscribe a list

Subscribe LIST2 {FredsMac:Public Folder:Freds App-LIST1}

; Check flag etc.

Subscribe TOTAL2 {FredsMac:Public Folder:Freds App-TOTAL}
```

You can publish the current record buffer values manually using the command: `Publish now`, or set up the automatic publisher and subscriber options, e.g.

```omnis
Set publisher options (Publish on save) {LIST1,TOTAL1}

Set subscriber options (Subscribe automatically) {LIST2,TOTAL2}
```

Now when the current record buffer values of `LIST1` and `TOTAL1` change, the new values are written to the editions. This takes time and should be avoided unless you particularly want frequent updates to be made. Similarly, when the operating system informs Omnis that the editions for subscribers `LIST2` and `TOTAL2` change, Omnis updates the fields. The subscriber update is delayed if there is a design window on top, `#SENT` is generated in the usual way and the control procedure given earlier can be used to trap the incoming updates as before.

## Controlling Automatic Publish and Subscribe

Various commands are available to control the automatic aspects of publish and subscribe. This example includes some new commands which you can look up in the Reference manual:

```omnis
Publish field C_CODE

Publish field C_LNAME

Publish field C_PICT

Publish now {FCUSTOMERS}

; Publishes text, tab-delimited
; and PICT fields in default edition names
; FCUSTOMERS means 'all fields in file FCUSTOMERS'

Set publisher options (Publish on save){FCUSTOMERS}

Calculate C_LNAME as 'Spratt'

; C_LNAME is published when the value changes

Disable automatic publications

; Turns off ALL auto-publishers

Cancel publisher

; With no field list this cancels all publishers
```

The command-set for subscribers is exactly equivalent.