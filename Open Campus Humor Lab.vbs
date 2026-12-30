Option Explicit
Dim shell, files, folder, python, launcher
Set shell = CreateObject("WScript.Shell")
Set files = CreateObject("Scripting.FileSystemObject")
folder = files.GetParentFolderName(WScript.ScriptFullName)
python = folder & "\.venv\Scripts\pythonw.exe"
launcher = folder & "\launch.pyw"
If Not files.FileExists(python) Then
  MsgBox "The Python environment is missing. See README.md for setup.", vbExclamation, "Campus Humor Lab"
  WScript.Quit
End If
shell.CurrentDirectory = folder
shell.Run """" & python & """ """ & launcher & """", 0, False
