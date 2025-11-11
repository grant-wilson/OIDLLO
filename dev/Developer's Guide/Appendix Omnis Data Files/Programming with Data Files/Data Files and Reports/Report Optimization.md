# Report Setup

```omnis
Clear sort fields
Set sort field GP_CODE
Set sort field P_NAME
Set sort field CH_NAME
Sort list
Set report name RCLIENT
Set report main list #L1
Print report
```

## Report Optimization

The report generator has a built-in optimization system that attempts to choose the optimum index for sorting and searching. The rules are as follows:

- If there is just one sort field and it is indexed, the sort field index is used to gather up the records for printing; this avoids having to sort records at all. Search comparisons are used if appropriate but the index implied by a search is ignored.

- If there is more than one sort field and a search, the index implied by the search is used; the records are gathered up in search index order before sorting.

- Records for a report that has to be sorted on more than one sort field for which there is no search are gathered up in sequence number order before sorting; this is the fastest index.

### Memory Considerations

The available memory will have a marked effect on the report speed for large reports with multiple sort fields. If there is not enough memory free to read in the pointers and index values for all the records, the sort has to be carried out on-disk.

A report can suddenly slow down once it reaches a size where it will not fit in the memory. If it is possible to design a library where the records are entered in the order required for the largest report, it will be very efficient because just one sort field will be required.

Large lists should be cleared to make memory available before starting a sorted report.

> **Note:** If you have problems printing on Windows, you may not have enough memory. You need at least eight MB for running Omnis.