"""Génère la version statique du site dans le dossier site/ pour GitHub Pages."""
import json
import shutil
from pathlib import Path
from selection import selection

ROOT = Path(__file__).parent


def build(out=ROOT / 'site'):
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir()
    shutil.copy(ROOT / 'index.html', out / 'index.html')
    shutil.copy(ROOT / 'maisons-valreas.csv', out / 'maisons-valreas.csv')
    if (ROOT / 'assets').exists():
        shutil.copytree(ROOT / 'assets', out / 'assets')
    (out / 'valreas.json').write_text(json.dumps(selection(), ensure_ascii=False))
    (out / '.nojekyll').write_text('')


if __name__ == '__main__':
    build()
