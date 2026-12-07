@echo off
cd /d "%~dp0"
if not defined MAX_MEMORY set MAX_MEMORY=6G
if not defined JAVA set JAVA=java
"%JAVA%" -Xms1G -Xmx%MAX_MEMORY% @java9args.txt -jar lwjgl3ify-forgePatches.jar nogui %*
