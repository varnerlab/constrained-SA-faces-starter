"""Check the compiled proposal and its single-source plain-text abstract."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
pdf = root / 'sa-faces-starter.pdf'
info = subprocess.check_output(['pdfinfo', str(pdf)], text=True)
pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
assert pages == 15, f'Expected the 15-page proposal, got {pages}'
log = (root / 'build/main.log').read_text()
problems = re.findall(r'^.*(?:Overfull|Missing character|undefined references|undefined citations|LaTeX Warning: Reference|LaTeX Warning: Citation).*$', log, re.M)
assert not problems, '\n'.join(problems)
abstract = (root / 'abstract.txt').read_text().strip()
assert abstract and abstract.isascii()
assert not re.search(r'[\\${}*_#<>]', abstract), 'Markup in abstract'
source = (root / 'main.tex').read_text()
assert '\\input{abstract.txt}' in source
text = subprocess.check_output(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], text=True)
pdf_abstract = text.split('Abstract', 1)[1].split('Introduction', 1)[0]
pdf_abstract = re.sub(r'\s*1\s*$', '', pdf_abstract.strip())
normalize = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('-\n', '')).strip()
assert normalize(pdf_abstract) == normalize(abstract), 'PDF abstract mismatch'
for title in ['Algorithm 1 ', 'Algorithm 2 ', 'Algorithm 3 ', 'Algorithm 4 ', 'Algorithm 5 ']:
    assert title in text, f'Missing {title}'
assert source.count('\\begin{algorithm}[htbp]') == 5
assert source.count('\\begin{algorithmic}[1]') == 5
assert source.count('\\REQUIRE') == 5 and source.count('\\ENSURE') == 5
assert '\\begin{pseudocode}' not in source and 'DefineVerbatimEnvironment' not in source
print(f'PDF: {pages} pages; five pseudocode algorithms; no overflow or unresolved references.')
print(f'Abstract: {len(abstract.split())} words, {len(abstract)} characters; synchronized with PDF.')
print('No venue limit specified. Visual review must also follow layout edits.')
