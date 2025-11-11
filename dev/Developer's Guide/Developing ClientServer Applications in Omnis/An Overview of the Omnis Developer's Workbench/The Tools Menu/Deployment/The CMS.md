# Version Control and Deployment

## Automatic Library Building

The VCS allows you to automatically build a particular version of a library, inserting the format object revisions you've specified as belonging to that version of the library.

## Deployment

Once you have developed your client/server application, you must deploy your client application and the Omnis runtime environment to the client users. The deployment tool lets you package the application, and the Change Management System (CMS) lets you automatically update deployed systems over a network.

This section describes the general features of the deployment tool and the CMS. See *Deploying the Application* for complete information on these tools.

### The CMS

The CMS is an Omnis library that manages library revisions and change deployment. The CMS stores object revisions in a repository. You can also use the CMS to install startup code in a library. When an end user runs the library, the startup code checks the CMS repository for changes to the library, then automatically downloads them and installs them in the deployed library. See *Deploying the Application* for details about its use.

The CMS menu, installed when you open the CMS library, gives you access to the Administration window and to the repository management and startup code installation features of the CMS. It also lets you log off from the CMS repository.

#### CMS Administration Window

The CMS Administration window lets you:

- Import and reimport libraries
- Modify or delete libraries