# Deploying the Application

This chapter explains how to deploy the completed Omnis application and how to manage changes to the application as maintenance and enhancement proceeds.

## The Deployment Tool

The Deployment tool is a program that lets developers create master installation disks for deployment to end users. From these disks, you install the libraries together with the Omnis runtime software, Omnis extensions, and DAMs.

### Binding Runtime Software

The Deployment tool lets developers bind Omnis runtime software with their libraries, creating an Omnis executable that can only run a particular set of libraries. You bind a startup library to the Omnis runtime software, then stamp the other libraries as runtime libraries. A startup library can only load runtime libraries, and you can't close a startup library in Omnis without quitting Omnis entirely.

> **Note:** A startup library must have a `STARTUP` menu and must be in the same directory or folder as the Omnis runtime software.

### Loading Libraries in Runtime Omnis

There are two ways to load libraries in runtime Omnis:

- By an `Open library` command in a procedure in the startup library
- By placing the libraries in the Omnis Extensions folder or `EXTERNAL` directory

See Deploying the Application for a discussion of extension libraries and what happens to them when you load Omnis.

### Additional Files

The Deployment tool comes with additional files to assist the advanced developer to write externals.

## Using the Deployment Tool

You use the Deployment tool in conjunction with the Omnis Installer, the program with which you originally installed the development version of Omnis on your hard disk.

Both the Deployment tool and the Omnis Installer use scripts to control their operation. Each script is a separate text file and comprises a set of procedures.

When you launch the Deployment tool, it displays a main dialog window with a number of pushbutton functions. For example, to create your master disks, you would select the Master pushbutton first, and then the directory or folder containing the files to be placed on the master disks. The script does the rest.

## Benefits

The Deployment tool provides the following benefits:

- You can distribute Omnis libraries with the Omnis runtime software, installed automatically for the end user
- You can bind Omnis runtime software to a particular library file, creating an application that always runs the same library
- The Deployment tool reduces the number of diskettes required by compressing all files and automatically spreading them across as many diskettes as needed; the Installer decompresses the files for the end-user