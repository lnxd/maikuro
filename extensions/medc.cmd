@Echo off
:START
CLS
ECHO.Checking Network Drives..
setlocal enabledelayedexpansion
cd y:\
cd z:\

:CONT0

if not exist y:\ (
ECHO.Error, TV Shows are not mapped. Trying again. Please Wait..
net use y: \\SERVER\share
cd y:\
GOTO :CONT0
)else (
CLS
GOTO CONT1
)

:CONT1

if not exist z:\ (
ECHO.Error, Movies are not mapped. Trying again. Please Wait..
net use z: \\SERVER\share
cd z:\
GOTO :CONT1
)else (
CLS
GOTO CONT2
)

:CONT2

ECHO.Done!
cls
::start /min playwav call2.wav
ECHO.Starting Media Center..
%windir%\ehome\ehshell.exe /nostartupanimation /entrypoint:{CE32C570-4BEC-4aeb-AD1D-CF47B91DE0B2}\{FC9ABCCC-36CB-47ac-8BAB-03E8EF5F6F22}
ECHO.Exit Detected..
ECHO.Cleaning Up..
net use y: /delete
net use z: /delete
CLS
ECHO.Done!
::start /min playwav call3.wav
Echo.Powering down..
REM Suspend command removed before publishing
pause
CLS
::start /min playwav call4.wav
ECHO.Restoring..
GOTO :START