# Menu Line Entry

To enter a menu line:

- Click on the required line in the procedure names list
- Tab to the entry box for procedure name
- Enter the name and press Enter

## STARTUP Menu and Procedure 0

You can name one menu object in your library with the name `STARTUP`. When you run a library, Omnis automatically installs the menu on the menu bar unless you have set your Development Shell preferences to not run `STARTUP/0`. You can then install your other menus with commands in procedure 0 of that menu.

You will see many references to the `STARTUP/0` procedure in Omnis programming; it is the first procedure (procedure 0) in the `STARTUP` menu in a library.

### Preventing STARTUP/0 from Running

When you open the library in the Format Browser, Omnis gives you the option of not running `STARTUP/0`.

To configure this option:

- Click on the Preferences pushbutton in the Format Browser tool bar
- Choose the appropriate option in the When Opening a Library preference box

If you choose to run `STARTUP/0` on opening the library but want to open it without running the procedure occasionally:

- Hold down the Alt/Option key as the library opens

This tells Omnis not to run `STARTUP/0`.

### Understanding Procedure 0

All menus have a procedure 0, the name of which Omnis uses as the title of the menu. Omnis automatically runs this procedure when you install the menu. This means that when you install `STARTUP` and install the other menus from `STARTUP/0`, the 0 procedures for those menus run as well.