# Sharing Libraries

In Omnis, there is no distinction between multi-user and single-user modes. You can create and change objects when more than one user loads a library at the same time, provided that the disk volume where you store the library is sharable.

> **Note:** All Macintosh and networked volumes are sharable, but DOS is only sharable if you run the DOS `SHARE` command. If you open a library or data file on a non-sharable volume, Omnis opens the files in exclusive mode, and the operating system prevents you from opening the files more than once.

## Library Concurrency and Version Control

Although Omnis always ensures the integrity of objects, there is no built-in locking or concurrency checking to prevent two users from modifying the same object. If more than one user opens an object in design mode, the last one to close the object overwrites the changes made by the other users. There is no way to ensure that changes made to an object are seen by other users before the library is re-opened; objects are cached in memory and it is not possible to predict when Omnis will discard an object from the cache.

The Version Control System (VCS) described in Chapter 10 provides you with a locking scheme. If you put your libraries under version control, you eliminate the risk if you have multiple developers working on the same library.

---

**Note:** You may find that some servers don't work well with parallel strands of SQL executing simultaneously. You will need to experiment with your server software to determine what the issues are.