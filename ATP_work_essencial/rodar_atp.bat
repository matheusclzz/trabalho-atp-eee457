@echo off
REM Uso: rodar_atp.bat caso.atp   (rodar dentro da pasta do caso)
REM Esta versao do tpbigm (MinGW 2024) acha o STARTUP pela variavel GNUDIR, nao por ATPDIR.
set GNUDIR=C:\ATP\solver\
C:\ATP\solver\tpbigm.exe both %1 s -R
