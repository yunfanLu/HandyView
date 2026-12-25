' HandyView silent launcher for Windows (no console window).
' Usage: double-click, or drop an image/file onto this script.
Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")
strDir = fso.GetParentFolderName(WScript.ScriptFullName)
sh.CurrentDirectory = strDir

strPy = strDir & "\.venv\Scripts\pythonw.exe"
If Not fso.FileExists(strPy) Then
    MsgBox "HandyView environment not found." & vbCrLf & _
           "Please run 运行HandyView.bat once to finish installation.", 16, "HandyView"
    WScript.Quit 1
End If

Set args = WScript.Arguments
strArg = ""
For Each a In args
    strArg = strArg & " """ & a & """"
Next

sh.Run """" & strPy & """ -m handyview.handyviewer" & strArg, 0, False
