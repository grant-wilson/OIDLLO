# Runtime Configuration

## Multi-User Serial Numbers

Each user logged into an Omnis data file must have a unique, single-user serial number. Depending on its configuration, your runtime software contains one or more serial numbers with which your end users can serialize their version of Omnis.

A special multi-workstation serial number is provided with some configurations. For example, a 10 workstation number might be:

```omnis
CMDSI 10M 123456 12345
```

This type of number allows ten users to access Omnis.

> **Note:** When you install the runtime software to use with the Deployment tool, the tool prompts you for a serial number. Enter one of the serial numbers supplied with your system. Depending on your template script (see below), the Installer will ask your end user to enter his or her own name and serial number, which will overwrite the serial number you enter here. Also, you can use the `SERIAL.SCR` script with the Deployment tool to change the serial number on any copy of Omnis.

## Runtime Omnis Restrictions

Runtime Omnis contains all the code supplied in the full developer version. However, it enforces certain restrictions such as:

- Absence of the Design menu
- Absence of the Recent Formats menu
- Absence of the Find/Replace menu
- No debugger available
- No object editors available except for Search and Report parameters and sort fields

### Ad Hoc Reporting

The Prompt for Search or Prompt for Report dialog window is available for ad hoc reporting. See Developing Reports. The ad hoc report generator is available if the library provides access to the standard Reports menu options.