# Supervisor Status Warning

⚠️ If you change the status of the only Supervisor to Participant or Observer, then Save Changes, you might as well just delete the VCS repository and start over. You can no longer access the repository as a Supervisor. You won't be able to add any more users or perform any other supervisory functions in that project.

# Granting Object Privileges

If you are the first user to put an object under version control, you are the owner of that object. To allow other developers access to the object, you must grant them privileges to it. Without granted privileges, other developers may only view and get information about the object in the VCS main window as observers. Supervisors always have all privileges.

## Assigning Privileges

To grant object privileges:

- Click on the **Assign Privileges** pushbutton on the VCS window tool bar

The Assign Privileges window lets you select a set of users and a set of objects. You can then choose from the three privileges to grant to the users for those objects:

### Privilege Types

**Read/Write**

The user may check in, check out, copy out, associate, get information on, build libraries with, and grant privileges to other users for an object.

**Read Only**

The user may get information on, associate, build libraries with, and copy out an object into a local library, but cannot check out the object nor check it back in with changes.

**Info Only**

The user may get information on an object.

ℹ️ Assigning the **Info Only** privilege also revokes other existing privileges from a user. Info Only is the default privilege that any user has for an object. The owner of the object must grant the user (including a Supervisor user) the **Read Only** or **Read/Write** privileges necessary to building libraries or changing the object.

ℹ️ You must be the owner of an object to dissociate, delete, or rename it.

## Setting Privileges

The Assign Privileges window lets you set privileges for different combinations of users and objects:

- Select one or more users and one or more objects
- Click a radio button to mark the privilege you want to grant and click the **Set** button to grant the privilege to the user on the object

### Single User and Object Selection

If you select one object and one user, you grant a privilege on that object to that user by clicking the privilege radio button. If you select only one user and one object, the radio buttons show the current privilege. If there is no privilege for the object yet, none of the radio buttons are active and there is a message, "Not assigned yet", underneath them. You can also inspect privileges by selecting one object and one user.

### Multiple User or Object Selection

If you select more than one user or more than one object, the radio buttons show no privilege level and the message "(Select group privilege)" appears beneath the radio buttons.

## Privilege Requirements

You must have **Read/Write** privileges for an object to grant privileges for it to other users. The owner of an object always starts with **Read/Write** privileges for the object. If you select objects for which you don't have **Read/Write** privileges, Omnis disables the radio buttons and **Set** button. If you select objects for some of which you have **Read/Write** privileges, you can use the radio buttons. Omnis does not, however, grant the privileges to the user(s) on those objects for which you do not have **Read/Write** privilege.