# Omnis Deployment

## Key Features

- If you make changes to your libraries, you can send update disks that do not include any Omnis runtime software even if the application was bound with Omnis, which reduces the number of diskettes required

- You can serialize a copy of Omnis with a new serial number, upgrading its capabilities

**Note:** The Omnis Deployment tool creates custom installation kits for your Omnis application(s).

You can use it only with runtime versions of Omnis and accompanying software, where the license agreement allows you to copy and distribute the software up to the maximum number of workstations specified in your license agreement. You are therefore bound by the terms and conditions of the software license agreement for the Omnis software you intend to duplicate and distribute.

## What is Deployment?

The Omnis Deployment system is separate from the Omnis Development system. The deployment system is in the `DEPLOY` subdirectory of the Omnis directory on Windows and the Deployment Tool Folder on the Macintosh. This software allows you to build installation disks for end users to run libraries created with the development version of Omnis.

The runtime version of Omnis is also separate and is an abbreviated version of the Omnis hierarchy. Runtime Omnis has no Design menu and does not allow the end-user to change library objects via the Modify menus. It does let the end-user modify search objects and report parameters if the library includes a