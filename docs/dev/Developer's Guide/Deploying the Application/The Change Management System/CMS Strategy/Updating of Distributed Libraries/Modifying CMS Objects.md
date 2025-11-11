# Modifying CMS Objects

If for some reason you decide to alter any of the CMS objects or the CMS section of the `STARTUP` menu in your library, please be aware that the CMS database may not contain those changes until the first usage after updating. 

When the remote library updates itself, it uses the existing CMS objects within the library, and even if you replace those objects with updates, the original image remains in the database until the next updating session. The changes will thus not take effect until the next time you run the client software. The one exception to this is the `STARTUP` menu, which the CMS reinstalls after the update process.

> **⚠️ Warning:** Modifying the CMS objects or the CMS startup code is not recommended, and you should avoid doing it if at all possible. For safety, you should put any initialization code into a separate procedure, then insert a single call to that procedure in `STARTUP/0`. Then you can change your code in the called procedure instead of changing `STARTUP/0` and perhaps accidentally modifying the CMS code.