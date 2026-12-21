@echo off
setlocal
cd /d "%~dp0"
set "TEXINPUTS=..;%TEXINPUTS%;"
latexmk -xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error demo.tex
exit /b %errorlevel%
