Building with a Custom PyInstaller Bootloader

This guide explains how to build your application using a modified PyInstaller setup. The main reason for this process is to create an executable that avoids being flagged by security scans like YARA-rules.

Step 1: Rebuild the Bootloader

First, you need to compile the custom bootloader.

    Open a terminal and navigate to the bootloader directory inside the main pyinstaller folder.
    Bash

cd path/to/pyinstaller/bootloader

Run the following commands one by one. This cleans any old builds, configures the new one, and then creates it.
Bash

    python waf distclean
    python waf configure
    python waf all

Step 2: Build Your Executable (.exe)

With the new bootloader ready, you can now build your application.

    Navigate back to the root pyinstaller/ directory.
    Bash

cd path/to/pyinstaller/

Run the PyInstaller command, pointing it to your application's .spec file.
Bash

    # General command structure
    python -m PyInstaller "path/to/your/app.spec"

    # Example
    python -m PyInstaller "C:\Users\ravel\OneDrive\Desktop\zip\home\vlhn\dev\new-health-check-poc\DPHealthCheck.spec"

    Your new .exe file will be located in the dist/ folder, for example: pyinstaller/dist/YourAppName/YourApp.exe.

Step 3: IMPORTANT - How to Fix DLL Errors on Run

After building, you might get an error about missing .dll files when you try to run the .exe. Here is the simple fix.

    Go to the output folder where your .exe is located (e.g., dist/YourAppName/).

    You will find a folder named _internal in that same directory.

    Copy all the files from inside the _internal folder.

    Paste them into the main application folder (the same place where your .exe is).

After doing this, your executable should run without any .dll errors.
