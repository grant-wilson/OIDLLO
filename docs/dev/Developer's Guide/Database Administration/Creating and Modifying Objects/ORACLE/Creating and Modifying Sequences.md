# Creating and Modifying Sequences

An ORACLE sequence is a sequential number generator that lets you generate a series of numbers to use, for example, as row identifiers.

## Creating a Sequence

To create a sequence:

1. Select the **Sequences** line in the object window
2. Click on the **Create Object** pushbutton

This displays the Create Sequence window.

### Sequence Configuration

- Enter the sequence name in the `Sequence Name` field
- Specify the starting value
- Specify the increment/decrement value
- Specify the maximum value
- Specify the cache size value
- Choose whether to generate in order of request

See the ORACLE documentation for detailed information about these parameters.

### Creating the Sequence

Use the **Show SQL** pushbutton to display the `CREATE SEQUENCE` statement. When you have defined your sequence:

- Click on the **Create** pushbutton to create your sequence and close the window, or
- Click on **Cancel** to close the window without creating the sequence

## Modifying a Sequence

To modify a sequence, double-click on the name of the sequence in the object window. 

The Alter Sequence window is similar to the Create Sequence window with the following differences:

- It has additional radio buttons that let you update or create a new sequence (change the name if you choose the latter)
- It changes the `Starting Value` field to `Last Value`