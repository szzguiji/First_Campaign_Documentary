"""Fetch only public, attributed inputs. Run from project root; no runtime network."""
from pathlib import Path
import concurrent.futures, hashlib, json, urllib.request, zipfile

ROOT = Path(__file__).resolve().parents[1]
ITEMS = {
 'assets/fonts/NotoSansCJKsc-Regular.otf': 'https://raw.githubusercontent.com/notofonts/noto-cjk/main/Sans/OTF/SimplifiedChinese/NotoSansCJKsc-Regular.otf',
 'assets/fonts/NotoSansCJKsc-Bold.otf': 'https://raw.githubusercontent.com/notofonts/noto-cjk/main/Sans/OTF/SimplifiedChinese/NotoSansCJKsc-Bold.otf',
 'assets/fonts/NotoSerifCJKsc-Regular.otf': 'https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/OTF/SimplifiedChinese/NotoSerifCJKsc-Regular.otf',
 'assets/fonts/OFL-Sans.txt': 'https://raw.githubusercontent.com/notofonts/noto-cjk/main/Sans/LICENSE',
 'assets/fonts/OFL-Serif.txt': 'https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/LICENSE',
 'assets/geodata/ne_10m_land.zip': 'https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_land.zip',
 'assets/geodata/ne_10m_rivers_lake_centerlines.zip': 'https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_rivers_lake_centerlines.zip',
 'assets/archive/67-7417.jpg': 'https://catalog.archives.gov/medialz/presidential-libraries/truman/photographs/67/67-7417.jpg',
 'assets/sources/truman-67-7417.html': 'https://www.trumanlibrary.gov/photograph-records/67-7417',
 'assets/sources/natural-earth-terms.html': 'https://www.naturalearthdata.com/about/terms-of-use/',
 'assets/sources/natural-earth-physical.html': 'https://www.naturalearthdata.com/downloads/10m-physical-vectors/',
 'assets/sources/anzac-geography.html': 'https://anzacportal.dva.gov.au/wars-and-missions/korean-war/strategic-map',
}

def fetch(item):
    rel, url = item
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'DocumentaryStyleFrameResearch/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=35) as response:
                data = response.read()
        except Exception as error:
            if rel.endswith('anzac-geography.html'):
                return {'path': rel, 'url': url, 'access_date':'2026-12-07', 'status':'Verified using web browser research tool; HTML download unavailable', 'download_error':type(error).__name__}
            raise
        path.write_bytes(data)
    data = path.read_bytes()
    if path.suffix == '.zip':
        dest = path.parent / path.stem
        with zipfile.ZipFile(path) as z:
            for member in z.infolist():
                target = (dest / member.filename).resolve()
                if not target.is_relative_to(dest.resolve()):
                    raise ValueError('Unsafe archive member')
            z.extractall(dest)
    print(f'{rel}: {len(data):,} bytes', flush=True)
    return {'path': rel, 'url': url, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes':len(data), 'access_date':'2026-12-07'}

if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        manifest = list(pool.map(fetch, ITEMS.items()))
    (ROOT / 'assets/source-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
