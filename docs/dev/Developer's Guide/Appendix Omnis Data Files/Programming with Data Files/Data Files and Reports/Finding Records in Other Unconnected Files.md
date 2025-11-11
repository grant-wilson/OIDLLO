# Data Files and Reports

Before you define your report formats, it is important to understand how the report generator combines the format definition with the records in the data file to produce the final printed output.

When you print a report, Omnis uses an index (or the record sequencing number) to step through the data file, reading each record and any connected records into memory. Note that the `Print report` command does not use the current record buffer, but uses the report record buffer.

## Printing From Multiple Omnis Files

When you are printing directly from the Omnis data file, you must always remember that the only records read automatically into the report record buffer are the main file and its connected files' records. It is common to have a file that contains a single record: the company's name and address and logo, for instance. This type of file is known as a constants file. Once this record has been read into the current record buffer with a `Find first` command, it will remain there and its fields can be placed on the report format and printed out together with the main and connected files. Alternatively, you can place an invisible field on your report with the attributes `Calculated` and `Auto find`; a calculation can be specified such as `SEQ=1`, where `SEQ` is the record sequencing number for the constants file.

## Finding Records in Other Unconnected Files

When printing reports that present some data from files completely unconnected to the main file, you must make special provision to read in the unconnected records as they are needed. You can use either a procedure in which a `Single file find` is used to locate certain records, or a field on the report that is given `Calculated` and `Auto find` attributes.

To illustrate this, imagine that you are sending a bi-annual letter to all your sales persons. Each one is to receive a particular message depending on the time of year and personal sales performance. These messages are in two lookup files called `F_GREETINGS` and `F_MESSAGES`. The procedure first chooses a greeting according to the time of year and then selects a "try harder/well done" message according to sales performance. Each message has a code name: "Christmas" or "Easter", "good" or "bad" that is stored in the lookup files in fields named `GREETINGS_CODE` and `MESSAGE_CODE`.

```omnis
Set report main file {F_SALESFORCE}

Prompt for report

Prompt for destination

Prompt for search

Prepare for print

Find first on NAME

Repeat

If dtm(#D)=12

; If month is december

Single file find {GREETINGS_CODE = 'Christmas'}

Else

Single file find on {GREETINGS_CODE = 'Easter'}

End If

If SALES > 10000

; If sales are over $10000

Single file find {MESSAGE_CODE = 'good'}

Else if SALES < 8000

Single file find {MESSAGE_CODE = 'bad'}

End If

Print record

Next

Until flag false

End print
```

> **Note:** Please refer to the description of the `Auto find` field attribute discussed earlier for an alternative way of achieving this result.

The `Auto find` attribute causes a `Single file find` to locate the related records ready for sorting and printing. It is useful to remember that the `Auto find` attribute is a field attribute while `Single file find` is a procedure command that is executed by Omnis.