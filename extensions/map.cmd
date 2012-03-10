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
exit