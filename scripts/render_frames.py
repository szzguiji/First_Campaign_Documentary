"""Render local SVGs with a local Chromium executable. No external page is loaded."""
from pathlib import Path
import argparse, json, os, shutil, subprocess, tempfile, time
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'creative/style-frames/round-01'
parser=argparse.ArgumentParser();parser.add_argument('--browser');args=parser.parse_args()
candidates=[args.browser,shutil.which('chrome'),shutil.which('chromium'),str(Path(os.environ.get('PROGRAMFILES',''))/'Google/Chrome/Application/chrome.exe'),str(Path(os.environ.get('PROGRAMFILES(X86)',''))/'Microsoft/Edge/Application/msedge.exe')]
browser=next((c for c in candidates if c and Path(c).is_file()),None)
if not browser: raise SystemExit('Pass --browser with the path to a Chromium browser.')
log=[]
for id in ['SF01-A','SF01-B','SF02-A','SF02-B']:
    output=OUT/'preview'/f'{id}.png'
    with tempfile.TemporaryDirectory(prefix='style-frame-') as profile:
        command=[browser,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--hide-scrollbars','--allow-file-access-from-files','--force-device-scale-factor=1','--window-size=1920,1080','--virtual-time-budget=1500',f'--user-data-dir={profile}',f'--screenshot={output}',(OUT/f'{id}.svg').as_uri()]
        run=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=55)
        if run.returncode: raise RuntimeError(run.stderr[-3000:])
        for _ in range(20):
            if output.exists(): break
            time.sleep(.1)
        im=Image.open(output).convert('RGB'); assert im.size==(1920,1080),im.size
        im.save(output)
        im.resize((480,270),Image.Resampling.LANCZOS).save(OUT/'preview'/f'{id}-thumb.png')
        print(f'{id}: rendered 1920 x 1080',flush=True)
        log.append({'id':id,'size':list(im.size),'rendered':True})

font=ImageFont.truetype(str(ROOT/'assets/fonts/NotoSansCJKsc-Regular.otf'),23)
sheet=Image.new('RGB',(2040,1300),'#161e1e'); d=ImageDraw.Draw(sheet)
d.text((42,25),'1950：战争并未结束  /  第一轮风格帧',font=font,fill='#eeece4')
names=['SF01-A  未完的年份','SF01-B  仍在路上的人','SF02-A  大陆与海洋之间','SF02-B  阅读一张图册']
for i,id in enumerate(['SF01-A','SF01-B','SF02-A','SF02-B']):
    x=40+(i%2)*1000;y=80+(i//2)*604
    im=Image.open(OUT/'preview'/f'{id}.png').resize((960,540),Image.Resampling.LANCZOS)
    sheet.paste(im,(x,y));d.text((x,y+551),names[i],font=font,fill='#e8e8dc')
sheet.save(OUT/'preview/contact-sheet.png')
thumb=Image.new('RGB',(1000,620),'#161e1e')
for i,id in enumerate(['SF01-A','SF01-B','SF02-A','SF02-B']):
    thumb.paste(Image.open(OUT/'preview'/f'{id}-thumb.png'),(10+(i%2)*500,10+(i//2)*310))
    ImageDraw.Draw(thumb).text((10+(i%2)*500,282+(i//2)*310),id,font=font,fill='#eeece4')
thumb.save(OUT/'preview/thumbnail-check.png')
(OUT/'render-log.json').write_text(json.dumps({'renderer':'Chromium headless, local SVG with embedded WOFF2 fonts','frames':log},indent=2),encoding='utf-8')
