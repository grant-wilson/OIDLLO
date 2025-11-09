# Omnis External Commands

Omnis can be extended with external code modules implemented as external commands or functions. These extensions are written as Dynamic Link Libraries (DLLs) on Windows and as code resources on Macintosh. Extensions are placed in the EXTERNAL directory (Windows) or "Omnis Extensions" folder (Macintosh) and are loaded automatically.

**Platform:** All (unless noted otherwise for specific extensions)

**Reversible:** NO

**Flag affected:** NO

## Available Extensions

The following external command packages are provided:

| Extension | Description | Windows DLL | Mac Extension | Platform |
|-----------|-------------|-------------|---------------|----------|
| QuickTime | Plays QuickTime movies directly in Omnis applications | qt.dll | QT & PE | All |
| CallXCMD | Accesses Hypercard XCMDs and XFCNs | n/a | CallXCMD | macOS only |
| Help | Searches the available context-sensitive Help system | xhelpcom.dll | xHelpCom | All |
| Generic | Provides access to third-party DLLs | generic.dll | n/a | Windows only |
| FileOps | Accesses file systems for manipulating files and directories | fileops.dll | FileOps | All |
| GetFiles | Lists files in a directory or folder | getfiles.dll | GetFiles | All |
| Replace | Exchanges one substring with another | replace.dll | Replace | All |
| MSMail | Provides access to MSMail | msmail.dll | MSMail | All |
| Lotus Notes | Accesses any Lotus Notes database | notes2o7.dll | n/a | Windows only |
| Omnis Graphs | Retrieves and sets graph attributes and objects | graphs.dll | Graphs | All |

## Installation

Extensions found in subdirectories of the EXTERNAL directory or Omnis Extensions folder must be moved to the main EXTERNAL directory or Omnis Extensions folder to appear in the command list.

All external commands appear in the External Commands group at the bottom of the command list in the Omnis procedure editor.

## Notes

> **Warning:** Many external commands can permanently alter or erase data on your hard disk. The FileOps commands, for example, provide access to files outside of Omnis. Test your applications carefully and ensure you understand how the file systems work before deploying. Use these externals at your own risk.

Omnis external commands are not reversible and cannot set the flag directly.

## See also

- Extending Omnis manual for implementation details