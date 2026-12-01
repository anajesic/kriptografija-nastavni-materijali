@echo off
if /i "%~1"=="--otvoren-prozor" goto pokretanje
start "Drugi cas - frekvencijska_analiza" "%SystemRoot%\System32\cmd.exe" /d /k call "%~f0" --otvoren-prozor
exit /b

:pokretanje
setlocal
title Nastavni program - frekvencijska_analiza.py
pushd "%~dp0"
if errorlevel 1 (
    echo Direktorijum programa nije pronadjen. Raspakovati ceo ZIP paket.
    echo Pritisni Enter za zatvaranje...
    pause >nul
    exit /b 1
)
set "KRIPTO_POKRETAC=1"
echo Pokretanje: frekvencijska_analiza.py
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
py -3.12 "frekvencijska_analiza.py"
goto kraj

:python3
py -3 "frekvencijska_analiza.py"
goto kraj

:python
python "frekvencijska_analiza.py"

:kraj
echo.
echo Rezultat ili poruka o gresci prikazani su iznad.
echo Za zatvaranje ovog prozora klikni X.
popd
endlocal
