"""Quality checks of encoded output, deterministic seeking and preserved originals."""
from pathlib import Path
import hashlib,json,os,subprocess
from html.parser import HTMLParser
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'creative/style-frames/round-02';M=OUT/'motion'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe();result={'videos':[],'determinism':[]}
browser=Path(os.environ['PROGRAMFILES'])/'Google/Chrome/Application/chrome.exe'
if not browser.is_file():browser=Path(os.environ['PROGRAMFILES(X86)'])/'Microsoft/Edge/Application/msedge.exe'
font=ImageFont.truetype(str(ROOT/'assets/fonts/NotoSansCJKsc-Regular.otf'),19)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path=str(browser),headless=True,args=['--allow-file-access-from-files','--disable-background-networking'])
    page=br.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
    for id in ['MC01','MC02','MC03']:
        # Decode every frame of the actual delivery to RGB; also make a temporal review sheet.
        stream=imageio_ffmpeg.read_frames(str(M/f'{id}.mp4'),pix_fmt='rgb24');meta=next(stream)
        assert meta['size']==(1920,1080),meta
        assert abs(meta['fps']-30)<.001 and abs(meta['duration']-8)<.01,meta
        contact=Image.new('RGB',(2064,1400),'#16201f');draw=ImageDraw.Draw(contact)
        draw.text((20,10),id+' / 从最终MP4解码 / 每0.267秒取一帧',font=font,fill='#ececdf')
        count=0;vis=0;hashes=set()
        for frame in stream:
            if count%8==0:
                im=Image.frombytes('RGB',(1920,1080),frame).resize((384,216),Image.Resampling.LANCZOS)
                x=20+(vis%5)*412;y=45+(vis//5)*225
                contact.paste(im,(x,y));vis+=1
            hashes.add(hashlib.sha256(frame).hexdigest());count+=1
        assert count==240,count
        assert len(hashes)>100,(id,'too few changing frames')
        contact.save(M/f'{id}-decoded-sequence.png')
        result['videos'].append({'id':id,'resolution':meta['size'],'fps':meta['fps'],'duration':meta['duration'],'decoded_frames':count,'distinct_decoded_frames':len(hashes),'full_decode_passed':True})
        # Seeking backwards must produce the identical pixels, not depend on playback history.
        page.goto((M/f'{id}.html').as_uri()+'?render=1');page.wait_for_function('window.renderReady===true')
        for frame in [0,60,120,180,239]:
            page.evaluate('(f)=>window.seekFrame(f)',frame);one=hashlib.sha256(page.screenshot()).hexdigest()
            page.evaluate('window.seekFrame(239);window.seekFrame(20);window.seekFrame(177)')
            page.evaluate('(f)=>window.seekFrame(f)',frame);two=hashlib.sha256(page.screenshot()).hexdigest()
            assert one==two,(id,frame,'history-dependent state')
        result['determinism'].append({'id':id,'reverse_seek_pixel_identity':True,'checked_frames':[0,60,120,180,239]})
        print(id+': 240 frames decoded; 8 seconds; deterministic seeking passed.',flush=True)
    if (OUT/'index.html').exists():
        page.goto((OUT/'index.html').as_uri())
        page.wait_for_function('Array.from(document.querySelectorAll("video")).every(v=>v.readyState>=1)')
        video_info=page.evaluate('''async()=>{
            let out=[];
            for(const v of document.querySelectorAll('video')){
                v.muted=true;await v.play();
                await new Promise(resolve=>setTimeout(resolve,350));
                out.push({duration:v.duration,width:v.videoWidth,height:v.videoHeight,advanced:v.currentTime>0});
                v.pause();v.currentTime=0;
            }
            return out;
        }''')
        assert len(video_info)==3 and all(v['advanced'] and v['duration']==8 for v in video_info),video_info
        result['native_review_video_playback']=video_info
    br.close()

original=json.loads((OUT/'round-01-preservation.json').read_text())
for path,digest in original.items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
result['round_01_files_unchanged']=len(original)
for id in ['SF01-A','SF01-B','SF02-A','SF02-B']:
    assert Image.open(OUT/'preview'/f'{id}.png').size==(1920,1080)
    assert Image.open(OUT/'preview'/f'{id}-thumb.png').size==(480,270)
result['static_dimensions_passed']=True

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key in ('src','href','poster') and not value.startswith('#'):self.links.append(value)
if (OUT/'index.html').exists():
    p=Links();p.feed((OUT/'index.html').read_text(encoding='utf-8'))
    for link in p.links:
        assert not link.startswith(('http:','https:')),link
        assert (OUT/link).is_file(),link
    result['offline_review_links_passed']=len(p.links)
result['ffmpeg_version']=subprocess.run([ffmpeg,'-version'],capture_output=True,text=True,encoding='utf-8').stdout.splitlines()[0]
(OUT/'QUALITY_CHECK.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Preservation, dimensions and offline links passed.',flush=True)
