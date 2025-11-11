# Internationalization of Libraries

If you are developing Omnis libraries for an international market, you will often want to change certain aspects of your libraries for distribution in different languages. This section describes the translation tools available through the Omnis Utilities menu.

## Language Tools Overview

The Utilities menu includes the **Language Tools** menu item. You can use this to create foreign language versions of your libraries.

You can generate, translate, and re-import text files containing all the text items in the design library into another language using a good, heavy-duty text editor.

> **Warning:** Under no circumstances use a word processor, since this kind of tool almost always embeds special formatting characters into the text.

## Translation Workflow

After the translation, you use the **Utilities > Language Tools > Import** menu item to import the text file into the library to produce the foreign language version of the library. There is also provision for partial translation using a merge option.

> **Note:** You should translate your library after finishing the work on it and freezing the code; otherwise, you have to repeat the process for any new text you add. Internationalization requires somewhat more discipline in the development process than single-language development; Blyth suggests using the VCS for projects involving internationalization.