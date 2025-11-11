# Design Tips

Omnis is a large and complex programming environment. You will find as you become more experienced in using Omnis that you develop a set of design tricks that make it easier for you to build and maintain Omnis libraries and applications. This section introduces some tricks Omnis programmers have developed over the years in building real-world Omnis applications. These are not standards, they are suggestions for good design of Omnis applications.

## Initialization Procedures

Initialization procedures are a special kind of procedure that requires some extra care in programming. The purpose of an initialization procedure is to set up some object (a window, a menu, or even a library) for further work by the end user.

You would usually set up the window control procedure for the window in the initialization procedure with the `Set window control procedure` command. Though not required, it is a logical place to do it and you will always know where to look for it.