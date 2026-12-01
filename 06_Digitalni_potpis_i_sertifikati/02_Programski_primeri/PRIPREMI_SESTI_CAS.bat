@echo off
if /i "%~1"=="--otvoren-prozor" goto pokretanje
start "Priprema sestog casa" "%SystemRoot%\System32\cmd.exe" /d /k call "%~f0" --otvoren-prozor
exit /b

:pokretanje
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0"
if errorlevel 1 goto direktorijum_greska
echo Priprema okruzenja za sesti cas.
echo Instalira se cryptography 50.0.0 u zasebno okruzenje ovog foldera.
echo Za prvo instaliranje potreban je pristup internetu.
echo Postojeci kljucevi i sertifikati ostaju sacuvani.
echo.
if not exist "requirements.txt" goto zahtevi_greska
if exist ".venv_sesti_cas\Scripts\python.exe" goto instalacija
py -3.12 -V >nul 2>&1
if not errorlevel 1 goto python312
py -3 -V >nul 2>&1
if not errorlevel 1 goto python3
python -V >nul 2>&1
if not errorlevel 1 goto python
echo Python nije pronadjen. Potrebno je instalirati Python 3.
goto greska

:python312
py -3.12 -m venv ".venv_sesti_cas"
if errorlevel 1 goto greska
goto instalacija

:python3
py -3 -m venv ".venv_sesti_cas"
if errorlevel 1 goto greska
goto instalacija

:python
python -m venv ".venv_sesti_cas"
if errorlevel 1 goto greska
goto instalacija

:instalacija
".venv_sesti_cas\Scripts\python.exe" -c "import cryptography; assert cryptography.__version__ == '50.0.0'; from cryptography import x509; from cryptography.hazmat.primitives.asymmetric import rsa" >nul 2>&1
if not errorlevel 1 goto spremno
".venv_sesti_cas\Scripts\python.exe" -m pip install --disable-pip-version-check --only-binary=:all: --retries 1 --timeout 30 -r "requirements.txt"
if errorlevel 1 goto greska
".venv_sesti_cas\Scripts\python.exe" -c "import cryptography; assert cryptography.__version__ == '50.0.0'; from cryptography import x509; from cryptography.hazmat.primitives.asymmetric import rsa; print('cryptography:', cryptography.__version__)"
if errorlevel 1 goto greska

:spremno
echo.
echo PRIPREMA JE USPESNA.
echo Sada pokreni POKRENI_POTPIS_PRIMER.bat.
echo Ocekuje se redom: True, False, False.
goto kraj

:zahtevi_greska
echo Nedostaje requirements.txt. Raspakovati ceo novi ZIP paket.
goto greska

:greska
echo.
echo PRIPREMA NIJE USPESNA. Poruka o gresci je prikazana iznad.
echo Sacuvaj sliku ovog prozora radi utvrdjivanja uzroka.
goto kraj

:direktorijum_greska
echo Direktorijum nije dostupan. Raspakovati ceo ZIP paket.
endlocal
exit /b 1

:kraj
echo.
echo Za zatvaranje ovog prozora klikni X.
popd
endlocal
