# बॉक्स और डायमंड
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: bd-screen-hi.pdf bd-print-hi.pdf bd-print-cover-hi.pdf index.html

print: bd-print-hi.pdf bd-print-cover-hi.pdf

# the cover reads the number of pages of the print version
bd-print-cover-hi.pdf: bd-print-hi.pdf

%-hi.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html bd-screen-hi.pdf
	convert bd-screen-hi.pdf[0] bd.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c bd-screen.tex bd-print.tex bd-print-cover.tex
