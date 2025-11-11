# Developing Client/Server Applications in Omnis

## An Overview of Omnis Application Architecture

An application is a computer program you run to do a series of related tasks. Omnis is a software system that lets you build and run applications on multiple platforms (operating systems) without change. Omnis focuses on the development of client/server applications.

## Client/Server Computing and Omnis

Client/Server computing breaks programs into two parts: one part on your local workstation—the client—that requests data, and the rest on one or more server machines that supply the data. Omnis gives you an easy way to build graphical user interfaces for the client. It also lets you connect easily to servers using standard database software.

This manual takes you through all the parts of Omnis you will need to build a complete client/server system.

## Omnis Architecture Overview

This section presents the overall structure of Omnis, as shown in the accompanying figure.

### Client Components

Client components include:

- **Application library files**: Collections of objects stored in a single file
- **Local data files**: Files that contain data stored on the workstation
- **The Omnis program**: The executable file that implements the Omnis system
- **Support libraries** (Workbench, VCS, CMS): Library files that provide specific services to Omnis developers
- **Extensions** (both Omnis- and user-supplied): Programs external to Omnis that provide specific services to Omnis library objects

### Server Interface Components

Server interface components include:

- **Data access modules (DAMs)**: Let you connect to server software
- **Network interface software**: Mediates the client-server connection
- **Server support software**: Implements the database server
- **Databases**: Storage on the server containing the data you want to use

## How an Omnis Application Works

Working in the application, you interact with the Omnis runtime system (part of the Omnis program) to enter events—actions that have some significance within Omnis, such as mouse clicks or key presses. Your library files interpret these events and, with the Omnis program and extensions to it, do the work of the application. Your libraries request data from the server through DAMs and the client/server software of your choice.

The architecture consists of:

- **Library** → **Omnis** (with Extension and DAM Module) → **Network Support Software** → **Server Support Software** → **Database**
- **Workbench** supports the development environment
- **Data File** provides local data storage
- **An Omnis Application Window** provides the user interface