import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350})
    pg.goto("file:///home/claude/day1b/video.html"); pg.wait_for_timeout(400)
    for arg in sys.argv[1:]:
        k,t=arg.split(':')
        pg.evaluate(f"""(()=>{{document.querySelectorAll('section').forEach(s=>s.classList.remove('on'));
          document.getElementById('s{k}').classList.add('on');
          document.getAnimations().forEach(a=>{{a.pause();a.currentTime={float(t)*1000}}})}})()""")
        pg.screenshot(path=f"/tmp/st_{k}.png")
    b.close()
