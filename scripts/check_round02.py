"""Quality checks of encoded output, deterministic seeking and preserved originals."""
from pathlib import Path
import hashlib,json,os,subprocess,xml.etree.ElementTree as ET
import round02_common as c
from html.parser import HTMLParser
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'creative/style-frames/round-02';M=OUT/'motion'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe();result={'videos':[],'determinism':[]}
chain=c.stitch_paths(c.RIVERS+c.LAKE_CENTERLINES)
assert len(chain)==306
assert len(set(chain))==306
assert set(chain)==set(p for part in c.RIVERS+c.LAKE_CENTERLINES for p in part)
assert c.RIVER_LABEL_ANCHOR in c.RIVERS[0]
assert all(c.RIVER_LABEL_ANCHOR not in part for part in c.LAKE_CENTERLINES)
result['hydrography']={'river_feature_parts':list(map(len,c.RIVERS)), 'lake_centerline_feature_parts':list(map(len,c.LAKE_CENTERLINES)), 'stitched_path_vertices':len(chain), 'exact_source_vertex_union':True, 'join_tolerance_degrees':0, 'parts':[{'featurecla':feature,'vertices':len(part),'start':part[0],'end':part[-1]} for feature,parts in [('River',c.RIVERS),('Lake Centerline',c.LAKE_CENTERLINES)] for part in parts], 'label_anchor':c.RIVER_LABEL_ANCHOR}
geometry=json.loads((M/'geometry.js').read_text().removeprefix('window.GEOMETRY=').removesuffix(';'))
assert geometry['river']==[list(c.project(*p,(1080,570))) for p in chain]
for file in [OUT/'map-system/LOD.json',OUT/'build-manifest.json',M/'spec.json']:
    assert json.loads(file.read_text(encoding='utf-8'))['hydrography']['stitched_path_vertices']==306
for file in [OUT/'SF02-A.svg',OUT/'SF02-B.svg',OUT/'map-system/SF02-A-regional.svg',OUT/'map-system/SF02-A-local.svg']:
    tree=ET.fromstring(file.read_text(encoding='utf-8'))
    labels=''.join(tree.itertext())
    assert '东海' not in labels and '湖泊中心线' in labels
    if file.name in ['SF02-A.svg','SF02-B.svg']:assert '日本海' in labels
result['static_hydrography_labels_passed']=True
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
        probe=subprocess.run([ffmpeg,'-hide_banner','-i',str(M/f'{id}.mp4'),'-map','0:a?','-f','null','-'],capture_output=True,text=True,encoding='utf-8')
        assert 'Audio:' not in probe.stderr,probe.stderr
        strict=subprocess.run([ffmpeg,'-v','error','-xerror','-i',str(M/f'{id}.mp4'),'-f','null','-'],capture_output=True,text=True,encoding='utf-8')
        assert strict.returncode==0 and not strict.stderr,strict.stderr
        result['videos'].append({'id':id,'resolution':meta['size'],'fps':meta['fps'],'duration':meta['duration'],'decoded_frames':count,'distinct_decoded_frames':len(hashes),'full_decode_passed':True,'strict_decode_passed':True,'audio_tracks':0})
        # Seeking backwards must produce the identical pixels, not depend on playback history.
        page.goto((M/f'{id}.html').as_uri()+'?render=1');page.wait_for_function('window.renderReady===true')
        forward=[]
        for frame in range(240):
            page.evaluate('(f)=>window.seekFrame(f)',frame)
            forward.append(hashlib.sha256(page.screenshot()).hexdigest())
            # Inspect actual DOM state at every frame, including reveal/fade boundaries.
            page.evaluate('''()=>{
                const need=(v,m)=>{if(!v)throw Error(m)};
                const dash=id=>document.getElementById(id).getAttribute('stroke-dasharray');
                if(CONCEPT==='MC01'){
                    let a=+document.getElementById('hero-lake-centerline-0').getAttribute('opacity');
                    need(dash('hero-lake-centerline-0')==='7 6','lake dash');
                    if(a>.001){need(document.getElementById('hero-line').getAttribute('d')===GEOMETRY.river_parts.map(path).join(' '),'real River geometry');need(+document.getElementById('map-window').getAttribute('opacity')>0,'geography leaked');}
                    if(currentRenderedFrame>=129)need(a===0,'lake persists in abstract stage');
                }else{
                    let prefix=CONCEPT==='MC02'?'map':'context';
                    need(dash(prefix+'-lake-centerline-0')==='7 6','lake dash');
                    for(let i=0;i<2;i++)need(dash(prefix+'-river-'+i)==='','River not solid');
                    if(CONCEPT==='MC03')need(document.getElementById('context-river').getAttribute('d')===path(GEOMETRY.river),'incomplete reveal path');
                }
            }''')
            if frame%60==0:print(f'{id}: forward seek {frame}/240',flush=True)
        for frame in reversed(range(240)):
            page.evaluate('(f)=>window.seekFrame(f)',frame)
            assert forward[frame]==hashlib.sha256(page.screenshot()).hexdigest(),(id,frame,'history-dependent state')
            if frame%60==0:print(f'{id}: reverse seek {frame}/240',flush=True)
        (OUT/'audit'/f'{id}-seek-sha256.json').write_text(json.dumps(forward,indent=2),encoding='utf-8')
        result['determinism'].append({'id':id,'reverse_seek_pixel_identity':True,'checked_frames':list(range(240)),'hydrography_dom_frames_checked':240})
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
for id in ['SF01-A','SF01-B','SF02-A','SF02-B','SF02-A-regional','SF02-A-local']:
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
