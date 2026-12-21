@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" (
  latexmk demo.tex
) else (
  latexmk %*
)
exit /b %errorlevel%
