Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "c:\applications\ISO-27001-auditor-lider_v1.2"
WshShell.Run "python run.py", 0, False
