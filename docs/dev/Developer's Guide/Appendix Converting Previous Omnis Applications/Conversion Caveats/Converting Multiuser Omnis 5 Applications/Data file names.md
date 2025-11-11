# Omnis Version Compatibility Notes

## Find Tables

In Omnis 5, a `Find` (Use search) followed by a `Next` drops back to the index and ignores the search. In Omnis 7, the `Next` uses the search to step through the Find table.

## Reversible Blocks

Omnis 5 reverses only the last of the reversible blocks in a procedure. Omnis 7 reverses all reversible blocks. It reverses the last block first and then works backwards up the procedure, reversing any reversible commands it finds in a reversible block.

## Lists #L1 to #L8

Omnis 7 does not clear hash variables between libraries; that is to say, the variables are static or global. Thus, when you quit one application and launch another, Omnis 7 remembers the list values. Place a `Clear list` (All lists) command in your `STARTUP` menu if this causes a problem.

## Prepare for Update Cancellation

In Omnis 7, `Prepare for` mode is virtually indestructible. Thus, if you use any commands other than `Cancel prepare for update` to cancel a `Prepare for update`, your application will have problems under Omnis 7.

The only way to cancel `Prepare for update` under Omnis 7 is using:
- `Cancel prepare for update`
- `Update files`
- `Quit all procedures`

## Data File Names

The default extension for data files is `.DF1` instead of `.OD1`. This means that you may need to change names of data files contained in procedures.