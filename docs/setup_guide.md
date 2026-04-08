# Setup Guide

Everything you need to get your computer ready for this Python course.

---

## What You Need Before Starting

- **A computer** -- Windows, Mac, or Linux all work. This guide focuses on Windows, but the steps are similar on other systems.
- **An internet connection** -- You will need to download a few free programs.
- **About 30 minutes** -- That is all it takes to get everything set up.

You do NOT need any programming experience. That is what this course is for.

---

## Step 1: Install Python

Python is the programming language you will be learning. You need to install it on your computer so your computer knows how to run Python code.

### 1.1 Download Python

1. Open your web browser (Chrome, Edge, Firefox, etc.).
2. Go to **[https://www.python.org](https://www.python.org)**.
3. Hover over the **Downloads** tab at the top of the page.
4. Click the big yellow button that says **Download Python 3.x.x** (the exact number will vary -- just get the latest version).
5. A file will download. It will be named something like `python-3.12.4-amd64.exe`.

### 1.2 Run the Installer

1. Open the downloaded file (double-click it).
2. **IMPORTANT: At the bottom of the first screen, check the box that says "Add Python to PATH".** This is the most common mistake beginners make. If you skip this, Python will not work from the terminal later.
3. Click **Install Now** (the recommended option at the top).
4. Wait for the installation to finish. It usually takes a minute or two.
5. Click **Close** when it says "Setup was successful."

### 1.3 Verify Python Is Installed

1. Press `Windows + R` on your keyboard (hold the Windows key and press R).
2. Type `cmd` and press Enter. This opens the Command Prompt (a black window where you type commands).
3. Type the following and press Enter:

```
python --version
```

4. You should see something like:

```
Python 3.12.4
```

If you see a version number, Python is installed correctly. If you see an error, jump to the Troubleshooting section at the bottom of this guide.

---

## Step 2: Install VS Code (Your Code Editor)

VS Code (Visual Studio Code) is a free program where you write your code. Think of it like Microsoft Word, but for programming.

### 2.1 Download VS Code

1. Go to **[https://code.visualstudio.com](https://code.visualstudio.com)**.
2. Click the big blue **Download for Windows** button.
3. Open the downloaded file and follow the installer steps. The default options are fine.

### 2.2 Install the Python Extension

VS Code needs a helper tool (called an "extension") to understand Python code.

1. Open VS Code.
2. On the left side, click the **Extensions** icon. It looks like four small squares (one is detached from the others).
3. In the search bar at the top, type **Python**.
4. Find the one made by **Microsoft** (it will be the first result and should say "Microsoft" underneath).
5. Click the blue **Install** button.
6. Wait a few seconds for it to finish.

### 2.3 How to Open a Folder in VS Code

When you work on a project, you should open the whole folder -- not just one file. This gives you access to all your files in the sidebar.

1. Open VS Code.
2. Click **File** in the top menu bar.
3. Click **Open Folder...**.
4. Navigate to the folder where you want to keep your Python files (for example, `D:\Programming\python\python_tutorial`).
5. Click **Select Folder**.
6. You will now see all the files in that folder on the left side of VS Code.

### 2.4 How to Open the Terminal in VS Code

The terminal is a text area at the bottom of VS Code where you can type commands (like running your Python files).

1. In VS Code, go to the top menu bar and click **Terminal**.
2. Click **New Terminal**.
3. A panel will open at the bottom of the screen. This is your terminal.
4. You can also use the keyboard shortcut: **Ctrl + `** (the backtick key is usually above the Tab key).

---

## Step 3: How to Run a Python File

Once you have Python and VS Code installed, here is how you actually run your code.

### Method 1: From the VS Code Terminal

1. Make sure you have a Python file open (it should end in `.py`, for example `hello.py`).
2. Open the terminal in VS Code (see section 2.4 above).
3. Type the following and press Enter:

```
python filename.py
```

Replace `filename.py` with the actual name of your file. For example:

```
python hello.py
```

4. The output of your program will appear in the terminal.

### Method 2: Using the Play Button

1. Open a `.py` file in VS Code.
2. Look at the top-right corner of the editor. You should see a small **play button** (a triangle pointing right).
3. Click it.
4. VS Code will open the terminal and run your file automatically.

This is the easiest way to run your code.

---

## Step 4: Install Node.js (For Level 10 -- Full Stack)

You only need Node.js when you reach Level 10 of the course. Node.js lets you run JavaScript outside of a web browser, and it comes with a tool called npm (Node Package Manager) that helps you install JavaScript libraries.

### 4.1 Download Node.js

1. Go to **[https://nodejs.org](https://nodejs.org)**.
2. You will see two download buttons. Click the one that says **LTS** (Long Term Support). This is the stable, recommended version.
3. Open the downloaded file and follow the installer steps. The default options are fine.

### 4.2 Verify Node.js Is Installed

1. Open a new terminal (close any old ones first -- the old terminal will not know about the new installation).
2. Type the following and press Enter:

```
node --version
```

You should see something like `v20.11.1`.

3. Also check npm:

```
npm --version
```

You should see something like `10.2.4`.

If both show version numbers, you are good to go.

---

## Troubleshooting Common Issues

### "python is not recognized as an internal or external command"

This is the most common issue. It means Python is installed, but your computer does not know where to find it. This is called a "PATH issue."

**How to fix it:**

1. Uninstall Python:
   - Open **Settings** (press `Windows + I`).
   - Go to **Apps** > **Installed Apps**.
   - Find Python, click the three dots, and click **Uninstall**.
2. Re-download and re-install Python from [python.org](https://www.python.org).
3. This time, **make absolutely sure you check "Add Python to PATH"** at the bottom of the first installer screen.
4. After reinstalling, close ALL terminal/command prompt windows and open a new one.
5. Try `python --version` again.

**Alternative fix (without reinstalling):**

1. Search for **"Environment Variables"** in the Windows Start menu.
2. Click **"Edit the system environment variables"**.
3. Click the **Environment Variables** button at the bottom.
4. Under **System variables**, find the variable called **Path** and double-click it.
5. Click **New** and add the path where Python is installed. It is usually something like:
   - `C:\Users\YourName\AppData\Local\Programs\Python\Python312\`
   - `C:\Users\YourName\AppData\Local\Programs\Python\Python312\Scripts\`
6. Click **OK** on all windows.
7. Open a new terminal and try again.

### Wrong Python Version

Sometimes you might have an old version of Python, or multiple versions installed.

**How to check your version:**

```
python --version
```

**If you need to update:**

1. Go to [python.org](https://www.python.org) and download the latest version.
2. Run the installer. It will update your existing installation.
3. Make sure "Add Python to PATH" is checked.
4. Open a new terminal and check the version again.

### "No module named ..." Error

If you get this error when trying to import something, it means a package is not installed.

**How to fix it:**

```
pip install package_name
```

Replace `package_name` with whatever module is missing. For example:

```
pip install requests
```

### VS Code Does Not Recognize Python

If VS Code shows errors or does not highlight your Python code:

1. Make sure the Python extension is installed (see section 2.2).
2. Press `Ctrl + Shift + P` to open the Command Palette.
3. Type **"Python: Select Interpreter"** and press Enter.
4. Choose the Python version you installed.

### Terminal Shows the Wrong Directory

If the terminal is not in the right folder:

1. Make sure you opened the correct folder in VS Code (see section 2.3).
2. You can also navigate to the right folder in the terminal by typing:

```
cd path\to\your\folder
```

For example:

```
cd D:\Programming\python\python_tutorial
```

---

## You Are Ready

If you have completed all the steps above, your computer is set up and ready for the course. Open VS Code, create a new file called `hello.py`, type the following, and run it:

```python
print("Hello, World!")
```

If you see `Hello, World!` in the terminal, congratulations -- you are ready to start learning Python.
