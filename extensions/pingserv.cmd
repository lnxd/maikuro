@echo off

::Retrieve Server Name
for /f "tokens=1,2 delims==" %%a in (32cfg.ini) do ( 
if %%a==Server set server=%%b 
) 

::Ping Server
ping -n 1 %server%