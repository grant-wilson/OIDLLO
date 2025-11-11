# Importing Data

## Basic Import Process

```omnis
Set main file {FPorders}
Set import file name {exp_com.txt}
Prepare for import from file {Dif}
Open window WPURCHASE

While flag true
   Prepare for insert
   Import data
   Update files if flag set
End While

Close import file
```

## Benchmarking Import Data

The advantage of using a window and a procedure to import data is that you can use the internal clock to measure the time required to do the import. However, as each imported record is written to the disk with each `Update files` command, it tends to be rather slow compared with importing using the Utilities menu.

You can significantly speed up the import by preventing Omnis from flushing data to disk and, if necessary, dropping the indexes while the import is carried out. This procedure illustrates a typical benchmarking routine:

```omnis
Set main file {FPorders}
Set import file name {exp_com.txt}
Prepare for import from file {Dif}
Do not flush data
Drop indexes
Open window WPURCHASE

Calculate %START as #CT

While flag true
   Prepare for insert
   Import data
   Update files if flag set
End While

Flush data now
Flush data

Calculate %FIN as #CT
Ok message {Time for import is [(%FIN-%START)/60] minutes}

Calculate %START as #CT
```