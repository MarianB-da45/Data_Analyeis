# Topic 2: Installing Python and Setting Up the Environment

## Installing Python on Windows

1. **Download Python**:
   - Go to the official Python website: https://www.python.org/downloads/
   - Download the latest version of Python (e.g., Python 3.11 or newer).

2. **Run the Installer**:
   - Run the downloaded `.exe` file.
   - Important: Check the box "Add Python to PATH" during installation.
   - Click "Install Now" and follow the prompts.

3. **Verify Installation**:
   - Open Command Prompt or PowerShell.
   - Type `python --version` and press Enter.
   - You should see the Python version displayed (e.g., Python 3.11.0).

## Setting Up the Development Environment

1. **Install a Code Editor**:
   - Download and install Visual Studio Code (VS Code) from https://code.visualstudio.com/
   - It's free and has great Python support.

2. **Install Python Extension in VS Code**:
   - Open VS Code.
   - Go to Extensions (Ctrl+Shift+X).
   - Search for "Python" and install the official Python extension by Microsoft.

3. **Create a Project Folder**:
   - Create a new folder for your Python projects.
   - Open this folder in VS Code.

4. **Install Required Packages**:
   - For data analysis, you'll need libraries like Pandas, NumPy, and Matplotlib.
   - Open a terminal in VS Code (View > Terminal).
   - Run: `pip install pandas numpy matplotlib`

5. **Test Your Setup**:
   - Create a new file `test.py` with: `print("Hello, Python!")`
   - Run it by right-clicking and selecting "Run Python File in Terminal".

## Troubleshooting

- If `python` command is not recognized, ensure Python is added to PATH.
- If pip doesn't work, try `python -m pip install <package>`.
- For more help, visit https://docs.python.org/3/using/windows.html

You're now ready to start coding!