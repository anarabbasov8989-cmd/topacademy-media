import sys,subprocess,os
from playwright.sync_api import sync_playwright
ks=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350})
    pg.goto("file:///home/claude/day1b/video.html"); pg.wait_for_timeout(400)
    n=pg.evaluate("document.querySelectorAll('section').length")
    for k in (ks or range(n)):
        d=pg.evaluate(f"""(()=>{{document.querySelectorAll('section').forEach(s=>s.classList.remove('on'));
          const s=document.getElementById('s{k}');s.classList.add('on');
          document.getAnimations().forEach(a=>a.pause());return parseFloat(s.dataset.d)}})()""")
        frames=int(round(d*30)); tmp=f"scene{k}.tmp.mp4"
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-",
            "-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r","30",tmp],stdin=subprocess.PIPE)
        for f in range(frames):
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={f*1000/30}}})")
            ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
        ff.stdin.close()
        if ff.wait()==0: os.rename(tmp,f"scene{k}.mp4")
        print("scene",k,frames)
    b.close()
