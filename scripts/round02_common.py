"""Rebuild four independent, editable SVG style frames from local verified inputs."""
from pathlib import Path
from io import BytesIO
import base64, html, json, math, re
import shapefile
from pyproj import Transformer, Geod
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'creative/style-frames/round-02'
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
<title id="title">{id} · {title}</title><desc id="desc">TASK_CREATIVE_002，第二轮艺术优化。可编辑文字与独立图层；本文件嵌入字体及所需图片。来源及地理限制见 ASSET_SOURCES.md。</desc>
<metadata>Original graphic design; fonts SIL OFL 1.1 (licenses in assets/fonts); geographic data Natural Earth public domain; archival photograph U.S. Army / Truman Library 67-7417 public domain. This is a contemporary design, not an original historical document.</metadata>
<defs><style>{''.join(css)}</style>{defs}</defs>{body}</svg>'''
    (OUT/f'{id}.svg').write_text(svg,encoding='utf-8')
    texts.clear()
    return font_report

# WGS84 Lambert conformal conic, shared by the two map alternatives.
PROJ='+proj=lcc +lat_1=33 +lat_2=45 +lat_0=38 +lon_0=127.5 +datum=WGS84 +units=m +no_defs'
transform=Transformer.from_crs('EPSG:4326',PROJ,always_xy=True)
SCALE=.00074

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
LAKE_CENTERLINES=[]
river_meta=[]
lake_centerline_meta=[]
for sr in shapefile.Reader(str(ROOT/'assets/geodata/ne_10m_rivers_lake_centerlines/ne_10m_rivers_lake_centerlines')).iterShapeRecords():
    record=sr.record.as_dict()
    if record.get('name')!='Yalu':
        continue
    feature=record.get('featurecla')
    target=RIVERS if feature=='River' else LAKE_CENTERLINES if feature=='Lake Centerline' else None
    if target is None:
        raise ValueError(f'Unexpected Yalu feature class: {feature}')
    starts=list(sr.shape.parts)+[len(sr.shape.points)]
    part_counts=[]
    for i in range(len(starts)-1):
        pts=list(sr.shape.points[starts[i]:starts[i+1]])
        if len(pts)>1:
            target.append(pts)
            part_counts.append(len(pts))
    meta={'name':'Yalu','featurecla':feature,'points':len(sr.shape.points),'part_points':part_counts,'bbox':list(sr.shape.bbox)}
    (river_meta if feature=='River' else lake_centerline_meta).append(meta)

if sorted(map(len,RIVERS)) != [31,251] or list(map(len,LAKE_CENTERLINES)) != [26]:
    raise ValueError('Yalu source structure differs from audited Natural Earth 5.0.0')
# Exact source vertex on River, shared by every label and camera.
RIVER_LABEL_ANCHOR = RIVERS[0][72]

def stitch_paths(paths,tolerance=0):
    """Join connected River/Lake Centerline parts without inventing geometry."""
    segments=[list(p) for p in paths if len(p)>1]
    if len(segments)!=len(paths) or not segments:
        raise ValueError('Yalu path contains an empty or invalid segment')
    starts=[]
    for i,segment in enumerate(segments):
        starts.append((segment[0][1],segment[0][0],i,False))
        starts.append((segment[-1][1],segment[-1][0],i,True))
    _,_,first,reverse=min(starts)
    chain=list(reversed(segments[first])) if reverse else list(segments[first])
    remaining=[segment for i,segment in enumerate(segments) if i!=first]
    while remaining:
        tail=chain[-1]
        matches=[]
        for i,segment in enumerate(remaining):
            d0=math.hypot(segment[0][0]-tail[0],segment[0][1]-tail[1])
            d1=math.hypot(segment[-1][0]-tail[0],segment[-1][1]-tail[1])
            if d0<=tolerance:
                matches.append((i,segment))
            elif d1<=tolerance:
                matches.append((i,list(reversed(segment))))
        if len(matches)!=1:
            raise ValueError(f'Yalu segments are not a single unambiguous chain at {tail}: {len(matches)} joins')
        i,segment=matches[0]
        chain.extend(segment[1:])
        remaining.pop(i)
    expected=sum(len(segment) for segment in segments)-len(segments)+1
    if len(chain)!=expected:
        raise ValueError(f'Yalu stitched vertex count mismatch: {len(chain)} != {expected}')
    return chain

def land(origin,fill,stroke,width=1):
    d=' '.join(path(p,origin,True) for p in LAND)
    return f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'

def river(origin,color,width):
    """Natural Earth featurecla=River only; solid stroke, eligible for labels."""
    return ''.join(f'<path d="{path(p,origin)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>' for p in RIVERS)

def lake_centerline(origin,color,width):
    """Natural Earth featurecla=Lake Centerline; dashed and never used as a river label anchor."""
    return ''.join(f'<path d="{path(p,origin)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-dasharray="7 6" opacity=".88" stroke-linecap="round" stroke-linejoin="round"/>' for p in LAKE_CENTERLINES)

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
