"""Round 02 only. Retains round 01; authors static refinements and three LOD proofs."""
import round02_common as c
from round02_common import txt,rect,line,group,save,INK,PAPER,RED,ROOT,OUT
import base64,json,math

OCEAN='#203b42'; LAND='#dce0d2'; BLUE='#396c7c'; SILVER='#cbd8d1'
report={}

# One master year; mutually exclusive clips. Residuals are narrow fragments only.
year=txt(88,635,'1950',608,INK,'bold',-28,extra='id="year-master"')
defs=f'<g id="year">{year}</g><clipPath id="top"><rect width="1920" height="409"/></clipPath><clipPath id="bottom"><rect y="433" width="1920" height="240"/></clipPath><clipPath id="echo"><rect y="413" width="1920" height="8"/></clipPath>'
b=rect(0,0,1920,1080,PAPER)
b+=group('kicker',txt(104,108,'抗美援朝第一次战役',30,INK,spacing=4)+txt(1816,108,'秋 · 朝鲜半岛',25,'#62695f',anchor='end'))
b+=group('year-intact-reading','<use href="#year" clip-path="url(#top)"/><g transform="translate(12 0)"><use href="#year" clip-path="url(#bottom)"/></g>')
b+=group('time-residue','<g transform="translate(38 0)" opacity=".19"><use href="#year" clip-path="url(#echo)"/></g><g transform="translate(63 4)" opacity=".09"><use href="#year" clip-path="url(#echo)"/></g>')
b+=group('line-changes-direction','<path d="M0,426 H1408 C1480,426 1490,360 1566,360 H1920" fill="none" stroke="#ab4c38" stroke-width="6"/>')
b+=group('title',txt(100,805,'战争并未结束',108,INK,'bold',1)+txt(105,870,'一个年份，通向新的历史转折。',31,'#62695f',spacing=2))
b+=group('marginal-thought',txt(1578,608,'尚未',47,RED,'serif',3)+txt(1578,676,'合拢',47,RED,'serif',3)+line(1583,721,1807,721,'#c4c4b6')+txt(1583,766,'时间的断裂与残影',23,'#62695f'))
b+=txt(104,1006,'概念图形 · 线条表示历史转折，不是事件刻度',23,'#71776c')
report['SF01-A']=save('SF01-A','未完的年份 · 第二轮',b,defs)

# The photograph is now shown at original luminance, without any darkening overlay.
photo=base64.b64encode((ROOT/'assets/archive/67-7417.jpg').read_bytes()).decode()
b=rect(0,0,1920,1080,'#141b19')
b+=group('full-tonal-archive',f'<image x="704" y="100" width="1120" height="869.4" href="data:image/jpeg;base64,{photo}" preserveAspectRatio="xMidYMid meet"/>')
b+=group('title',txt(106,233,'1950',116,'#e0ddcd','serif',7)+line(110,285,186,285,'#b07759',3)+txt(103,443,'战争',104,'#f1eee4','serif',4)+txt(103,579,'并未结束',104,'#f1eee4','serif',4)+txt(110,663,'抗美援朝第一次战役',31,'#d1d3c7',spacing=3))
b+=group('context',txt(110,814,'仍在路上的人',31,'#e0ddcd','serif',3)+txt(110,874,'战争背景档案',26,'#b8c5ba')+txt(110,917,'早于第一次战役',28,'#e0c0a2')+txt(110,958,'非第一次战役现场',26,'#b8c5ba'))
b+=group('archive-date-source',txt(704,77,'1950.08.12  /  撤离中的朝鲜平民',26,'#d7dccf')+txt(704,1012,'U.S. Army  ·  Harry S. Truman Library & Museum  ·  67-7417',23,'#cbd5c9'))
report['SF01-B']=save('SF01-B','仍在路上的人 · 第二轮',b)

BASE_SCALE=c.SCALE
LOD={
 'overview':{'zoom':1.,'center':[127.5,38.], 'origin':[1080,500], 'title':'朝鲜半岛','subtitle':'大陆与海洋之间','grid':2,'city':34,'river':4.6,'parallel':2.5},
 'regional':{'zoom':1.85,'center':[126.3,40.1],'origin':[1090,525], 'title':'鸭绿江与半岛北部','subtitle':'区域尺度 · 地理背景','grid':1,'city':34,'river':4.8,'parallel':2.3},
 'local':{'zoom':3.2,'center':[125.8,40.85],'origin':[1110,525], 'title':'鸭绿江局部','subtitle':'局部尺度 · 概化水系','grid':.5,'city':34,'river':5.2,'parallel':2.3}
}

def camera(spec):
    c.SCALE=BASE_SCALE*spec['zoom']; x,y=c.transform.transform(*spec['center'])
    return (spec['origin'][0]-x*c.SCALE,spec['origin'][1]+y*c.SCALE)

def loclabel(o,lon,lat,label,size,color,font='sans',dx=0,dy=0,anchor='start',halo=None):
    x,y=c.project(lon,lat,o)
    if not(510<x<1840 and 100<y<880): return ''
    extra=f'paint-order="stroke" stroke="{halo}" stroke-width="7" stroke-linejoin="round"' if halo else ''
    return txt(round(x+dx,2),round(y+dy,2),label,size,color,font,anchor=anchor,extra=extra)

def town(o,lon,lat,name,dx,dy,size=34,halo=LAND):
    x,y=c.project(lon,lat,o)
    if not(560<x<1770 and 150<y<830): return ''
    leader=line(x,y,x+dx+(size*2+8 if dx<0 else -8),y+dy-12,INK,1.2) if abs(dx)>45 else ''
    return leader+f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{INK}" stroke="{halo}" stroke-width="2"/>'+txt(round(x+dx,2),round(y+dy,2),name,size,INK,extra=f'paint-order="stroke" stroke="{halo}" stroke-width="7"')

def lod_scale(x,y,km,lat,origin):
    lon2,lat2,_=c.Geod(ellps='WGS84').fwd(127.5,lat,90,km*1000)
    p1=c.transform.transform(127.5,lat);p2=c.transform.transform(lon2,lat2);length=math.dist(p1,p2)*c.SCALE
    return line(x,y,x+length,y,INK,3)+line(x,y-7,x,y+7,INK,2)+line(x+length,y-7,x+length,y+7,INK,2)+txt(x,y+32,'0',22,INK)+txt(round(x+length,2),y+32,f'{km} km',22,INK,anchor='middle')

def finegrid(o,step,color):
    s='';lon=118.
    while lon<=139:
        pts=[(lon,29+i*.15) for i in range(121)]
        s+=f'<path d="{c.path(pts,o)}" fill="none" stroke="{color}" stroke-width=".65"/>';lon+=step
    lat=30.
    while lat<=46:
        if abs(lat-38)>.01:s+=c.parallel(lat,o,color,.65)
        lat+=step
    return s

for level,spec in LOD.items():
    o=camera(spec)
    b=rect(0,0,1920,1080,OCEAN)
    b+=group('geographic-geometry',c.land(o,LAND,'#bdc9ba',1)+group('quiet-graticule',finegrid(o,spec['grid'],'#9eafa8'),'clip-path="url(#grid)" opacity=".43"')+c.river(o,BLUE,spec['river'])+c.lake_centerline(o,BLUE,spec['river']*.82)+c.parallel(38,o,'#b86b51',spec['parallel'],'14 10'),'clip-path="url(#field)"')
    # Reserved annotation area does not move any geographic feature.
    if level!='overview': b+=rect(0,0,500,932,LAND)
    b+=group('heading',txt(100,104,'1950  /  秋',27,INK,spacing=3)+txt(96,205,spec['title'],64 if level=='overview' else 44,INK,'bold')+txt(100,268,spec['subtitle'],30,INK)+line(100,312,206,312,RED,3))
    b+=group('scale-aware-labels',loclabel(o,121.8,42.7,'中国东北',34,INK,halo=LAND)+loclabel(o,123.2,36,'黄 海',36,SILVER,'serif')+loclabel(o,133.1,39.3,'日本海',34,SILVER,'serif')+loclabel(o,137.2,36.1,'日本',32,INK,halo=LAND))
    if level=='overview':b+=loclabel(o,127.8,35.7,'朝鲜半岛',28,INK,dx=-18,dy=-8,halo=LAND)
    b+=group('settlements',town(o,125.75,39,'平壤',22,8)+town(o,126.9667,37.5667,'汉城',22,26))
    rx,ry=c.project(*c.RIVER_LABEL_ANCHOR,o)
    labx,laby=(775,167) if level=='overview' else (1250,230) if level=='regional' else (1310,268)
    b+=group('river-label',line(rx,ry,labx+60,laby+15,BLUE,1.2)+txt(labx,laby,'鸭绿江',36,BLUE,'bold',extra=f'paint-order="stroke" stroke="{LAND}" stroke-width="8"'))
    if level=='local':b+=group('reference-legend',txt(100,521,'鸭绿江',50,BLUE,'bold')+txt(104,575,'自然水系',32,INK)+txt(104,623,'实线：河流',24,INK)+txt(104,663,'虚线：湖泊中心线',23,INK)+txt(104,711,'局部尺度示意',26,INK)+txt(104,751,'保持真实位置关系',26,INK))
    else:b+=group('reference-legend',txt(100,521,'38° N',56,RED,'serif')+txt(104,575,'三八线',32,INK)+txt(104,623,'历史分界参考',26,INK)+txt(104,663,'非现代军事分界线',26,INK)+line(106,730,169,730,BLUE,4.6)+txt(192,740,'河流',26,INK)+line(106,774,169,774,BLUE,3,'stroke-dasharray="7 6"')+txt(192,784,'湖泊中心线',24,INK))
    if level=='local':b+=txt(104,789,'显示概化河道，非战术地图',22,INK)
    b+=group('orientation',lod_scale(106,839,200 if level=='overview' else 100 if level=='regional' else 50,spec['center'][1],o))
    if level=='overview':b+=c.north(1625,160,SILVER,o)
    else:b+=c.north(1740,150,INK if level=='local' else SILVER,o)
    b+=group('source',rect(0,932,1920,148,OCEAN)+line(100,953,1818,953,'#496269')+txt(100,996,'现代底图绘制的历史地理示意',25,'#d7dfd6')+txt(1818,996,'Natural Earth · Lambert 等角圆锥投影',23,SILVER,anchor='end')+txt(100,1035,'现代水系与海岸线参照；不表示1950年控制范围。',23,'#adc2b9'))
    filename='SF02-A' if level=='overview' else f'map-system/SF02-A-{level}'
    (OUT/'map-system').mkdir(exist_ok=True)
    report[filename]=save(filename,spec['title']+' · 三级地图体系',b,'<clipPath id="field"><rect width="1920" height="932"/></clipPath><clipPath id="grid"><rect x="550" width="1370" height="932"/></clipPath>')

# Expand the atlas panel, retaining the first round's quiet paper, rail and neatline.
c.SCALE=BASE_SCALE;o=(1050,518);SEA='#e6dfcd';L='#f6efdf';MUTED='#62695d';WATER='#376d79'
b=rect(0,0,1920,1080,'#cec9b9')+rect(48,42,1824,996,'#efe9d9')
b+=rect(58,52,1804,976,'none','stroke="#faf7ec" stroke-width="2"')
b+=group('marginal-title',txt(94,112,'历史地理',26,INK,'serif',2)+line(96,140,269,140,'#9b9a88')+txt(88,253,'朝鲜',72,INK,'serif',5)+txt(88,351,'半岛',72,INK,'serif',5)+txt(95,418,'1950 年秋',29,RED,'serif')+txt(95,474,'KOREAN',20,MUTED,spacing=2)+txt(95,507,'PENINSULA',20,MUTED,spacing=2))
b+=group('atlas-map',rect(332,124,1476,784,SEA)+c.land(o,L,'#6d7969',1.7)+group('graticule',c.grid(o,'#a8ae9a'),'opacity=".62"')+c.parallel(38,o,RED,2.5,'14 10')+c.river(o,WATER,4.5)+c.lake_centerline(o,WATER,3.6),'clip-path="url(#plate)"')
b+=rect(322,114,1496,804,'none','stroke="#727b69" stroke-width="1"')+rect(332,124,1476,784,'none','stroke="#727b69" stroke-width="1.5"')
for x in range(332,1809,18):b+=line(x,114,x,124,'#858b78')+line(x,908,x,918,'#858b78')
for y in range(124,909,18):b+=line(322,y,332,y,'#858b78')+line(1808,y,1818,y,'#858b78')
b+=group('atlas-labels',txt(726,200,'中国东北',36,INK,'serif',4)+txt(668,718,'黄 海',38,MUTED,'serif',6)+txt(1440,392,'日本海',36,MUTED,'serif',3)+txt(1490,812,'日本',33,INK,'serif',3)+town(o,125.75,39,'平壤',-108,8,36,L)+town(o,126.9667,37.5667,'汉城',-108,38,36,L)+txt(1080,724,'朝鲜半岛',31,INK,'serif',2,extra='transform="rotate(-82 1080 724)"'))
rx,ry=c.project(*c.RIVER_LABEL_ANCHOR,o)
b+=group('river-label',line(rx,ry,868,247,WATER,1.5)+txt(751,249,'鸭绿江',35,WATER,'serif',extra=f'paint-order="stroke" stroke="{L}" stroke-width="6"'))
b+=group('parallel-label',txt(1480,574,'38° N',34,RED,'serif')+txt(1480,624,'三八线',32,RED,'serif'))
b+=group('marginal-key',line(96,572,269,572,'#a3a38e')+txt(94,621,'图面说明',26,INK,'serif')+line(96,668,142,668,WATER,4)+txt(155,679,'河流',24,INK)+line(96,704,142,704,WATER,3,'stroke-dasharray="7 6"')+txt(155,715,'湖泊中心线',22,INK)+line(96,750,142,750,RED,2.5,'stroke-dasharray="10 7"')+txt(155,761,'38°N',24,INK)+txt(94,817,'历史分界参考',23,MUTED)+txt(94,852,'非现代',23,MUTED)+txt(94,886,'军事分界线',23,MUTED))
b+=c.north(1705,218,MUTED,o)+c.scale_bar(1480,290,MUTED)
for lon in (120,124,128,132,136):
    lo,hi=29.,47.
    for _ in range(45):
        mid=(lo+hi)/2
        if c.project(lon,mid,o)[1]>124:lo=mid
        else:hi=mid
    x,_=c.project(lon,(lo+hi)/2,o)
    if 360<x<1775:b+=txt(round(x,1),99,f'{lon}° E',22,MUTED,anchor='middle')
for lat in (34,36,40,42):
    lo,hi=100.,130.
    for _ in range(45):
        mid=(lo+hi)/2
        if c.project(mid,lat,o)[0]<332:lo=mid
        else:hi=mid
    _,y=c.project((lo+hi)/2,lat,o)
    if 150<y<885:b+=txt(310,round(y+6,1),f'{lat}°',22,MUTED,anchor='end')
b+=group('colophon',txt(96,978,'现代底图绘制的历史地理示意',27,INK,'serif')+txt(96,1017,'现代海岸线与水系参照；非1950年原始地图。',23,MUTED)+txt(1808,978,'Natural Earth · Lambert 等角圆锥投影',23,MUTED,anchor='end')+txt(1808,1017,'当代制图',23,MUTED,anchor='end'))
report['SF02-B']=save('SF02-B','阅读一张图册 · 第二轮',b,'<clipPath id="plate"><rect x="332" y="124" width="1476" height="784"/></clipPath>')

(OUT/'map-system/LOD.json').write_text(json.dumps({'projection':c.PROJ,'base_pixels_per_metre':BASE_SCALE,'levels':LOD,'hydrography':{'name':'Yalu','river_feature_parts':[len(p) for p in c.RIVERS],'lake_centerline_feature_parts':[len(p) for p in c.LAKE_CENTERLINES],'stitched_path_vertices':len(c.stitch_paths(c.RIVERS+c.LAKE_CENTERLINES)),'symbolization':'River=solid; Lake Centerline=dashed; labels anchor to River only.'},'sea_name_note':'Map label uses 日本海 only; the naming dispute is documented in ASSET_SOURCES.md.','rule':'Uniform geographic camera scaling only; screen-space text and strokes remain stable. No invented extra detail at local level.'},ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'build-manifest.json').write_text(json.dumps({'canvas':[1920,1080],'fonts':report,'projection':c.PROJ,'hydrography':{'river_feature_parts':[len(p) for p in c.RIVERS],'lake_centerline_feature_parts':[len(p) for p in c.LAKE_CENTERLINES],'stitched_path_vertices':len(c.stitch_paths(c.RIVERS+c.LAKE_CENTERLINES))},'round_01_untouched':True},ensure_ascii=False,indent=2),encoding='utf-8')
print('Round 02: 4 frames and 2 additional LOD proofs built.')
