"""Check final artifacts, local links and offline SVG inputs; render the review page."""
from pathlib import Path
from html.parser import HTMLParser
import json, os, subprocess, tempfile, xml.etree.ElementTree as ET
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'creative/style-frames/round-01'
ns={'s':'http://www.w3.org/2000/svg'}
checks=[]
for id in ['SF01-A','SF01-B','SF02-A','SF02-B']:
    svg=ET.parse(OUT/f'{id}.svg').getroot()
    assert svg.attrib['viewBox']=='0 0 1920 1080'
    image=Image.open(OUT/'preview'/f'{id}.png')
    assert image.size==(1920,1080) and image.format=='PNG'
    assert Image.open(OUT/'preview'/f'{id}-thumb.png').size==(480,270)
    assert len(svg.findall('.//s:text',ns))>0
    for node in svg.findall('.//s:image',ns):
        href=node.attrib.get('{http://www.w3.org/1999/xlink}href','')
        assert href.startswith('data:'),href
    checks.append({'frame':id,'dimensions':'1920x1080','PNG_valid':True,'editable_text':True,'images_embedded':True})

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key in ('src','href'):self.links.append(value)
p=Links();p.feed((OUT/'index.html').read_text(encoding='utf-8'))
for link in p.links:
    assert not link.startswith(('http:','https:')),link
    assert (OUT/link).is_file(),link

browser=Path(os.environ['PROGRAMFILES'])/'Google/Chrome/Application/chrome.exe'
if not browser.is_file(): browser=Path(os.environ['PROGRAMFILES(X86)'])/'Microsoft/Edge/Application/msedge.exe'
with tempfile.TemporaryDirectory(prefix='style-review-') as profile:
    cmd=[str(browser),'--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1920,1600','--virtual-time-budget=1000',f'--user-data-dir={profile}',f'--screenshot={OUT / "preview/review-page.png"}',(OUT/'index.html').as_uri()]
    run=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=55)
    assert run.returncode==0,run.stderr
result={'frames':checks,'review_local_links_checked':len(p.links),'review_page_screenshot':'preview/review-page.png','runtime_network_required':False}
(OUT/'delivery-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=True,indent=2))
