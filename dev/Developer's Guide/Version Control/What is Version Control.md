# What is Version Control?

Version control is revising objects systematically. In a team environment, with several people likely to work on the same library or even the same objects, you need to be able to control who is doing what, when. Version control gives you that ability.

## Team Collaboration Scenario

Consider a simple team situation. Programmer Miles, having been the main developer of the Tours library, finds himself unable to complete a couple of window objects because he doesn't know anything about the graphics library the team uses to display photos of the tour destinations. Programmer Clothilde does understand this, having written most of the interface. Can Miles let Clothilde just go in and add the code to the library? Only if he's willing to stop working on that library for a while so Clothilde can integrate her changes without overwriting the changes Miles is working on.

## The Version Control Solution

The solution to this problem is version control. Version control lets you check out part of the application (in this case a window object), locking it for your use, while others can still check out other objects in the system. When you're finished with your changes, you check the object back in, releasing it for further work by others. Version control is similar in a way to transaction management in a database system (see Client/Server Programming).

In this case, Miles first puts the library into the version control system. Then Clothilde checks out the two windows she needs to change, while Miles checks out three or four other objects. Although Miles may need to change one of the windows, he can't do it until Clothilde checks in the objects. When she does, he checks them out and changes them.

## Version Control Workflow

```
Build Project

Create Initial
Library
Version

Format
Objects

VCS
Repository

Libraries of Format Objects

Format Objects

Check Out
Format
Objects

Library

Unlocked Format
Objects

Locked Format
Objects

Local Library

Check In
Format
Objects

Locked and
Revised Format
Objects

Locked Format Objects

Revised Local
Library

Locked and Revised
Format Objects

Revise Object

Locked and Revised Format Objects
```

> **Important:** It's important to realize that version control does not happen in a vacuum. It may be important for Miles to make his changes even though Clothilde hasn't finished. The real programming world may need quick action. What version control does is to ease communication between programmers. Miles can go to Clothilde and ask her to integrate the changes he wants to make with her own; he can ask her to check the objects in to let him make the changes (then he would help her integrate his changes into her changed version after she checks it out again); or he can simply communicate that he's waiting to make changes.

## Omnis VCS Features

The Omnis VCS helps you in situations like this by providing you with a way to store your libraries and objects in a repository and with check-in/check-out control over changes to the objects. It also helps you manage releases by building a library from the VCS database using the right versions for the release.