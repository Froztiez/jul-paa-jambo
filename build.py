"""Bundle the website and its photos into one offline HTML file."""
from pathlib import Path
import base64

root = Path(__file__).parent
page = (root / 'index.html').read_text()
css = (root / 'style.css').read_text()
page = page.replace('<link rel="stylesheet" href="style.css">', '<style>' + css + '</style>')
for photo in root.glob('*.jpg'):
    if photo.name in page:
        data = base64.b64encode(photo.read_bytes()).decode()
        page = page.replace(photo.name, 'data:image/jpeg;base64,' + data)
(root / 'Jul-paa-Jambo.html').write_text(page)
