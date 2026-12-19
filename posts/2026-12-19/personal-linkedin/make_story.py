# 9:16 Instagram story for the page version of "CIPS with Anar" #3
import base64
from playwright.sync_api import sync_playwright
D='/home/claude/topacademy-media/posts/2026-12-19/personal-linkedin/'
im=base64.b64encode(open(D+'cips-with-anar-03-1.png','rb').read()).decode()
h=f'''<body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;text-align:center;position:relative">
<div style="position:absolute;top:150px;width:100%;font-size:66px;font-weight:800">What does MCIPS mean? 🎓<div style="font-size:40px;color:#8fb3d1;font-weight:500;margin-top:16px">MCIPS nə deməkdir? Cavab səhifəmizdə</div></div>
<img src="data:image/png;base64,{im}" style="position:absolute;left:108px;top:370px;width:864px;height:1080px;border-radius:28px;border:3px solid #f2b134;box-sizing:border-box">
<div style="position:absolute;top:1510px;width:100%"><div style="font-size:48px;font-weight:700;color:#f2b134">Read all 6 slides on our page 👆</div><div style="font-size:40px;margin-top:22px">topacademy.az · +994 77 542 67 36</div></div></body>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D+'cips-with-anar-03-story.png'); b.close()
