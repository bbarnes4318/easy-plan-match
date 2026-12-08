from playwright.sync_api import sync_playwright
from pathlib import Path
import json,base64
root=Path(__file__).resolve().parents[1]; pub=root/'site'
# Sandbox browser policy blocks navigation to localhost. Render exact markup with local assets inlined.
html=(pub/'index.html').read_text().replace('<link rel="stylesheet" href="/style.css">','<style>'+(pub/'style.css').read_text()+'</style>').replace('<script src="/app.js" defer></script>','').replace('/wordmark.webp','data:image/webp;base64,'+base64.b64encode((pub/'wordmark.webp').read_bytes()).decode())
html=html.replace('</body>','<script>'+ (pub/'app.js').read_text().replace('crypto.randomUUID()','"00000000-0000-4000-8000-000000000000"')+'</script></body>')
report=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);
 for w,h in [(1920,1080),(1440,900),(1366,768),(1280,720),(768,1024),(390,844),(360,800)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1);page.set_content(html);assert page.locator('.review').count()==0;assert page.locator('#fill-test').count()==0;page.screenshot(path=str(root/'screenshots'/f'{w}x{h}.png'));page.screenshot(path=str(root/'screenshots'/f'{w}x{h}-full.png'),full_page=True)
  bounds={s:round(page.locator(s).last.bounding_box()['y']+page.locator(s).bounding_box()['height']) for s in ['#first','#last','#zip','#phone','#email','input[name=recipient]','.consent','.primary']};report.append({'width':w,'height':h,'bottom_px':bounds,'horizontal_overflow':page.evaluate('document.documentElement.scrollWidth > innerWidth')});assert not report[-1]['horizontal_overflow'];assert page.locator('input[name=recipient]').count()==7;assert page.locator('input[name=recipient]:checked').count()==0
  if w>=1280: assert max(bounds[s] for s in ['#first','#last','#zip','#phone','#email'])<=h
  if w==1366:
   page.locator('.primary').click();assert 'valid first name' in page.locator('#form-status').inner_text();page.locator('#first').fill('Test');page.locator('#last').fill('Consumer');page.locator('#zip').fill('10001');page.locator('#phone').fill('2025550100');page.locator('#email').fill('test@example.com');page.locator('.primary').click();assert 'Select at least one named agency' in page.locator('#form-status').inner_text();assert page.locator('#faq-list details').count()==10
  page.close()
 browser.close()
(root/'docs'/'viewport-results.json').write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2));print('Local markup rendering, empty input and unselected recipient validation, FAQ generation: PASS. End-to-end navigation blocked by sandbox browser policy; API tested separately.')
