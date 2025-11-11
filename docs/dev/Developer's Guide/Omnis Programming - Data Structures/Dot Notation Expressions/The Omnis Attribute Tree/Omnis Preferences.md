# Omnis Preferences

The Omnis preferences object is a single object with a set of attributes that represents the several preferences you can set in Omnis.

## File Menu Preferences

One set is for the preferences you set through the **File >> Omnis Preferences >> Options** menu item:

- Automatic names window (`$autonameswindow`)
- Prompt for reorganize (`$promptforreorg`)
- Translate input/output (`$translateoutput`, Windows only)
- ANSI versus ASCII character set for Windows (`$ansiforascandchr`) (see the Omnis Reference for more details)

## Available Preference Attributes

- `$ansiforascandchar`
- `$autonameswindow`
- `$balloonson`
- `$blockcarets`
- `$cdrom`
- `$decimalpoint`
- `$functionseparator`
- `$filedotfieldseparator`
- `$helpbaron`
- `$helpfont`
- `$noadhocs`
- `$noomisdata`
- `$promptforreorg`
- `$showhelpcodes`
- `$thousands`
- `$toolbar`
- `$translateoutput`
- `$usecms`

## Help Preferences

Another set is for help preferences set through the **File >> Omnis Preferences >> Help Options** menu item:

- Help bar (`$helpbaron`)
- Help balloons (`$balloonson`, set through Macintosh System 7 balloon tool on the desktop menu bar)
- Show help codes (`$showhelpcodes`)

## Measurement Preferences

One item you set through the **Modify >> Window Attributes** menu item for windows or the **Modify >> Parameters** menu item for reports:

- Use centimeters or inches for measurements (`$usecms`)

## Notation-Only Preferences

Several other items are set or read only through the notation:

- Display the cursor caret as a block or a line in read-only picture and entry fields (`$blockcarets`)
- The group of tool bars into which you can install tool groups (`$toolbar`)
- Access to Omnis data files prevented by serial number (`$noomnisdata`)
- Access to ad hoc reports prevented by serial number (`$noadhocs`)
- Writing to data files and libraries not allowed (CD ROM support) by serial number (`$cdrom`)
- Specify various numeric separators as ANSI or Macintosh character set numbers (`$decimalpoint`, `$thousands`, `$functionseparator`, `$filedotfieldseparator`)

## Usage

You use most of these attributes to turn the preferences on and off by assigning Boolean values to the attributes. The rest take a simple value (`$toolbar`, `$decimalpoint`, and so on).

> **Warning:** You should change these attributes with care, as certain combinations of preferences can yield unpredictable behavior, especially if the user is unaware of the changes.

> **Note:** The library preferences object type has preferences that apply to the library, including things like control of mouse events and window fonts.