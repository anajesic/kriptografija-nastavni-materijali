@echo off
if /i "%~1"=="--otvoren-prozor" goto pokretanje
start "Sesti cas - prikaz_sertifikata.py" "%SystemRoot%\System32\cmd.exe" /d /k call "%~f0" --otvoren-prozor
exit /b

:pokretanje
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0"
if errorlevel 1 goto direktorijum_greska
set "KRIPTO_POKRETAC=1"
echo Pokretanje: prikaz_sertifikata.py
echo.
if exist ".venv_sesti_cas\Scripts\python.exe" goto okruzenje
py -3.12 -V >nul 2>&1
if not errorlevel 1 goto python312
py -3 -V >nul 2>&1
if not errorlevel 1 goto python3
python -V >nul 2>&1
if not errorlevel 1 goto python
echo Python nije pronadjen. Potrebno je instalirati Python 3.
goto kraj

:okruzenje
".venv_sesti_cas\Scripts\python.exe" "prikaz_sertifikata.py"
if errorlevel 1 goto program_greska
goto kraj

:python312
py -3.12 "prikaz_sertifikata.py"
if errorlevel 1 goto program_greska
goto kraj

:python3
py -3 "prikaz_sertifikata.py"
if errorlevel 1 goto program_greska
goto kraj

:python
python "prikaz_sertifikata.py"
if errorlevel 1 goto program_greska
goto kraj

:program_greska
echo.
echo Program je prekinut. Poruka o gresci je prikazana iznad.
echo Ako poruka pominje cryptography, pokreni PRIPREMI_SESTI_CAS.bat.
echo Za podesavanje biblioteke potreban je pristup internetu.
goto kraj

:direktorijum_greska
echo Direktorijum programa nije dostupan. Raspakovati ceo ZIP paket.
endlocal
exit /b 1

:kraj
echo.
echo Za zatvaranje ovog prozora klikni X.
popd
endlocal
