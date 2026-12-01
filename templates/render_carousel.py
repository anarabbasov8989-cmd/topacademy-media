from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350})
    pg.goto("file:///home/claude/day1/slides.html"); pg.wait_for_timeout(500)
    els=pg.query_selector_all("section")
    for i,e in enumerate(els,1): e.screenshot(path=f"slide{i}.png")
    b.close()
ims=[Image.open(f"slide{i}.png").convert("RGB") for i in range(1,6)]
ims[0].save("Purchasing_vs_Procurement_carousel.pdf",save_all=True,append_images=ims[1:])
