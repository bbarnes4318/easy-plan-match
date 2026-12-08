from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, json, os, base64, urllib.request
root=Path(__file__).resolve().parents[1]; out=Path(os.environ.get('BRAND_QA_DIR',root/'screenshots'/'brand')); out.mkdir(parents=True,exist_ok=True)
port=int(os.environ.get('BRAND_QA_PORT','3845'))
p=subprocess.Popen(['node','server.mjs'],cwd=root,env={**os.environ,'PORT':str(port)},stdout=subprocess.PIPE,stderr=subprocess.PIPE)
base=f'http://127.0.0.1:{port}'
print(p.stdout.readline().decode().strip(),flush=True)
report=[]
pub=root/'site'
def render(page, route='/'):
 html=urllib.request.urlopen(base+route).read().decode().replace('<link rel="stylesheet" href="/style.css">','<style>'+ (pub/'style.css').read_text().replace('url(/inter-latin.woff2)','url(data:font/woff2;base64,'+base64.b64encode((pub/'inter-latin.woff2').read_bytes()).decode()+')')+'</style>').replace('<script src="/app.js" defer></script>','').replace('/wordmark-clean.webp','data:image/webp;base64,'+base64.b64encode((pub/'wordmark-clean.webp').read_bytes()).decode()).replace('/hero-couple.webp','data:image/webp;base64,'+base64.b64encode((pub/'hero-couple.webp').read_bytes()).decode())
 html=html.replace('</body>','<script>(()=>{'+ (pub/'app.js').read_text().replace('crypto.randomUUID()','"00000000-0000-4000-8000-000000000000"')+'})()</script></body>')
 # Render the actual served HTML with its local assets inlined; no navigation outside the local fixture.
 page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready')
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--no-proxy-server'])
  for w,h in [(1920,1080),(1440,900),(1366,768),(1280,800),(1024,768),(768,1024),(430,932),(390,844),(375,812),(320,640)]:
   page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1); render(page); page.locator('#lead-form').wait_for(); assert page.locator('.hero #lead-form').count()==0; assert page.locator('.hero-photo img').evaluate('(img)=>img.complete && img.naturalWidth===1200'); assert page.locator('.hero-cta').get_attribute('href')=='#form-title'; assert page.locator('input[name=recipient]').count()==7
   assert page.locator('input[name=recipient]:checked').count()==0;assert page.locator('input[name=signature]:checked').count()==0;assert page.locator('input[name=automated]:checked').count()==0
   result=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth,labels:[...document.querySelectorAll('.fields label,.choice')].map(e=>parseFloat(getComputedStyle(e).fontSize)),button:document.querySelector('#lead-form .primary').getBoundingClientRect().height,fieldsBottom:Math.round(document.querySelector('#email').getBoundingClientRect().bottom),submitBottom:Math.round(document.querySelector('#lead-form .primary').getBoundingClientRect().bottom),logo:document.querySelector('.logo').naturalWidth})'''); assert not result['overflow'];assert min(result['labels'])>=16;assert result['button']>=60;assert result['logo']==1200
   page.screenshot(path=str(out/f'{w}-viewport.png'));page.screenshot(path=str(out/f'{w}-full.png'),full_page=True)
   report.append({'width':w,'height':h,**result});print(w,result,flush=True)
   if w==1440:
    page.locator('#lead-form .primary').click();assert 'valid first name' in page.locator('#form-status').inner_text();assert page.locator('#first').get_attribute('aria-invalid')=='true'
    for k,v in {'first':'Test','last':'Consumer','zip':'10001','phone':'2025550108','email':'test@example.com'}.items():page.locator('#'+k).fill(v)
    page.locator('#lead-form .primary').click();assert 'Select at least one' in page.locator('#form-status').inner_text()
    page.locator('[name=plan][value=part-d]').check();page.locator('[name=recipient][value=selectquote]').check();page.locator('[name=recipient][value=policybind]').check();page.locator('#lead-form .primary').click();assert 'affirm your authorization' in page.locator('#form-status').inner_text();page.locator('[name=signature]').check();page.locator('[name=automated]').check();assert page.locator('[name=signature]').is_checked();assert page.locator('[name=automated]').is_checked();assert page.locator('[name=recipient]:checked').count()==2
    page.locator('summary').first.click();assert page.locator('details').first.get_attribute('open') is not None
    render(page,'/information');page.locator('#info-zip').fill('10001');page.locator('#info-form button').click();assert page.locator('#info-result').is_visible()
    for route in ('privacy','terms','contact','accessibility','confirmation','choices'):
     render(page,'/'+route);assert page.locator('.legal').is_visible();assert not page.evaluate('document.documentElement.scrollWidth>innerWidth');page.screenshot(path=str(out/f'{route}.png'),full_page=True)
    page.set_viewport_size({'width':640,'height':450});render(page);assert not page.evaluate('document.documentElement.scrollWidth>innerWidth');page.locator('#first').focus();assert page.evaluate("getComputedStyle(document.activeElement).outlineStyle")!='none'
   page.close()
  browser.close()
finally:
 p.terminate();p.wait()
colors={'aubergine':'36243E','lavender':'D9C7F3','violet':'7546B8','porcelain':'FAF7FC','soft':'ECE4F3','graphite':'272329','white':'FFFFFF','muted':'625769','border':'94859E','hover':'281A30','secondary-hover':'CBB4EC','error':'8A2649','error-surface':'F8EAF0','line':'D8CEDF'}
def lum(h):
 c=[int(h[i:i+2],16)/255 for i in (0,2,4)];c=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c];return sum(a*b for a,b in zip(c,[.2126,.7152,.0722]))
def ratio(a,b):
 x,y=sorted([lum(colors[a]),lum(colors[b])]);return round((y+.05)/(x+.05),3)
pairs=[('graphite','porcelain'),('aubergine','porcelain'),('aubergine','white'),('graphite','white'),('muted','porcelain'),('muted','white'),('violet','porcelain'),('violet','white'),('violet','soft'),('aubergine','soft'),('graphite','soft'),('porcelain','aubergine'),('lavender','aubergine'),('white','aubergine'),('white','hover'),('white','muted'),('aubergine','lavender'),('aubergine','secondary-hover'),('error','error-surface'),('border','white'),('border','porcelain'),('border','soft'),('violet','aubergine')]
contrast=[{'foreground':a,'background':b,'ratio':ratio(a,b)} for a,b in pairs]; assert all(ratio(a,b)>=4.5 for a,b in pairs[:19]); assert ratio('border','white')>=3 and ratio('border','porcelain')>=3; print('Contrast:',contrast,flush=True)
(out/'qa-results.json').write_text(json.dumps({'viewports':report,'contrast':contrast,'browserFlow':'PASS: inline-rendered form field validation, recipient/consent validation and selection, FAQ, information route and legal route layout. 640px reflow proxy for zoom. Localhost browser navigation blocked; submission and withdrawal exercised separately by Node API tests.'},indent=2))
