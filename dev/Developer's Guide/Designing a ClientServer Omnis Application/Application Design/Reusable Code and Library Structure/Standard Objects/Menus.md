# Reusable Code and Library Structure

You can dramatically improve your programming productivity in Omnis over time by developing reusable Omnis code. There are several techniques you can use that give you the ability to use your code over and over in different programming situations. This section provides guidelines on developing reusable code in Omnis and shows you how to construct libraries for maximum reuse.

## Standard Objects

You can construct a set of standard format objects in each library that are repositories of reusable code that you can call from anywhere in the library. Standard objects get tested once and reused many times, providing safer, more productive code to do standard tasks.

### Menus

Menus are essentially procedure containers, though you use them as menu definitions in the graphical interface as well. You can use menus as collections of reusable code. You don't need to install a menu to call the procedures in it, and you can easily shift such a menu from library to library as you develop new libraries that use the same procedures. Here are some possibilities with standard naming prefixes:

**Library Menu (`MN_Library`)**

A menu that serves as a code repository within a single Omnis library (window control procedures with standard features, for example).