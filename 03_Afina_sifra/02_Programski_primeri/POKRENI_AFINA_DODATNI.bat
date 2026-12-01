@echo off
setlocal
title Nastavni program - afina_dodatni.py
pushd "%~dp0"
if errorlevel 1 (
    echo Direktorijum programa nije pronadjen. Raspakovati ceo ZIP paket.
    echo Pritisni Enter za zatvaranje...
    pause >nul
    exit /b 1
)
set "KRIPTO_POKRETAC=1"
echo Pokretanje: afina_dodatni.py
echo.
py -3.12 -V >nul 2>&1
if not errorlevel 1 goto python312
py -3 -V >nul 2>&1
if not errorlevel 1 goto python3
python -V >nul 2>&1
if not errorlevel 1 goto python
echo Python nije pronadjen. Program se moze pokrenuti iz IDLE-a.
goto kraj

:python312
py -3.12 "afina_dodatni.py"
goto kraj

:python3
py -3 "afina_dodatni.py"
goto kraj

:python
python "afina_dodatni.py"

:kraj
echo.
echo Rezultat ili poruka o gresci prikazani su iznad.
echo Pritisni Enter za zatvaranje...
pause >nul
popd
endlocal
