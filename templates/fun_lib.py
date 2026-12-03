import subprocess, os, re
from playwright.sync_api import sync_playwright
HEAD=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fun_head.html')).read()
SK='#f2c58f'
def d(x): return f'style="animation-delay:{x}s"'
brand='<div class="glow"></div><div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
foot='<div class="foot"><b>Anar Abbasov</b> · Top Academy · Bakı</div>'
def person(x,y,s,shirt,hair,glasses=False,beard=False,phone=False,drink=False,sleep=False,td=None,tn=0,sweat=False,headonly=False,smile=False,extra=''):
    t=f'<g transform="translate({x},{y}) scale({s})">'
    if not headonly:
        t+=f'<rect x="-75" y="72" width="150" height="190" rx="55" fill="{shirt}"/>'
        if shirt=='#ff8a3d':
            t+='<circle cx="-35" cy="130" r="10" fill="#fff8"/><circle cx="30" cy="170" r="12" fill="#fff8"/><circle cx="-10" cy="210" r="9" fill="#fff8"/><circle cx="40" cy="110" r="8" fill="#fff8"/>'
        else:
            t+='<path d="M-14,78 L0,150 L14,78Z" fill="#0b1b33"/>'
        t+=f'<rect x="-16" y="48" width="32" height="34" fill="{SK}"/>'
        if phone:
            t+=f'<line x1="-58" y1="110" x2="-70" y2="230" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/><line x1="58" y1="105" x2="82" y2="20" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/><circle cx="80" cy="12" r="20" fill="{SK}"/><rect x="62" y="-48" width="26" height="62" rx="7" fill="#222"/>'
        elif drink:
            t+=f'<line x1="-58" y1="105" x2="-92" y2="-10" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/><circle cx="-90" cy="-18" r="20" fill="{SK}"/><g class="sip" style="transform-origin:60px 105px"><line x1="58" y1="105" x2="112" y2="170" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/><circle cx="116" cy="176" r="20" fill="{SK}"/><path d="M98,120 L134,120 L128,175 L104,175Z" fill="#8fe3ff" opacity=".9"/><circle cx="116" cy="118" r="16" fill="#7bc043"/><line x1="122" y1="122" x2="140" y2="85" stroke="#e0565b" stroke-width="5"/></g>'
        else:
            t+=f'<line x1="-58" y1="110" x2="-70" y2="230" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/><line x1="58" y1="110" x2="70" y2="230" stroke="{shirt}" stroke-width="36" stroke-linecap="round"/>'
    t+=f'<circle cx="0" cy="0" r="64" fill="{SK}"/><circle cx="-63" cy="6" r="12" fill="{SK}"/><circle cx="63" cy="6" r="12" fill="{SK}"/>'
    t+=f'<path d="M-66,-6 C-70,-88 70,-88 66,-6 C46,-36 -40,-40 -66,-6Z" fill="{hair}"/>'
    if sleep:
        t+='<path d="M-34,0 q12,10 24,0 M10,0 q12,10 24,0" stroke="#222" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        t+='<g class="blink"><ellipse cx="-22" cy="-2" rx="8" ry="10" fill="#222"/><ellipse cx="22" cy="-2" rx="8" ry="10" fill="#222"/></g><path d="M-36,-22 l20,-4 M16,-26 l20,4" stroke="#5a3b22" stroke-width="5" stroke-linecap="round"/>'
    if glasses:
        t+='<rect x="-44" y="-16" width="38" height="26" rx="8" fill="#111"/><rect x="6" y="-16" width="38" height="26" rx="8" fill="#111"/><line x1="-6" y1="-6" x2="6" y2="-6" stroke="#111" stroke-width="5"/><rect x="-38" y="-12" width="10" height="5" fill="#fff6"/>'
    if beard:
        t+='<path d="M-60,8 Q-70,150 0,240 Q70,150 60,8 Q34,52 0,50 Q-34,52 -60,8Z" fill="#6b4a2f"/>'
    if smile and td is None:
        t+='<path d="M-20,24 Q0,44 20,24" stroke="#7a2e2e" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else:
        st=f'style="--td:{td}s;--tn:{tn}"' if td is not None else ''
        t+=f'<ellipse class="{"talk" if td is not None else ""}" {st} cx="0" cy="30" rx="14" ry="7" fill="#7a2e2e"/>'
    if sweat:
        t+='<path class="sweat" d="M58,-40 q10,16 0,22 q-10,-6 0,-22Z" fill="#6fc6ff"/><path class="sweat" style="animation-delay:.5s" d="M-60,-30 q10,16 0,22 q-10,-6 0,-22Z" fill="#6fc6ff"/>'
    return t+extra+'</g>'
def office(screen='ETA ?',h=740,td=None,tn=0,sweat=True,smile=False,phone=True,extra='',clock_fast=False,screen_col='#7fb7ff'):
    s=f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#dbe7f3"/>'
    s+='<rect x="560" y="80" width="290" height="200" rx="10" fill="#9fd3ff" stroke="#fff" stroke-width="12"/><line x1="705" y1="80" x2="705" y2="280" stroke="#fff" stroke-width="8"/>'
    s+=f'<g transform="translate(150,120)"><circle r="56" fill="#fff" stroke="#0b1b33" stroke-width="8"/><g class="{"fast" if clock_fast else "spin"}"><line x1="0" y1="0" x2="0" y2="-40" stroke="#0b1b33" stroke-width="6" stroke-linecap="round"/></g><line x1="0" y1="0" x2="26" y2="0" stroke="#e0565b" stroke-width="6" stroke-linecap="round"/></g>'
    s+=extra
    s+=person(330,int(h*0.44),1.35,'#2bc4a0','#3b2a1e',phone=phone,td=td,tn=tn,sweat=sweat,smile=smile)
    s+=f'<rect x="0" y="{h-200}" width="920" height="200" fill="#a0703f"/><rect x="0" y="{h-200}" width="920" height="22" fill="#b98451"/>'
    s+=f'<rect x="500" y="{h-340}" width="270" height="150" rx="10" fill="#33475b"/><rect x="470" y="{h-195}" width="330" height="16" rx="6" fill="#22313f"/><rect x="515" y="{h-325}" width="240" height="120" rx="6" fill="{screen_col}"/>'
    s+=f'<text x="635" y="{h-250}" text-anchor="middle" font-size="40" font-family="Inter" font-weight="800" fill="#0b1b33">{screen}</text>'
    return s+'</svg>'
def chat(name,avatar,avcol,msgs,start=0.5):
    ms=''.join(f'<div class="m {c} {"shake" if "big" in c else "pop"}" {d(t)}>{a}<small>{e}</small></div>' for c,t,a,e in msgs)
    return f'<div class="chathead up"><div class="av" style="background:{avcol}">{avatar}</div><div><b>{name}</b><small>onlayn · online</small></div></div><div class="msgs">{ms}</div>'
def cta(highlight=None):
    items=[('CIPS 2-ci səviyyə','CIPS Level 2'),('Satınalma və Təchizatın Əsasları','Procurement &amp; Supply Fundamentals'),('Təchizat Zənciri üçün İngilis Dili','English for Supply Chain')]
    cl=''
    for i,(a,b) in enumerate(items):
        stl=f'animation-delay:{0.8+i*0.3}s' + (';border:4px solid #f2b134' if highlight==i else '')
        cl+=f'<div class="up" style="{stl}">{a}<small>{b}</small></div>'
    return f'''<div class="tag up">Dekabrda başlayır · Starts in December</div>
<div class="ct up" {d(.2)}>Satınalmanı peşəkar kimi öyrənin</div><div class="cl">{cl}</div>
<div class="pill pop" {d(2.0)}><b>📩 Qoşulmaq üçün yazın</b><span>WhatsApp: +994 77 542 67 36</span></div>'''
def build(path,scenes,extra_css=''):
    h=HEAD.replace('</style></head><body>',extra_css+'</style></head><body>')
    for k,(dd,body,cls) in enumerate(scenes):
        h+=f'<section class="s {cls}" id="s{k}" data-d="{dd}" style="--d:{dd}s"><div class="veil"></div>{brand}{body}{foot}</section>\n'
    h=re.sub(r'style="(animation-delay:[\d.]+s)" style="',r'style="\1;',h)
    open(path,'w').write(h+'</body></html>')
def stills(path,times,out,W=1080,H=1920):
    from PIL import Image
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":W,"height":H}); pg.goto("file://"+path); pg.wait_for_timeout(400)
        ims=[]
        for k,t in times:
            pg.evaluate(f"""(()=>{{document.querySelectorAll('section').forEach(s=>s.classList.remove('on'));document.getElementById('s{k}').classList.add('on');document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})}})()""")
            pg.screenshot(path='/tmp/_s.png'); ims.append(Image.open('/tmp/_s.png').copy())
        b.close()
    w=Image.new('RGB',(W*len(ims),H)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
    w.resize((450*len(ims),int(450*H/W))).save(out)
def render(path,out,W=1080,H=1920):
    wd=os.path.dirname(path); parts=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":W,"height":H}); pg.goto("file://"+path); pg.wait_for_timeout(400)
        n=pg.evaluate("document.querySelectorAll('section').length")
        for k in range(n):
            dd=pg.evaluate(f"""(()=>{{document.querySelectorAll('section').forEach(s=>s.classList.remove('on'));const s=document.getElementById('s{k}');s.classList.add('on');document.getAnimations().forEach(a=>a.pause());return parseFloat(s.dataset.d)}})()""")
            fr=int(round(dd*30)); tmp=f"{wd}/_sc{k}.tmp.mp4"
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r","30",tmp],stdin=subprocess.PIPE)
            for f in range(fr):
                pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={f*1000/30}}})")
                ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.rename(tmp,f"{wd}/_sc{k}.mp4"); parts.append(f"{wd}/_sc{k}.mp4")
        b.close()
    open(f'{wd}/_list.txt','w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{wd}/_list.txt","-c","copy",f"{wd}/_silent.mp4"],check=True)
    D=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{wd}/_silent.mp4"]))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{wd}/_silent.mp4","-i","/home/claude/topacademy-media/assets/music.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"afade=t=out:st={D-2.5}:d=2.5,volume=0.85","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],check=True)
    return D
