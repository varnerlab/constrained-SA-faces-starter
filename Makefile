.PHONY: all check clean
# latexmk decides whether LaTeX must run, so make always calls latexmk. A fresh
# git clone gives every file the same time stamp, so a make rule based on file
# times would skip the build and leave no build/main.log for check_outputs.py.
all:
	mkdir -p build
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
	cp build/main.pdf sa-faces-starter.pdf

check: all
	python3 check_outputs.py

clean:
	latexmk -C -outdir=build main.tex
