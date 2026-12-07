"""Author editable SVG stages and frame-seekable HTML sources for three eight-second concepts."""
import round02_common as c
from round02_common import ROOT,OUT,txt,rect,line,group,save,INK,PAPER,RED
import json,math

M=OUT/'motion';M.mkdir(exist_ok=True)
OCEAN='#203b42';LAND='#dce0d2';BLUE='#396c7c';o=(1080,570)

def points(geo):return [list(c.project(x,y,o)) for x,y in geo]
river_geo=c.stitch_paths(c.RIVERS+c.LAKE_CENTERLINES)
if river_geo[0][0]>river_geo[-1][0]:river_geo=list(reversed(river_geo))
river=points(river_geo);river_parts=[points(p) for p in c.RIVERS];lake_centerlines=[points(p) for p in c.LAKE_CENTERLINES]
parallel=points([(115+i*.1,38) for i in range(241)])
data={'river':river,'river_parts':river_parts,'lake_centerlines':lake_centerlines,'parallel':parallel,'river_anchor':list(c.project(126.15,41.05,o)),'city_pyongyang':list(c.project(125.75,39,o)),'city_seoul':list(c.project(126.9667,37.5667,o)),'camera_center':list(c.project(126.1,40.8,o)),'projection':c.PROJ,'hydrography':{'river_feature_parts':[len(p) for p in c.RIVERS],'lake_centerline_feature_parts':[len(p) for p in c.LAKE_CENTERLINES],'stitched_path_vertices':len(river_geo)},'fps':30,'frames':240}
(M/'geometry.js').write_text('window.GEOMETRY='+json.dumps(data,separators=(',',':'))+';',encoding='utf-8')

def path_tag(id,d='',color=RED,width=5,dash=''):
    return f'<path id="{id}" d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}" vector-effect="non-scaling-stroke"/>'

def yalu_lines(prefix,width):
    s=''.join(path_tag(f'{prefix}-river-{i}',c.path(p,o),BLUE,width) for i,p in enumerate(c.RIVERS))
    for i,p in enumerate(c.LAKE_CENTERLINES):
        d=c.path(p,o)
        s+=path_tag(f'{prefix}-lake-halo-{i}',d,LAND,width*1.65)
        s+=path_tag(f'{prefix}-lake-centerline-{i}',d,BLUE,width*.72,'7 6')
    return s

def mapbody():
    return rect(-3000,-3000,8000,8000,OCEAN)+c.land(o,LAND,'#bcc6b8',1)+group('map-grid',c.grid(o,'#899f96'),'opacity=".35"')

def note(id,text,fill=INK):return group(id,txt(98,1013,text,24,fill))
def title(id,text,fill=INK):return group(id,txt(96,179,text,58,fill,'bold'))

# MC01: one path recontextualized, with maps fully absent during morphs.
b=rect(0,0,1920,1080,PAPER)
b+=txt(98,91,'01  /  线的译法',27,INK,spacing=3)+title('main-title','一条线，不止一种意义')
b+=group('map-window',group('map-transform',mapbody()),'clip-path="url(#map-window-clip)"')
b+=group('map-city-labels',c.place(o,125.75,39,'平壤',20,5,INK,LAND)+c.place(o,126.9667,37.5667,'汉城',20,30,INK,LAND))
b+=path_tag('hero-line')+path_tag('hero-lake-halo-0',c.path(c.LAKE_CENTERLINES[0],o),LAND,8)+path_tag('hero-lake-centerline-0',c.path(c.LAKE_CENTERLINES[0],o),BLUE,3.2,'7 6')+path_tag('line-memory',color='#c9c8ba',width=3)
b+=group('label-38',txt(98,410,'三八线',56,RED,'serif')+txt(102,470,'北纬38°',31,INK)+txt(102,523,'历史分界参考',28,INK)+txt(102,566,'非现代军事分界线',26,INK))
b+=group('label-river',txt(98,410,'鸭绿江',56,BLUE,'serif')+txt(102,476,'自然水系',31,INK)+txt(102,529,'在地图上，线指向地点。',26,INK))
b+=group('label-time',txt(98,410,'时间轴',56,RED,'serif')+txt(102,476,'抽象概念',31,INK)+txt(102,529,'在叙事中，线指向转折。',26,INK))
b+=group('transition-label',txt(963,889,'形态转译 · 非地理演变',27,'#6c7369',anchor='middle'))
b+=group('time-year',txt(635,458,'1950',172,INK,'bold',-5))
b+=group('time-conclusion',txt(633,742,'战争并未结束',77,INK,'bold')+txt(639,807,'转折不是终点',30,RED,'serif',4))
b+=note('geo-note','现代底图 · 三八线为历史分界参考 · 不表示战况')
b+=note('abstract-note','转换段为视觉隐喻；没有虚构事件日期或历史人物判断。')
save('motion/MC01','线的译法 · 8秒动态概念',b,'<clipPath id="map-window-clip"><rect x="560" y="225" width="1360" height="676"/></clipPath>')

# MC02: a line acts as an aperture/hinge; true map geometry is uniformly zoomed.
b=rect(0,0,1920,1080,OCEAN)
b+=txt(98,91,'02  /  折页里的半岛',27,'#dce4d8',spacing=3)
b+=title('aperture-title','一条线，打开一片地理','#f2efe5')
b+=group('reveal-map',group('map-camera',mapbody()+yalu_lines('map',4.8)+path_tag('map-38',c.path([(115+i*.1,38) for i in range(241)],o),RED,2.8,'14 10')),'clip-path="url(#map-aperture)"')
b+=group('river-caption',txt(0,0,'鸭绿江',38,BLUE,'bold',extra=f'paint-order="stroke" stroke="{LAND}" stroke-width="8"'))
b+=group('parallel-caption',txt(1300,609,'三八线 / 历史分界参考',31,'#e1ab8e'))
b+=path_tag('aperture-line',color='#e2ded0',width=3)
b+=rect(0,932,1920,148,OCEAN)
b+=group('fold-year',txt(1060,466,'1950',192,'#f0eddf','serif',5)+txt(1066,642,'历史翻到',62,'#f0eddf','serif',3)+txt(1066,728,'新的阶段',62,'#f0eddf','serif',3))
b+=group('fold-caption',txt(104,680,'线是切口',50,'#ece9dc','serif')+txt(107,743,'也是时间的折页。',32,'#bacac1'))
b+=note('geo-note','现代底图 · 镜头只做等比缩放，不改变地理位置关系。','#b8cdc3')
b+=note('abstract-note','折页与时间轴为概念隐喻；不是历史地图发生形变。','#b8cdc3')
save('motion/MC02','折页里的半岛 · 8秒动态概念',b,'<clipPath id="map-aperture"><path id="aperture-shape" d="M0,515H1920V515H0Z"/></clipPath>')

# MC03: the apparent full stop fails; residual type gives way to geographic context.
year=txt(86,635,'1950',608,INK,'bold',-28,extra='id="year-master"')
defs=f'<g id="year">{year}</g><clipPath id="year-top"><rect width="1920" height="409"/></clipPath><clipPath id="year-bottom"><rect y="433" width="1920" height="250"/></clipPath><clipPath id="year-echo"><rect y="413" width="1920" height="8"/></clipPath><clipPath id="map-area"><rect y="220" width="1920" height="712"/></clipPath>'
b=rect(0,0,1920,1080,PAPER)+txt(98,91,'03  /  未抵达的句号',27,INK,spacing=3)
b+=group('year-scene','<use id="year-up" href="#year" clip-path="url(#year-top)"/><use id="year-down" href="#year" clip-path="url(#year-bottom)"/><use id="year-echo-1" href="#year" clip-path="url(#year-echo)" opacity=".2"/><use id="year-echo-2" href="#year" clip-path="url(#year-echo)" opacity=".1"/>')
b+=group('end-question',txt(1555,450,'终点？',51,RED,'serif')+txt(1558,503,'概念假设',25,'#697064'))
b+='<circle id="full-stop" cx="1480" cy="426" r="7" fill="#ab4c38"/>'
b+=group('opening-title',txt(104,809,'战争并未结束',92,INK,'bold')+txt(108,872,'不是句号，是新的历史语境。',30,'#6c7366'))
b+=group('context-map',group('context-camera',mapbody()+path_tag('context-38',c.path([(115+i*.1,38) for i in range(241)],o),RED,2.7,'14 10')+path_tag('context-river',c.path(river_geo,o),BLUE,5)+path_tag('context-lake-halo',c.path(c.LAKE_CENTERLINES[0],o),LAND,8)+path_tag('context-lake-centerline',c.path(c.LAKE_CENTERLINES[0],o),BLUE,3.2,'7 6')),'clip-path="url(#map-area)"')
b+=path_tag('time-line',width=6)
b+=group('context-header',txt(102,181,'同一条线，进入不同的历史语境',54,INK,'bold'))
b+=group('context-label-38',txt(98,316,'三八线',43,RED,'serif')+txt(101,367,'历史分界参考',27,INK))
b+=group('context-label-river',txt(98,316,'鸭绿江',43,BLUE,'serif')+txt(101,367,'自然水系',27,INK))
b+=group('context-river-tag',txt(0,0,'鸭绿江',35,BLUE,'bold',extra=f'paint-order="stroke" stroke="{LAND}" stroke-width="8"'))
b+=group('closing-title',rect(0,760,800,172,PAPER)+txt(100,833,'战争并未结束',69,INK,'bold')+txt(103,891,'转折之后，叙事继续。',29,'#6c7366'))
b+=note('abstract-note','终点与残影为概念隐喻，不代表具体人物的预测或两条真实历史。')
b+=note('geo-note','现代底图 · 三八线为历史分界参考 · 鸭绿江为自然水系 · 非战况')
save('motion/MC03','未抵达的句号 · 8秒动态概念',b,defs)

for id in ['MC01','MC02','MC03']:
    svg=(M/f'{id}.svg').read_text(encoding='utf-8')
    page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>'+id+' · 动态概念源</title><style>html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#16201f}svg{display:block;width:100vw;height:100vh}path{vector-effect:non-scaling-stroke}</style></head><body>'+svg+'<script>window.CONCEPT="'+id+'";</script><script src="geometry.js"></script><script src="motion.js"></script></body></html>'
    (M/f'{id}.html').write_text(page,encoding='utf-8')
(M/'spec.json').write_text(json.dumps({'fps':30,'frames':240,'duration_seconds':8,'resolution':[1920,1080],'concepts':{'MC01':'线的译法','MC02':'折页里的半岛','MC03':'未抵达的句号'},'hydrography':data['hydrography'],'mapping':'All true geographic geometry uses the unchanged shared Lambert projection. River segments are solid; the Natural Earth Lake Centerline segment is dashed. The continuous path used for abstract transitions is stitched only at shared source endpoints. Morphing states are explicitly abstract and shown without a map.'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Motion source SVG/HTML and verified geometry built.')
