# Alter View Window

The Alter View window displays the `CREATE VIEW` statement and lets you change it directly as text, then re-execute it to recreate the view. Although this window isn't as helpful as the Create View window, it does provide some aids by listing the tables and columns, letting you drag them into the SQL statement.

## Updating or Saving Views

When the `CREATE VIEW` statement reflects your changes, you can choose whether to update the old view or save the view as a new view by clicking on the radio buttons at the bottom of the window:

- **Update current view** – Deletes the view, then recreates it with the new `CREATE VIEW` statement
- **Save as new view** – Executes the `CREATE VIEW` statement directly

> **Note:** If you use **Save as new view**, you must change the name of the view in the `CREATE VIEW` statement or you will get a syntax error.

## Actions

- To modify the view, click **Create**
- To stop modifying and close the window, click **Cancel**