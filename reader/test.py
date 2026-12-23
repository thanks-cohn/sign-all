"""Native test by default. --component is diagnostic only."""
from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import os,tempfile,sys,json,mimetypes,time,hashlib
root=Path('../build/sign-all').resolve()
fixtures=Path('/tmp/sign-all-tests')
component='--component' in sys.argv

def toolbar(original):
    from Xlib import display,X
    from Xlib.ext import xtest
    from PIL import ImageGrab
    import subprocess,csv,io
    d=display.Display()
    def click(x,y):
        xtest.fake_input(d,X.MotionNotify,x=x,y=y)
        for event in [X.ButtonPress,X.ButtonRelease]: xtest.fake_input(d,event,1)
        d.sync()
        original.wait_for_timeout(600)
    original.wait_for_timeout(2500)
    for offset in [115,95,136,75,156,175,55,198]:
        for event in [X.KeyPress,X.KeyRelease]: xtest.fake_input(d,event,9)
        d.sync()
        original.wait_for_timeout(150)
        click(1280-offset,65)
        ImageGrab.grab().crop((680,0,1280,650)).save('/tmp/menu.png')
        data=subprocess.check_output(['tesseract','/tmp/menu.png','stdout','--psm','11','tsv'],text=True)
        print('menu',offset,' '.join(r['text'] for r in csv.DictReader(io.StringIO(data),delimiter='\t'))[:150])
        for row in csv.DictReader(io.StringIO(data),delimiter='\t'):
            if 'sign' in row['text'].lower() and int(row['top'])>80:
                click(int(row['left'])+685,int(row['top'])+5)
                return
    raise AssertionError('Sign-All toolbar item unavailable')

def exercise(p):
    p.set_default_timeout(5000)
    def check(n):
        expect(p.locator('footer')).to_contain_text('Page '+str(n)+' •')
    def load(name):
        with p.expect_file_chooser() as picker: p.click('#open')
        start=time.monotonic()
        picker.value.set_files(fixtures/name)
        if name!='broken.pdf':
            check(1)
            print(name, round((time.monotonic()-start)*1000),'ms')
    for n in [1,10,100]:
        load(f'{n}.pdf')
        expect(p.locator('aside button')).to_have_count(n)
        expect(p.locator('.textLayer')).to_contain_text('Sample page 1')
        expect(p.locator('aside canvas').first).to_be_visible()
    p.click('#next')
    check(2)
    p.keyboard.press('ArrowLeft')
    check(1)
    p.locator('.textLayer span').first.click(click_count=3)
    assert 'Sample' in p.evaluate('getSelection().toString()')
    p.keyboard.press('Control+c')
    p.keyboard.press('Control+f')
    expect(p.locator('#query')).to_be_focused()
    p.keyboard.press('Control+v')
    expect(p.locator('#query')).to_have_value('Sample page 1')
    p.fill('#query','page 87')
    p.click('#find')
    check(87)
    expect(p.locator('[data-hit]')).to_be_visible()
    for name in ['plus','minus','width','fit']:
        before=p.inner_text('#zoom')
        p.click('#'+name)
        expect(p.locator('#zoom')).not_to_have_text(before)
    load('broken.pdf')
    expect(p.locator('footer')).to_contain_text('Cannot open')
    expect(p.locator('.textLayer')).to_contain_text('87')
    load('codecs.pdf')
    for n in range(1,7):
        check(n)
        a,b=p.eval_on_selector('.sheet canvas',"""c=>[.25,.75].map(x=>Array.from(c.getContext('2d').getImageData(c.width*x,c.height/2,1,1).data))""")
        print(n,a,b)
        if n<6: assert a[0]>180 and a[1]<100
        else: assert a[0]<40 and b[0]>210
        p.click('#next')
    check(7)
    expect(p.locator('.textLayer')).to_contain_text('Καλημέρα')
    assert any(w.url.endswith('pdf.worker.min.mjs') for w in p.workers)
    print(p.viewport_size,p.evaluate('[innerWidth,innerHeight,performance.memory.usedJSHeapSize]'))

with sync_playwright() as pw,tempfile.TemporaryDirectory() as profile:
    hashes=lambda:[hashlib.sha256(p.read_bytes()).digest() for p in sorted(fixtures.glob('*.pdf'))]
    before=hashes()
    args=['--window-position=0,0','--window-size=1280,850','--host-resolver-rules=MAP * ~NOTFOUND']
    if not component: args+=['--disable-extensions-except='+str(root),'--load-extension='+str(root)]
    ctx=pw.chromium.launch_persistent_context(profile,executable_path='/usr/bin/chromium' if component else os.getenv("CHROME_PATH"),channel=None if component or os.getenv("CHROME_PATH") else "chromium",headless=component,offline=True,no_viewport=True,args=args,timeout=12000)
    issues=[]
    ctx.on('weberror',lambda e:issues.append(str(e.error)))
    ctx.on('console',lambda m:issues.append(m.text[:150]) if m.type=='error' or any(token in m.text for token in ['fake worker','WebAssembly','Content Security Policy']) else None)
    ctx.on('request',lambda r:issues.append(r.url) if '.wasm' in r.url else None)
    ctx.on('console',lambda m:print(m.type,m.text[:240]) if m.type in ['error','warning'] else None)
    ctx.on('request',lambda r:issues.append(r.url) if r.url.startswith(('http:','https:')) and not r.url.startswith('https://fixture.invalid/') else None)
    original=ctx.pages[0]
    if component:
        def serve(route):
            path=root/route.request.url.split('/',3)[3]
            if not path.is_file(): return route.abort()
            route.fulfill(path=path,content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream',headers={'Content-Security-Policy':json.loads((root/'manifest.json').read_text())['content_security_policy']['extension_pages']})
        ctx.route('https://fixture.invalid/**',serve)
        p=original
        p.goto('https://fixture.invalid/index.html')
    else:
        toolbar(original)
        for _ in range(30):
            if len(ctx.pages)>1: break
            original.wait_for_timeout(100)
        p=ctx.pages[-1]
        p.wait_for_url('chrome-extension://*/index.html')
        assert not original.is_closed()
    exercise(p)
    assert hashes()==before and not issues,issues
    ctx.close()
