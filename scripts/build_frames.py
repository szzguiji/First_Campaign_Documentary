"""Rebuild four independent, editable SVG style frames from local verified inputs."""
from pathlib import Path
from io import BytesIO
import base64, html, json, math, re
import shapefile
from pyproj import Transformer, Geod
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'creative/style-frames/round-01'
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'preview').mkdir(exist_ok=True)
FONTS = {'sans': ('NotoSansCJKsc-Regular.otf','Frame Sans',400), 'bold':('NotoSansCJKsc-Bold.otf','Frame Bold',700), 'serif':('NotoSerifCJKsc-Regular.otf','Frame Serif',400)}
INK='#252e2b'; PAPER='#f1eee5'; RED='#ab4c38'
texts=[]

def txt(x,y,text,size=32,fill=INK,font='sans',spacing=0,anchor='start',extra=''):
    texts.append((font,text))
    family=FONTS[font][1]
    return f'<text x="{x}" y="{y}" font-family="{family}" font-weight="{FONTS[font][2]}" font-size="{size}" letter-spacing="{spacing}" fill="{fill}" text-anchor="{anchor}" {extra}>{html.escape(text)}</text>'

def line(x1,y1,x2,y2,stroke=INK,width=1,extra=''):
    return f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{stroke}" stroke-width="{width}" {extra}/>'

def rect(x,y,w,h,fill,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'

def group(name,content,extra=''):
    return f'<g id="{name}" {extra}>{content}</g>'

def save(id,title,body,defs=''):
    css=[]
    font_report={}
    for key,(file,family,weight) in FONTS.items():
        content=''.join(t for f,t in texts if f==key)
        if not content: continue
        font=TTFont(ROOT/'assets/fonts'/file)
        missing=sorted(set(ord(c) for c in content)-set(font.getBestCmap()))
        assert not missing, (id,key,missing)
        opt=subset.Options(); opt.flavor='woff2'; opt.recalc_timestamp=False
        sub=subset.Subsetter(options=opt); sub.populate(text=content); sub.subset(font)
        # Rename subset families to avoid confusing them with the full source fonts.
        for record in font['name'].names:
            if record.nameID in (1,4,6):
                record.string=(family.replace(' ','') if record.nameID==6 else family).encode(record.getEncoding())
        font.flavor='woff2'; mem=BytesIO(); font.save(mem)
        b64=base64.b64encode(mem.getvalue()).decode()
        css.append(f'@font-face{{font-family:"{family}";font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format("woff2");}}')
        font_report[key]={'glyph_coverage':'all used characters present','embedded_bytes':len(mem.getvalue())}
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080" viewBox="0 0 1920 1080" role="img" aria-labelledby="title desc">
<title id="title">{id} · {title}</title><desc id="desc">TASK_CREATIVE_001，第一轮静态风格帧。可编辑文字与独立图层；本文件嵌入字体及所需图片。来源及地理限制见 ASSET_SOURCES.md。</desc>
<metadata>Original graphic design; fonts SIL OFL 1.1 (licenses in assets/fonts); geographic data Natural Earth public domain; archival photograph U.S. Army / Truman Library 67-7417 public domain. This is a contemporary design, not an original historical document.</metadata>
<defs><style>{''.join(css)}</style>{defs}</defs>{body}</svg>'''
    (OUT/f'{id}.svg').write_text(svg,encoding='utf-8')
    texts.clear()
    return font_report

# WGS84 Lambert conformal conic, shared by the two map alternatives.
PROJ='+proj=lcc +lat_1=33 +lat_2=45 +lat_0=38 +lon_0=127.5 +datum=WGS84 +units=m +no_defs'
transform=Transformer.from_crs('EPSG:4326',PROJ,always_xy=True)
SCALE=.00068

def project(lon,lat,origin):
    x,y=transform.transform(lon,lat)
    return origin[0]+x*SCALE, origin[1]-y*SCALE

def path(points,origin,close=False):
    p=[project(x,y,origin) for x,y in points]
    return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in p)+(' Z' if close else '')

def clip_poly(points):
    # Crop far beyond the visible frame, preserving the true shoreline inside it.
    for axis,bound,sign in [(0,100,1),(0,155,-1),(1,22,1),(1,55,-1)]:
        out=[]
        if not points: break
        prev=points[-1]; pin=sign*(prev[axis]-bound)>=0
        for cur in points:
            cin=sign*(cur[axis]-bound)>=0
            if cin != pin:
                t=(bound-prev[axis])/(cur[axis]-prev[axis])
                q=[prev[0]+t*(cur[0]-prev[0]),prev[1]+t*(cur[1]-prev[1])]; q[axis]=bound
                out.append(q)
            if cin: out.append(cur)
            prev,pin=cur,cin
        points=out
    return points

LAND=[]
for shape in shapefile.Reader(str(ROOT/'assets/geodata/ne_10m_land/ne_10m_land')).iterShapes():
    starts=list(shape.parts)+[len(shape.points)]
    for i in range(len(starts)-1):
        pts=shape.points[starts[i]:starts[i+1]]
        if max(p[0] for p in pts)<100 or min(p[0] for p in pts)>155 or max(p[1] for p in pts)<22 or min(p[1] for p in pts)>55: continue
        pts=clip_poly(pts)
        if len(pts)>2: LAND.append(pts)

RIVERS=[]
river_meta=[]
for sr in shapefile.Reader(str(ROOT/'assets/geodata/ne_10m_rivers_lake_centerlines/ne_10m_rivers_lake_centerlines')).iterShapeRecords():
    if sr.record.as_dict().get('name')=='Yalu':
        starts=list(sr.shape.parts)+[len(sr.shape.points)]
        for i in range(len(starts)-1): RIVERS.append(sr.shape.points[starts[i]:starts[i+1]])
        river_meta.append({'name':'Yalu','points':len(sr.shape.points),'bbox':list(sr.shape.bbox)})

def land(origin,fill,stroke,width=1):
    d=' '.join(path(p,origin,True) for p in LAND)
    return f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'

def river(origin,color,width):
    return ''.join(f'<path d="{path(p,origin)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>' for p in RIVERS)

def parallel(lat,origin,color,width=1,dash=''):
    points=[(100+i*.1,lat) for i in range(551)]
    return f'<path d="{path(points,origin)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>'

def grid(origin,color):
    s=''
    for lon in range(118,139,2):
        s+=f'<path d="{path([(lon,29+i*.1) for i in range(181)],origin)}" fill="none" stroke="{color}" stroke-width=".8"/>'
    for lat in range(30,47,2):
        if lat!=38:s+=parallel(lat,origin,color,.8)
    return s

def place(origin,lon,lat,label,dx,dy,color,halo,roman=None):
    x,y=project(lon,lat,origin); tx,ty=x+dx,y+dy
    s=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.8" fill="{color}" stroke="{halo}" stroke-width="2"/>'
    if abs(dx)>30 or abs(dy)>30:
        s+=f'<path d="M{x:.2f},{y:.2f} L{tx-8:.2f},{ty-10:.2f}" stroke="{color}" stroke-width="1.3" fill="none"/>'
    s+=txt(tx,ty,label,30,color,extra=f'paint-order="stroke" stroke="{halo}" stroke-width="6" stroke-linejoin="round"')
    if roman:s+=txt(tx,ty+24,roman,17,color,spacing=1,extra=f'paint-order="stroke" stroke="{halo}" stroke-width="4"')
    return s

def scale_bar(x,y,color):
    # Exact WGS84 200 km geodesic at 38N, projected with the same LCC transform.
    g=Geod(ellps='WGS84'); lon2,lat2,_=g.fwd(127.5,38,90,200000)
    a=transform.transform(127.5,38); b=transform.transform(lon2,lat2)
    length=math.dist(a,b)*SCALE
    return line(x,y,x+length,y,color,3)+line(x,y-7,x,y+7,color,2)+line(x+length/2,y-5,x+length/2,y+5,color,2)+line(x+length,y-7,x+length,y+7,color,2)+txt(x,y+32,'0',20,color)+txt(x+length/2,y+32,'100',20,color,anchor='middle')+txt(x+length,y+32,'200 km',20,color,anchor='middle')

def north(x,y,color,origin):
    inverse=Transformer.from_crs(PROJ,'EPSG:4326',always_xy=True)
    lon,lat=inverse.transform((x-origin[0])/SCALE,(origin[1]-y)/SCALE)
    nx,ny=project(lon,lat+.01,origin)
    angle=math.degrees(math.atan2(nx-x,y-ny))
    content=txt(x,y-48,'N',22,color,anchor='middle')+f'<path d="M{x},{y-34} L{x-8},{y-9} L{x},{y-15} L{x+8},{y-9} Z" fill="{color}"/>'+line(x,y-15,x,y+10,color,1.5)
    return f'<g transform="rotate({angle:.3f} {x} {y})">{content}</g>'

report={}
# SF01-A: a displaced typographic year and an open-ended red rule.
b=rect(0,0,1920,1080,PAPER)
b+=group('opening-kicker',txt(100,108,'抗美援朝第一次战役',29,INK,spacing=5)+txt(1818,108,'1950 · 秋',26,INK,anchor='end'))
b+=line(100,142,1818,142,'#bdbbae',1)
year=txt(68,657,'1950',650,INK,'bold',-33)
b+=group('year-upper',year,'clip-path="url(#upper)"')
b+=group('year-lower-displaced',year,'clip-path="url(#lower)" transform="translate(34 0)"')
b+=group('unfinished-rule','<path d="M0,458 H1536 V1080" fill="none" stroke="#ab4c38" stroke-width="8"/>')
b+=group('main-title',txt(100,803,'战争并未结束',106,INK,'bold',2)+txt(105,868,'一个年份，通向新的历史转折。',32,'#61665e',spacing=2))
b+=group('right-annotation',txt(1600,580,'未完',62,RED,'serif')+txt(1604,633,'的年份',34,INK,'serif')+line(1604,683,1818,683,'#bbb9ad')+txt(1604,727,'AN UNFINISHED',17,INK,spacing=1.3)+txt(1604,754,'YEAR',17,INK,spacing=1.3))
b+=group('concept-note',txt(100,1002,'抽象线条：历史转折的视觉隐喻',22,'#73776f')+txt(1818,1002,'1950',22,INK,anchor='end'))
report['SF01-A']=save('SF01-A','未完的年份 · 现代主义片头',b,'<clipPath id="upper"><rect width="1920" height="448"/></clipPath><clipPath id="lower"><rect y="468" width="1920" height="612"/></clipPath>')

# SF01-B: archival witness; photo occupies the right, the title emerges from darkness.
photo=base64.b64encode((ROOT/'assets/archive/67-7417.jpg').read_bytes()).decode()
b=rect(0,0,1920,1080,'#141b19')
b+=group('archival-photograph',f'<image x="652" y="64" width="1268" height="984.285" xlink:href="data:image/jpeg;base64,{photo}" preserveAspectRatio="xMidYMid meet"/>')
b+=group('cinematic-light',rect(0,0,1920,1080,'url(#photo-shade)')+rect(0,0,1920,1080,'url(#lower-shade)'))
b+=group('film-title',txt(108,218,'1950',126,'#dedbcb','serif',9)+line(112,273,193,273,'#b07759',3)+txt(101,430,'战争',110,'#f1eee4','serif',8)+txt(101,573,'并未结束',110,'#f1eee4','serif',8)+txt(110,665,'抗美援朝第一次战役',32,'#d1d3c7',spacing=5))
b+=group('archive-context',txt(113,824,'在宏大的纪年之外',27,'#c0c5ba','serif',3)+txt(113,867,'是仍在路上的人。',27,'#c0c5ba','serif',3))
b+=group('archive-credit',line(112,933,1808,933,'#63716a',1)+txt(112,982,'1950.08.12  /  撤离中的朝鲜平民',23,'#c7cbc0')+txt(1808,982,'U.S. Army · Truman Library · 67-7417',22,'#c7cbc0',anchor='end')+txt(112,1022,'战争背景档案；非第一次战役现场',22,'#aeb7ac'))
report['SF01-B']=save('SF01-B','仍在路上的人 · 电影化档案片头',b,'<linearGradient id="photo-shade"><stop offset="0" stop-color="#141b19"/><stop offset=".31" stop-color="#141b19"/><stop offset=".49" stop-color="#141b19" stop-opacity=".72"/><stop offset=".68" stop-color="#141b19" stop-opacity=".08"/><stop offset="1" stop-color="#141b19" stop-opacity=".05"/></linearGradient><linearGradient id="lower-shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141b19" stop-opacity=".05"/><stop offset=".68" stop-color="#141b19" stop-opacity="0"/><stop offset=".9" stop-color="#141b19" stop-opacity=".9"/><stop offset="1" stop-color="#141b19"/></linearGradient>')

# SF02-A: modern editorial atlas; immense sea, a single highlighted river and parallel.
o=(1080,475); OCEAN='#203b42'; LANDCOLOR='#d8dcce'; SILVER='#c8d5cd'; BLUE='#457887'
b=rect(0,0,1920,1080,OCEAN)
b+=group('physical-map',land(o,LANDCOLOR,'#b9c6b7',1)+group('quiet-grid',grid(o,'#49616a'),'clip-path="url(#grid-field)"'), 'clip-path="url(#map-field)"')
b+=group('yalu-watercourse',river(o,BLUE,4))
b+=group('historical-reference',parallel(38,o,'#cd8067',2.5,'12 8'),'clip-path="url(#map-field)"')
b+=group('map-title',txt(98,108,'1950  /  秋',27,INK,spacing=4)+txt(92,213,'朝鲜半岛',76,INK,'bold',2)+txt(98,278,'大陆与海洋之间',35,INK,'sans',4)+line(100,323,211,323,RED,4))
b+=group('geographic-labels',txt(687,111,'中国东北',36,INK,'sans',5)+txt(1100,686,'朝鲜半岛',27,INK,'sans',4,extra='transform="rotate(-82 1100 686)"')+txt(676,641,'黄 海',38,SILVER,'serif',6)+txt(1404,390,'日本海',36,SILVER,'serif',4)+txt(1407,428,'（东海）',24,SILVER)+txt(1646,596,'日本',31,INK,'sans',5,extra=f'paint-order="stroke" stroke="{LANDCOLOR}" stroke-width="5"'))
yx,yy=project(126.15,41.05,o)
b+=group('river-label',line(yx,yy,929,190,BLUE,1.5)+txt(822,170,'鸭绿江',32,INK)+txt(823,198,'YALU RIVER',17,BLUE,spacing=1.5))
b+=group('verified-places',place(o,125.75,39.0,'平壤',22,6,INK,LANDCOLOR)+place(o,126.9667,37.5667,'汉城',22,24,INK,LANDCOLOR))
b+=group('parallel-note',txt(98,574,'38° N',78,RED,'serif')+txt(102,628,'三八线',31,INK)+txt(102,675,'历史分界参考',26,INK)+txt(102,715,'非现代军事分界线',26,INK))
b+=group('orientation',north(1640,154,SILVER,o)+scale_bar(104,815,INK))
b+=group('source-band',rect(0,932,1920,148,OCEAN)+line(100,951,1818,951,'#5a7176',1)+txt(100,995,'现代底图绘制的历史地理示意',25,'#d4ded6')+txt(1818,995,'Natural Earth · 1:10m · Lambert 等角圆锥投影',22,SILVER,anchor='end')+txt(100,1035,'现代海岸线与水系参照；不表示1950年控制范围。',22,'#afc3bc'))
report['SF02-A']=save('SF02-A','大陆与海洋之间 · 现代主义地图',b,'<clipPath id="map-field"><rect width="1920" height="932"/></clipPath><clipPath id="grid-field"><rect x="550" width="1370" height="932"/></clipPath>')

# SF02-B: a newly drawn atlas plate; measuring frame, marginal notes and fine engraving.
o=(1040,510); SEA='#eae4d4'; L='#f5efdf'; MUTED='#696d61'; WATER='#527b81'
b=rect(0,0,1920,1080,'#cec9b9')+rect(48,42,1824,996,'#efe9d9')
b+=group('paper-fibres', '<path d="M58,51 H1860 M60,1028 H1860 M58,52 V1026 M1861,54 V1025" fill="none" stroke="#f9f5e9" stroke-width="2"/>')
b+=group('marginal-title',txt(106,119,'历史地理',28,INK,'serif',5)+line(108,145,364,145,'#9b9a88')+txt(99,272,'朝鲜',83,INK,'serif',9)+txt(99,382,'半岛',83,INK,'serif',9)+txt(109,445,'1950 年秋',32,RED,'serif',3)+txt(109,501,'KOREAN',20,MUTED,spacing=3)+txt(109,533,'PENINSULA',20,MUTED,spacing=3))
b+=group('atlas-map',rect(440,132,1334,726,SEA)+land(o,L,'#727c6e',1.35)+grid(o,'#b8b7a7')+parallel(38,o,RED,1.8,'10 7')+river(o,WATER,3),'clip-path="url(#plate)"')
b+=group('map-neatline',rect(430,122,1354,746,'none','stroke="#747b6b" stroke-width="1"')+rect(440,132,1334,726,'none','stroke="#747b6b" stroke-width="1.6"'))
for x in range(440,1775,16):
    b+=line(x,122,x,132,'#7e8374',1)+line(x,858,x,868,'#7e8374',1)
for y in range(132,859,16):
    b+=line(430,y,440,y,'#7e8374',1)+line(1774,y,1784,y,'#7e8374',1)
b+=group('atlas-place-labels',txt(748,203,'中国东北',33,INK,'serif',5)+txt(1070,675,'朝鲜半岛',27,INK,'serif',4,extra='transform="rotate(-82 1070 675)"')+txt(696,690,'黄 海',35,MUTED,'serif',6)+txt(1431,400,'日本海',34,MUTED,'serif',4)+txt(1435,440,'（东海）',24,MUTED)+txt(1503,780,'日本',30,INK,'serif',5)+place(o,125.75,39,'平壤',-117,10,INK,L,'PYONGYANG')+place(o,126.9667,37.5667,'汉城',-110,38,INK,L,'SEOUL'))
yx,yy=project(126.15,41.05,o)
b+=group('river-annotation',line(yx,yy,856,245,WATER,1.2)+txt(756,264,'鸭绿江',30,WATER,'serif'))
b+=group('parallel-annotation',txt(1466,558,'38° N',29,RED,'serif')+txt(1466,596,'三八线',27,RED,'serif'))
b+=group('plate-notes',line(108,611,359,611,'#a3a38e')+txt(108,658,'图面说明',26,INK,'serif',3)+line(109,702,159,702,WATER,3)+txt(180,712,'鸭绿江',25,INK)+line(109,751,159,751,RED,1.8,'stroke-dasharray="10 7"')+txt(180,761,'北纬38度',25,INK)+txt(108,820,'历史分界参考',23,MUTED)+txt(108,854,'非现代军事分界线',23,MUTED))
b+=group('map-furniture',north(1700,222,MUTED,o)+scale_bar(1490,290,MUTED))
# Longitude margin labels above are replaced below with precisely projected border intersections.
b=re.sub(r'<text[^>]*>12[28]° E</text>|<text[^>]*>134° E</text>','',b)
for lon in (120,124,128,132,136):
    lo,hi=29.,47.
    for _ in range(45):
        mid=(lo+hi)/2
        if project(lon,mid,o)[1]>132:lo=mid
        else:hi=mid
    x,_=project(lon,(lo+hi)/2,o)
    if 462<x<1750:b+=txt(round(x,1),110,f'{lon}° E',18,MUTED,anchor='middle')
for lat in (34,36,40,42):
    lo,hi=100.,130.
    for _ in range(45):
        mid=(lo+hi)/2
        if project(mid,lat,o)[0]<440:lo=mid
        else:hi=mid
    _,y=project((lo+hi)/2,lat,o)
    if 150<y<840:b+=txt(419,round(y+6,1),f'{lat}°',18,MUTED,anchor='end')
b+=group('honesty-and-colophon',line(108,910,1807,910,'#a09f8e')+txt(108,958,'现代底图绘制的历史地理示意',26,INK,'serif',1)+txt(108,1000,'现代海岸线与水系参照；非1950年原始地图。',22,MUTED)+txt(1805,957,'Natural Earth  /  1:10m',22,MUTED,anchor='end')+txt(1805,1000,'Lambert 等角圆锥投影 · 当代制图',22,MUTED,anchor='end'))
report['SF02-B']=save('SF02-B','阅读一张图册 · 档案美学地图',b,'<clipPath id="plate"><rect x="440" y="132" width="1334" height="726"/></clipPath>')

manifest={'canvas':[1920,1080],'projection':PROJ,'shared_map_scale_pixels_per_metre':SCALE,'origins':{'SF02-A':[1080,475],'SF02-B':[1040,510]},'geographic_layers':['modern land/coastline','modern Yalu hydrography','computed 38N parallel'],'places':[{'label':'平壤','lon':125.75,'lat':39.0},{'label':'汉城','lon':126.9667,'lat':37.5667}],'river_records':river_meta,'fonts':report}
(OUT/'build-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('Built: '+', '.join(report))
