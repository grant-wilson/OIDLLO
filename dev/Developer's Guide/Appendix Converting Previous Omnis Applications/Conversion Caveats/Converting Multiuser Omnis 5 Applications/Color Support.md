# Hash Variables in Reports

In Omnis 7 version 1.2, hash variables that are not totaled reverted to the Omnis 5 behavior. Omnis carries forward calculations and totaling done in a subtotal section into the next record section and into your procedures if you use `Print record`.

If you make use of Totaled and Calculated hash variables in your subtotal sections, please test your reports thoroughly before deploying Omnis 7 applications.

## Autofind Fields and Totals

As a result of this work, autofind fields in subtotal sections also work properly and load the appropriate records into the CRB. Immediately after the `Print report` command, calculated values and totals the report uses are available to the procedure, allowing you to carry forward totals to new reports. As the procedure terminates, the CRB returns to its pre-report state.

# Converting Multiuser Omnis 5 Applications

If you convert an Omnis 5 application while sharing the application in multiuser mode, you may have to repeat the conversion once for each user. We recommend that you always convert in single-user mode.

# Finds in Prepare for Mode

If in Prepare for mode you do a standard Find on another record that is locked and being edited by another user, the updated values are not read again from the disk when the lock is released. You should therefore check the flag and redraw after any operations that may encounter a lock when in multi-user mode.

# Color Support

Only one palette of 256 colors is available to each window. The last bitmap pasted in determines the palette.