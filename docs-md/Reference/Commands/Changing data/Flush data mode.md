file and any records in the connected files. The Prepare for... commands prepare Omnis for editing data by
bringing data into the CRB.

Prepare for mode
"Prepare for..." mode is a general term which encompasses Prepare for insert, Prepare for edit, and Prepare
for insert with current values. These modes apply only to direct Omnis data access and are not relevant to
remote data access. Prepare for update gets Omnis ready to insert or edit/insert records in the data file.
Without it, any calculations you make will never be committed to the Omnis data file. The Update files
command writes the records in the CRB to disk and cancels the Prepare for... mode.

Flush data mode
Flush data is the default mode where any changed data is immediately written to disk after each Update files
or Delete command. The Do not flush data command causes all data file operations to be carried out without
writing the changed data to disk at each Update files or Delete command.

