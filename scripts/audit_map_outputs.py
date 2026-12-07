"""Additional TASK_MAP_001 evidence: exact SVG geometry, decoded stills and GIFs."""
from pathlib import Path
import hashlib,json,xml.etree.ElementTree as ET
from PIL import Image
from html.parser import HTMLParser
import imageio_ffmpeg
import round02_common as c

OUT=c.OUT; ROOT=c.ROOT; A=OUT/'audit'; A.mkdir(exist_ok=True)
result={'static_geometry':[], 'gif':[], 'decoded_stills':[]}
base=c.SCALE
lod=json.loads((OUT/'map-system/LOD.json').read_text(encoding='utf-8'))
for level in ['overview','regional','local','atlas']:
    if level=='atlas':
        c.SCALE=base; origin=(1050,518); file=OUT/'SF02-B.svg'
    else:
        spec=lod['levels'][level]; c.SCALE=base*spec['zoom']
        x,y=c.transform.transform(*spec['center']); origin=(spec['origin'][0]-x*c.SCALE,spec['origin'][1]+y*c.SCALE)
        file=OUT/('SF02-A.svg' if level=='overview' else f'map-system/SF02-A-{level}.svg')
    tree=ET.fromstring(file.read_text(encoding='utf-8'))
    paths=tree.findall('.//{http://www.w3.org/2000/svg}path')
    for feature,parts in [('River',c.RIVERS),('Lake Centerline',c.LAKE_CENTERLINES)]:
        for part in parts:
            found=[p for p in paths if p.get('d')==c.path(part,origin)]
            assert len(found)==1,(file,feature)
            assert found[0].get('stroke-dasharray','')==('7 6' if feature=='Lake Centerline' else '')
    rx,ry=c.project(*c.RIVER_LABEL_ANCHOR,origin)
    label=tree.find('.//{http://www.w3.org/2000/svg}g[@id="river-label"]')
    assert label[0].get('d').startswith(f'M{rx},{ry} L')
    result['static_geometry'].append({'level':level,'all_source_parts_exact':True,'solid_dashed_correct':True,'label_on_River_vertex':True})
c.SCALE=base

for id,frame_index in [('MC01',90),('MC02',120),('MC03',210)]:
    gif=Image.open(OUT/'motion'/f'{id}.gif'); duration=0
    for i in range(gif.n_frames):
        gif.seek(i);gif.load();duration+=gif.info.get('duration',0)
    assert gif.size==(640,360) and gif.n_frames==80 and duration==8000
    result['gif'].append({'id':id,'decoded_frames':gif.n_frames,'milliseconds':duration,'size':gif.size})
    frames=imageio_ffmpeg.read_frames(str(OUT/'motion'/f'{id}.mp4'),pix_fmt='rgb24');next(frames)
    for i,data in enumerate(frames):
        if i==frame_index:
            im=Image.frombytes('RGB',(1920,1080),data)
            im.save(A/f'{id}-decoded-{i:03}.png')
            im.resize((480,270),Image.Resampling.LANCZOS).save(A/f'{id}-decoded-{i:03}-thumb.png')
            break
    frames.close()
    result['decoded_stills'].append({'id':id,'frame':frame_index,'full_size':[1920,1080],'thumbnail':[480,270]})

original=json.loads((OUT/'round-01-preservation.json').read_text())
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in original.items())
result['round_01_hashes_unchanged']=len(original)
result['source_hashes']={str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'assets/geodata/ne_10m_rivers_lake_centerlines').glob('*')) if p.is_file()}
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key in ('src','href','poster') and not value.startswith(('#','data:')):self.links.append(value)
result['offline_pages']={}
for page in [OUT/'index.html',*(OUT/'motion').glob('MC*.html')]:
    links=Links();links.feed(page.read_text(encoding='utf-8'))
    for link in links.links:
        assert not link.startswith(('http:','https:')),link
        assert (page.parent/link).is_file(),(page,link)
    result['offline_pages'][str(page.relative_to(OUT)).replace('\\','/')]=len(links.links)
quality=OUT/'QUALITY_CHECK.json'
q=json.loads(quality.read_text(encoding='utf-8'))
q['offline_review_links_passed']=result['offline_pages']['index.html']
q['offline_source_pages']=result['offline_pages']
quality.write_text(json.dumps(q,ensure_ascii=False,indent=2),encoding='utf-8')
(A/'MAP_OUTPUT_CHECK.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Exact static geometry, River label anchors, 240 GIF frames and 28 preservation hashes passed.')
