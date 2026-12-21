# Use XeLaTeX directly. Opt into continuous preview with latexmk -pvc.
$pdf_mode = 5;
$xelatex = 'xelatex -interaction=nonstopmode -file-line-error -halt-on-error -synctex=1 -no-shell-escape %O %S';
@default_files = ('demo.tex');
$show_time = 1;
