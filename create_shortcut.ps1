$WshShell = New-Object -comObject WScript.Shell
$StartupPath = "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup"
$Shortcut = $WshShell.CreateShortcut("$StartupPath\ISO27001_Capacitacion.lnk")
$Shortcut.TargetPath = "c:\applications\ISO-27001-auditor-lider_v1.2\run_hidden.vbs"
$Shortcut.WorkingDirectory = "c:\applications\ISO-27001-auditor-lider_v1.2"
$Shortcut.Description = "Autoarranque Servidor ISO 27001"
$Shortcut.IconLocation = "shell32.dll, 137"
$Shortcut.Save()
Write-Host "Acceso directo creado correctamente en $StartupPath\ISO27001_Capacitacion.lnk"
