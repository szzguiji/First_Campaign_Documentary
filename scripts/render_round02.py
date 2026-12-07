"""Deterministic SVG/HTML rendering using the installed Chromium; no screen recording."""
from pathlib import Path
from io import BytesIO
import argparse,hashlib,json,os,subprocess
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'creative/style-frames/round-02'
P=OUT/'preview';P.mkdir(exist_ok=True)
parser=argparse.ArgumentParser();parser.add_argument('--static',action='store_true');parser.add_argument('--motion',nargs='*');parser.add_argument('--keys-only',action='store_true');parser.add_argument('--review',action='store_true');args=parser.parse_args()
browser=Path(os.environ.get('PROGRAMFILES',''))/'Google/Chrome/Application/chrome.exe'
if not browser.is_file():browser=Path(os.environ.get('PROGRAMFILES(X86)',''))/'Microsoft/Edge/Application/msedge.exe'
font=ImageFont.truetype(str(ROOT/'assets/fonts/NotoSansCJKsc-Regular.otf'),24)

def sheet(items,target,cols=2,cell=(960,540),heading=''):
    w,h=cell; pad=32; top=70 if heading else 20; rows=(len(items)+cols-1)//cols
    im=Image.new('RGB',(cols*(w+pad)+pad,top+rows*(h+60)+20),'#16201f');d=ImageDraw.Draw(im)
    if heading:d.text((pad,18),heading,font=font,fill='#e8e9df')
    for i,(file,label) in enumerate(items):
        x=pad+(i%cols)*(w+pad);y=top+(i//cols)*(h+60)
        im.paste(Image.open(file).convert('RGB').resize(cell,Image.Resampling.LANCZOS),(x,y));d.text((x,y+h+8),label,font=font,fill='#e8e9df')
    im.save(target)

with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path=str(browser),headless=True,args=['--allow-file-access-from-files','--disable-background-networking','--force-device-scale-factor=1'])
    page=br.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
    if args.static:
        ids=['SF01-A','SF01-B','SF02-A','SF02-B','map-system/SF02-A-regional','map-system/SF02-A-local']
        for id in ids:
            page.goto((OUT/f'{id}.svg').as_uri());page.evaluate('document.fonts.ready')
            path=P/f'{Path(id).name}.png';page.screenshot(path=str(path))
            im=Image.open(path).convert('RGB');assert im.size==(1920,1080);im.save(path);im.resize((480,270),Image.Resampling.LANCZOS).save(P/f'{Path(id).name}-thumb.png')
            print(f'Rendered {id}',flush=True)
        four=ids[:4]
        sheet([(P/f'{id}.png',id+' / R02') for id in four],P/'contact-sheet.png',heading='1950：战争并未结束 / 第二轮艺术优化')
        sheet([(P/f'{id}-thumb.png',id) for id in four],P/'thumbnail-check.png',cell=(480,270))
        pairs=[]
        for id in four:pairs += [(OUT.parent/'round-01/preview'/f'{id}.png',id+' / R01'),(P/f'{id}.png',id+' / R02')]
        sheet(pairs,P/'before-after.png',cell=(720,405),heading='左：第一轮 / 右：第二轮（原件保留）')
        sheet([(P/f'{id}.png',label) for id,label in [('SF02-A','全景 / 1.00×'),('SF02-A-regional','区域 / 1.85×'),('SF02-A-local','局部 / 3.20×')]],P/'map-levels.png',cols=3,cell=(640,360),heading='同一投影、等比镜头、屏幕字号稳定 / 不增加未经核实的局部细节')
    if args.motion is not None:
        ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
        concepts=args.motion or ['MC01','MC02','MC03'];fps=30;frames=240
        for id in concepts:
            page.goto((OUT/'motion'/f'{id}.html').as_uri()+'?render=1');page.wait_for_function('window.renderReady===true');page.evaluate('document.fonts.ready')
            errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            keyframes=[0,30,60,90,120,150,180,210,239];keydir=OUT/'motion/keyframes'/id;keydir.mkdir(parents=True,exist_ok=True)
            process=None
            if not args.keys_only:
                cmd=[ffmpeg,'-hide_banner','-loglevel','error','-y','-f','image2pipe','-vcodec','png','-framerate',str(fps),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(OUT/'motion'/f'{id}.mp4')]
                process=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.PIPE)
            for frame in (keyframes if args.keys_only else range(frames)):
                page.evaluate('(f)=>window.seekFrame(f)',frame)
                data=page.screenshot(type='png')
                if process:process.stdin.write(data)
                if frame in keyframes:(keydir/f'{frame:03}.png').write_bytes(data)
                if frame%60==0:print(f'{id} / frame {frame:03}/240',flush=True)
            if process:
                process.stdin.close();err=process.stderr.read().decode('utf-8',errors='replace');code=process.wait();assert code==0,err
                # Small animated preview is encoded from the delivered MP4, not independently timed.
                subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-i',str(OUT/'motion'/f'{id}.mp4'),'-vf','fps=10,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen=stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',str(OUT/'motion'/f'{id}.gif')],check=True)
                meta={'id':id,'fps':fps,'frames':frames,'duration':frames/fps,'resolution':[1920,1080],'audio':False,'render':'explicit seekFrame(frame), frame-driven SVG; no real-time capture','js_errors':errors}
                (OUT/'motion'/f'{id}-render.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
            assert not errors,errors
            sheet([(keydir/f'{f:03}.png',f'{id} / {f/30:.2f}s') for f in keyframes],OUT/'motion'/f'{id}-storyboard.png',cols=3,cell=(640,360),heading=id+' / 实际渲染关键帧')
            (OUT/'motion'/f'{id}-poster.png').write_bytes((keydir/'120.png').read_bytes())
    if args.review:
        page.set_viewport_size({'width':1600,'height':1080});page.goto((OUT/'index.html').as_uri());page.evaluate('document.fonts.ready')
        page.evaluate('Array.from(document.images).forEach(i=>i.loading="eager")')
        page.wait_for_function('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)')
        page.wait_for_function('Array.from(document.querySelectorAll("video")).every(v=>v.readyState>=2)')
        page.screenshot(path=str(P/'review-page.png'),full_page=True)
    br.close()

# A hard preservation gate catches accidental writes to any first-round artifact.
old=json.loads((OUT/'round-01-preservation.json').read_text())
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old.items()),'Round 01 was modified'
print('Round 01 preservation: all hashes unchanged.',flush=True)
