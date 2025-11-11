# Extended Areas

Extended areas allow you to interface with custom C or C++ programs within a rectangular area of the screen. This provides maximum flexibility for custom functionality and graphics capabilities.

## Database Storage

You can store the contents of an extended area in a database blob, similar to graphics fields, by specifying the field name in the **Data Field Name** property. Extended areas also have an **Object Name** property.

## Graphics Capabilities

Extended areas provide access to Omnis graphics capabilities through the graphics commands. These commands enable you to build graphs and charts to your specifications within an extended area.

See the **Graphics** section for more information about graphics commands.

## Properties and Attributes

Extended areas support the following standard attributes:

- **Tab Order**
- **Invisible**
- **Active**
- **Enabled**

### Additional Configuration Options

- A series of check boxes and a list for specifying options to pass to the program controlling the extended area
- A **Calculation** field that computes the field value through an Omnis expression

## Event Handling

When you click or double-click on an extended area, Omnis calls the extension code with a standard set of parameters, including the set of events. After the extension returns control to Omnis, the field procedure for the extended area is called, and the regular event loop proceeds.

## Further Information

See the **Extending Omnis** manual for detailed information about:

- Extended area calls
- Programming for extended areas
- Omnis extensions