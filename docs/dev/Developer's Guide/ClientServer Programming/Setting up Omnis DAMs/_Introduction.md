# Setting up Omnis DAMs

This section tells you how to set up each of the individual DAMs.

## Requirements

Every DAM needs specific client/server system software to run; each section below lists that software. Each module also requires:

- Omnis in its current version
- Appropriate networking software

> **Important:** You must install your networking software and server software and make sure they work using the installation and maintenance instructions for that software.

## Memory Settings (Macintosh)

To use some DAMs on the Macintosh, you may need to increase the amount of memory with which Omnis runs.

### Adjusting Memory Allocation

1. Find the Omnis program in the Omnis folder and select it
2. Press `Cmnd-I` or pick the **Get Info** command from the **File** menu

You will see a window with information about the program. In the lower right hand corner, there will be three memory settings, including a **Preferred** setting. Omnis requires 6MB by itself. The largest DAM is the SQL Server one, which needs around 2MB. Thus 8MB is a minimum setting and 10MB is a reasonable setting for Omnis used with SQL Server. You should adjust this amount to the DAM you are actually using by experimentation. You can adjust the memory of the DAM either by installing Omnis from scratch or by using the ResEdit utility; see the SQL Server DAM troubleshooting section below for details on using ResEdit.

### 32-bit Addressing

> **Warning:** You may need to turn off Macintosh 32-bit addressing when you use DECnet, as it can cause problems.

Follow these steps to turn off 32-bit addressing:

1. Open the **Memory** Control Panel
2. Select the **Off** radio button for 32-bit addressing
3. Restart your Macintosh

> **Note:** If your Macintosh does not support 32-bit addressing, you will not see this section in the Memory Control Panel and need do nothing.

## Important Precautions

> **Warning:** You must make sure that no other copies of any DAM are located in the Omnis Extensions or Omnis folders (`EXTERNAL` or `OMNIS` directories in Windows), regardless of the filename. For example, if you also have a version of the Rdb DAM called `O7RDB Alpha` in the Omnis Extensions folder, Omnis might load the wrong version or crash when you try to start the DAM.