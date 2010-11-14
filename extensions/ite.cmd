@echo off

cd..
if not exist logs goto mkdire
goto FileWrite

:mkdire
mkdir logs
goto FileWrite

:FileWrite
cd logs
set YYYYMMDD=%date:~10,4%.%date:~7,2%.%date:~4,2%
echo.%time% : Error:    Internet Connection Failed>>Log(%YYYYMMDD%).log
exit