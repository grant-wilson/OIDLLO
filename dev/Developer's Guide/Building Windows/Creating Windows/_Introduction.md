# Creating Windows

A window is a rectangular area where you enter or view your data. If you don't like rectangles, you're out of luck; otherwise, you can make your window any size you like.

## Window Components

A window by itself isn't so interesting. To make it interesting, you place on the window a set of fields, a set of controls, and a set of background objects.

### Fields
A field is a rectangle on a window that displays a value. Each Omnis field has a name, and you can refer to it as a variable in Omnis procedures.

### Controls
A control is a field that gives the user access to some kind of window behavior, such as an icon, a pushbutton, radio button, or check box.

### Background Objects
Background objects are graphics or text that you place on the window as window dressing. You can achieve some interesting effects by overlaying an invisible control with a graphic or by changing the background objects dynamically in the window, though you cannot refer to these by name in Omnis procedures.

## Creating a Window

You can create a window in one of two ways:

- Click on the **New Window** pushbutton in the Format Browser tool bar

or

- Select the **Tools >> Prototyper >> SQL Form** menu item to run the window prototyper

The window prototyper lets you build the window by accessing the data dictionary on a server database. Using the tables and columns in that database, you can build several different kinds of windows by