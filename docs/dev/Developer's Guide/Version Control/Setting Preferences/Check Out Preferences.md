# Check Out Preferences

The checkout preferences group lets you set several preferences relating to checking out objects. These preferences control checking of the information you put in the checkout request, the location of the target library, and the handling of errors.

## Task Description and Notes Requirements

There are two fields in the Check Out Format dialog that ask you to enter a task description and notes. By checking either of the two check boxes at the top of the check out preferences screen, you can force yourself to enter this information. The VCS displays a warning message if you don't enter the task or note.

## Target Library Preference

When you check out an object, you must check it out into a library that is currently open. The target library preference sets whether to check the object out into the design library or the parent library.

- **Design library**: The library you have set to be the current library in the Format Browser
- **Parent library**: The library under which the object appears in the VCS window

### Handling Closed Libraries

You can see a library in the VCS window even if it is not open. If you are checking out objects into their parent library but haven't opened the window, the VCS:

- Displays a prompt for you to choose another destination library for the object (if you check the **Prompt for what to do** preference), or
- Checks out the object to the current design library (if you do not check the **Prompt for what to do** preference)

## Error Handling Options

It may happen that the VCS will deny your request to check out the object. For whatever reason this may occur, you have several options for proceeding:

- **Prompt for further instructions**: Prompts for whether to copy out a read only version or to skip to the next object

- **Copy out a read only version**: Copies out a read only version into the target library instead of checking out the file; this lets you continue to use the object, but you can't change it and check it back in

- **Skip that item and go on**: Skip over the current object and go on to the next one