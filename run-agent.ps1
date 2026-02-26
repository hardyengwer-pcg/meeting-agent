$PSScriptRoot = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
$PythonPath = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
$MainPath = Join-Path $PSScriptRoot "main.py"

if (-not (Test-Path $PythonPath)) {
    Write-Error "Virtual environment not found at $PythonPath. Please make sure you are in the correct directory."
    exit
}

& $PythonPath $MainPath
