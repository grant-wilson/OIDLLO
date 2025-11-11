# Omnis Extensions

No application development system can do everything you might want to do in building client/server applications. Good ones provide a way for you to extend the system to do exactly what you want. Omnis does this through a programming interface. You can write external code in C or C++ (or any other compatible language) and call it from Omnis. You can use the extensions programming interface (see the Extending Omnis manual) to get information from Omnis while inside your program and to transmit data to Omnis. You can also load an external routine as a part of the event loop, an event handler. Events pass first to this routine, then on into the rest of the Omnis event loop if the event handler ignores them.

Within an Omnis procedure, you can do a number of things:

- Build a list of available extensions
- Load, call, and unload an external routine
- Load or unload an event handler

# The Omnis Directory Tree

The Omnis directory tree structures the Omnis software components into subsystems. The top-level directory is the Omnis directory. The Omnis executable file is in that directory along with these files (Macintosh/Windows names, if they differ):

- **CMDTMPL.DF1** - command templates data file

- **DGDSC.DLL** - the Omnis graphics commands DLL (Windows only)

- **OMNISPIC.DF1** - An Omnis data file that contains all the icons you can use in tool groups

- **OMNISRES.DLL** - the Windows resource DLL (Windows only)

- **README1.TXT** - contains the new features and notes and cautions for using Omnis plus any documentation added after the production of the main document set

- **README2.TXT** - contains the list of faults fixed in this version of Omnis

- **Report Templates/TEMPLATE.REP** - ad hoc reports templates (see the appendix on Ad Hoc Reports)

## Subdirectories

Each directory or folder under the Omnis directory has a specific purpose:

- **Case/CASE** - contains the libraries and files for the Case Bridge

- **Convert/CONVERT** - contains conversion files for applications written in previous versions of Omnis

- **Deploy/DEPLOY** - the deployment tool (see Deploying the Application)

- **Examples/EXAMPLES** - sample Omnis applications

- **Help/HELP** - the Omnis help system files

- **O7Tools/O7TOOLS** - the Omnis shell and Change Management System libraries in unlocked form; you can use these as examples of relatively sophisticated Omnis programming

- **Omnis Extensions/EXTERNAL** - the Macintosh extensions and Windows DLLs you need to run Omnis plus the Omnis libraries and data files that make up the Omnis Workbench and its tools

- **SampleExt/SAMPLEXT** - sample Omnis extensions

- **SQLUtils/SQLUTILS** - the CHARMAP tool and any vendor code shipped with Omnis

- **Tutorial/TUTORIAL** - the libraries and data files to use with the Omnis Tutorial

The `EXTERNAL` directory or Omnis Extensions folder is where you must put all the executable parts of Omnis such as extensions, DAMs, and the various templates and other files Omnis requires to run.