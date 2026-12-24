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
    assert any(w.url.endswith('/launch.js') for w in original.context.service_workers)
    for offset in [115,156,95,136,175,198,105,125,145,165,185,215]:
        for event in [X.KeyPress,X.KeyRelease]: xtest.fake_input(d,event,9)
        d.sync()
        original.wait_for_timeout(150)
        click(1280-offset,65)
        ImageGrab.grab().crop((680,0,1280,650)).save('/tmp/menu.png')
        data=subprocess.check_output(['tesseract','/tmp/menu.png','stdout','--psm','11','tsv'],text=True)
        print('menu',offset,' '.join(r['text'] for r in csv.DictReader(io.StringIO(data),delimiter='\t'))[:150])
        for row in csv.DictReader(io.StringIO(data),delimiter='\t'):
            if 'sign-' in row['text'].lower() and int(row['top'])>80:
                click(int(row['left'])+685,int(row['top'])+5)
                return
    raise AssertionError('Sign-All toolbar item unavailable')

def exercise(p):
    p.set_default_timeout(10000)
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
    assert any(w.url.endswith('worker.js') for w in p.workers)
    print(p.viewport_size,p.evaluate('[innerWidth,innerHeight,performance.memory.usedJSHeapSize]'))
    import fitz
    def save(name):
        with p.expect_download() as dl:p.click('#save')
        out=fixtures.parent/name
        dl.value.save_as(out)
        return fitz.open(out)
    def drag(x,y,dx,dy):
        p.mouse.move(x,y)
        p.mouse.down()
        p.mouse.move(x+dx,y+dy,steps=8)
        p.mouse.up()
        p.wait_for_timeout(80)
    def upload(button):
        previous=p.locator('.mark').count()
        with p.expect_file_chooser() as fc:p.click(button)
        fc.value.set_files(fixtures/'mark.png')
        expect(p.locator('.mark')).to_have_count(previous+1)
        expect(p.locator('.selected')).to_be_visible()
    def type_mark(button):
        p.once('dialog',lambda dialog:dialog.accept('Example'))
        p.click(button)
    def preserved(doc):
        assert len(doc)==10 and 'Sample page 1' in doc[0].get_text()
        page=doc[0]
        w=next(page.widgets())
        assert w.field_value=='Original' and not w.field_flags&1
        assert next(page.annots()).info['content']=='Keep this'
        assert page.get_pixmap().pixel(90,130)[0]>200
    load('fields.pdf')
    type_mark('#text')
    p.click('#delete')
    expect(p.locator('.mark')).to_have_count(0)
    p.click('#undo')
    expect(p.locator('.mark')).to_have_count(1)
    p.click('#cancel')
    expect(p.locator('.mark')).to_have_count(0)
    p.locator('.textLayer span').first.click(click_count=3)
    p.click('#highlight')
    expect(p.locator('.mark').first).to_be_visible()
    p.click('#ink')
    box=p.locator('.sheet').bounding_box()
    drag(box['x']+30,box['y']+210,70,20)
    type_mark('#text')
    m=p.locator('.selected').bounding_box()
    drag(m['x']+4,m['y']+4,20,65)
    expected=[]
    for n in range(1,5):
        if n>1:
            p.click('#next')
            check(n)
        if n==3:
            prev=p.inner_text('#zoom')
            p.click('#plus')
            expect(p.locator('#zoom')).not_to_have_text(prev)
        upload('#image')
        m=p.locator('.selected').bounding_box()
        drag(m['x']+8,m['y']+8,25,-25)
        handle=p.locator('.selected i').bounding_box()
        drag(handle['x']+6,handle['y']+6,15,9)
        moved=p.locator('.selected').bounding_box()
        assert moved['width']>m['width']+10 and moved['x']>m['x']+20
        sheet=p.locator('.sheet').bounding_box()
        expected.append([(moved[k]-sheet[k]+moved[d]/2)/sheet[d] for k,d in [('x','width'),('y','height')]])
    with save('edits.pdf') as doc:
        preserved(doc)
        for i,(x,y) in enumerate(expected):
            pix=doc[i].get_pixmap()
            color=pix.pixel(int(x*pix.width),int(y*pix.height))
            assert color[1]>90 and color[0]<30,(i,color)
        assert len(doc[0].get_images())>=4
        page=doc[0]
        for i,im in enumerate(page.get_image_info()[:3]):
            pixels=page.get_pixmap(clip=fitz.Rect(im['bbox']))
            colors=zip(*[pixels.samples[j::3] for j in range(3)])
            if i==0: assert any(r>215 and b<200 for r,g,b in colors)
            else: assert any(b>r+45 for r,g,b in colors)
    with save('twice.pdf') as doc:
        preserved(doc)
        assert len(doc[0].get_images())>=4
    print('Edit round trip passed')
    def inspect_file(name,expected):
        p.click('#verify')
        expect(p.locator('#verdict')).to_contain_text(expected)
        with p.expect_download() as download:p.click('#report')
        report=json.loads(download.value.path().read_bytes())
        assert report['sha256']==hashlib.sha256((fixtures/name).read_bytes()).hexdigest()
        assert report['anchors']=='none' and report['identity']=='unverified'
        p.locator('#review form button').click()
        return report
    load('signed.pdf')
    assert len(inspect_file('signed.pdf','intact signed ranges')['signatures'])==1
    expect(p.locator('#edit')).to_be_hidden()
    p.set_input_files('#file',fixtures/'locked.pdf')
    expect(p.locator('footer')).to_contain_text('Cannot open')
    expect(p.locator('#edit')).to_be_hidden()
    load('unsigned.pdf')
    inspect_file('unsigned.pdf','unsigned fields')
    expect(p.locator('#edit')).to_be_visible()
    load('fields.pdf')
    p.click('#sign')
    pad=p.locator('#pad').bounding_box()
    drag(pad['x']+30,pad['y']+25,150,46)
    p.click('#drawn')
    expect(p.locator('.selected')).to_be_visible()
    assert not p.evaluate('localStorage.length')
    p.click('#delete')
    p.click('#undo')
    for n,button in enumerate(['typed','import','initials','date'],2):
        p.click('#next')
        check(n)
        p.click('#sign')
        if n==3: upload('#import')
        elif n==5:p.click('#date')
        else:type_mark('#'+button)
        expect(p.locator('.selected')).to_be_visible()
        if n==3:
            p.click('#rotateMark')
            p.wait_for_function("document.querySelector('.selected').offsetHeight>document.querySelector('.selected').offsetWidth")
            m=p.locator('.selected').bounding_box()
            drag(m['x']+4,m['y']+4,28,12)
            h=p.locator('.selected i').bounding_box()
            drag(h['x']+6,h['y']+6,10,6)
    with save('visual.pdf') as doc:
        preserved(doc)
        for i in range(5):
            page=doc[i]
            assert len(page.get_images())==1
            box=fitz.Rect(page.get_image_info()[0]['bbox'])*page.rotation_matrix
            assert page.rect.contains(box)
            if i==2:assert box.height>box.width and box.x0+box.width/2>page.rect.width/2
            pixels=page.get_pixmap(clip=box)
            assert min(pixels.samples)<150
    assert not p.evaluate('localStorage.length')
    p.click('#sign')
    p.check('#remember')
    type_mark('#typed')
    p.click('#cancel')
    p.click('#sign')
    p.click('#reuse')
    expect(p.locator('.selected')).to_be_visible()
    p.click('#sign')
    p.click('#forget')
    p.locator('#signature form button').click()
    assert not p.evaluate('localStorage.length')
    p.click('#cancel')
    print('Signing and refusal checks passed')
    p.click('#pages')
    p.click('#turn')
    expect(p.locator('footer')).to_contain_text('plain PDF')
    load('10.pdf')
    upload('#image')
    p.click('#pages')
    expect(p.locator('footer')).to_contain_text('pending marks')
    with save('before.pdf') as doc: assert doc[0].get_images()
    def pages(op,value=None):
        p.click('#pages')
        if value:
            p.once('dialog',lambda d:d.accept(value) if d.type=='prompt' else d.accept())
        if op=='merge':
            with p.expect_file_chooser() as fc:p.click('#merge')
            fc.value.set_files(fixtures/'1.pdf')
        else:p.click('#'+op)
        expect(p.locator('#name')).to_contain_text('Unsaved')
    def order(doc,ids):
        assert len(doc)==len(ids)
        for i,num in enumerate(ids):
            assert doc[i].get_text().strip()=='Sample page '+str(num)
    pages('turn')
    with save('turned.pdf') as doc:
        order(doc,range(1,11))
        assert doc[0].rotation==90 and doc[0].get_images()
    pages('move','3')
    with save('moved.pdf') as doc:
        order(doc,[2,3,1,*range(4,11)])
        assert doc[2].get_images() and not doc[0].get_images()
    pages('remove','yes')
    with save('removed.pdf') as doc:
        order(doc,[3,1,*range(4,11)])
        assert doc[1].get_images()
    pages('extract','1-3')
    with save('extracted.pdf') as doc:
        order(doc,[3,1,4])
        assert doc[1].get_images()
    pages('merge')
    with save('merged.pdf') as doc:
        order(doc,[3,1,4,1])
        assert doc[1].get_images() and not doc[3].get_images()
    p.click('#pages')
    p.click('#split')
    for i,ids in enumerate([[3],[1,4,1]]):
        with p.expect_download() as dl:p.locator('#parts a').nth(i).click()
        with fitz.open(dl.value.path()) as doc:
            order(doc,ids)
            if i:assert doc[0].get_images()
    p.locator('#organize form button').click()
    print('Page tools passed')
    load('xfa.pdf')
    expect(p.locator('#edit')).to_be_hidden()
    load('registration.pdf')
    p.click('#forms')
    p.get_by_label('Name',exact=True).fill('Morgan')
    p.get_by_label('Accepted').check()
    p.get_by_label('Plan').select_option('B')
    p.get_by_label('City').select_option('Lima')
    p.click('#applyFields')
    expect(p.locator('#name')).to_contain_text('Unsaved')
    with save('filled.pdf') as doc:
        page=doc[0]
        assert 'Registration' in page.get_text()
        widgets=list(page.widgets())
        assert [w.field_value for w in widgets]==['Morgan','Yes','Off','B','Lima'],[w.field_value for w in widgets]
        assert all(not w.field_flags&1 for w in widgets)
        assert next(page.annots()).info['content']=='Preserve'
        with fitz.open(fixtures/'registration.pdf') as before:
            for w in widgets:
                assert page.get_pixmap(clip=w.rect).samples!=before[0].get_pixmap(clip=w.rect).samples,w.field_name
        widgets[0].field_value='Again'
        widgets[0].update()
        with fitz.open(stream=doc.tobytes(),filetype='pdf') as reopened:
            assert next(reopened[0].widgets()).field_value=='Again'
    p.click('#forms')
    expect(p.get_by_label('Name',exact=True)).to_have_value('Morgan')
    p.locator('#fields form button').click()
    print('Form state, appearance and editability passed')
    def create_identity(name):
        p.click('#identity')
        p.fill('#localName',name)
        p.click('#createLocal')
        expect(p.locator('#identityInfo')).to_contain_text('Unlocked',timeout=20000)
        expect(p.locator('#identityInfo')).to_contain_text(name)
        assert not p.evaluate('localStorage.length')
        p.locator('#vault form button').click()
    create_identity('Session fixture')
    p.click('#identity')
    p.click('#lock')
    expect(p.locator('#identityInfo')).to_have_text('Locked')
    p.locator('#vault form button').click()
    load('fields.pdf')
    create_identity('First fixture')
    p.click('#secure')
    p.locator('#intent form button').click()
    expect(p.locator('#signedDownload')).to_be_hidden()
    p.click('#secure')
    p.click('#approve')
    expect(p.locator('#signedDownload')).to_be_visible(timeout=30000)
    expect(p.locator('#edit')).to_be_hidden()
    def signed_copy(count):
        with p.expect_download() as event:p.click('#signedDownload')
        path=fixtures.parent/f'signed-{count}.pdf'
        event.value.save_as(path)
        with p.expect_download() as retry:p.click('#signedDownload')
        assert retry.value.path().read_bytes()==path.read_bytes()
        assert p.locator('#staged').text_content()==hashlib.sha256(path.read_bytes()).hexdigest()
        p.click('#verify')
        expect(p.locator('#verdict')).to_contain_text('intact signed ranges')
        result=json.loads(p.inner_text('#details'))
        assert result['sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
        assert len(result['signatures'])==count
        p.locator('#review form button').click()
        with fitz.open(path) as doc:preserved(doc)
        from campaign.proof import check
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(1) as pool:pool.submit(check,path,count).result()
        return path.read_bytes()
    first=signed_copy(1)
    create_identity('Second fixture')
    p.click('#secure')
    p.click('#approve')
    expect(p.locator('#name')).to_contain_text('-signed-signed',timeout=30000)
    expect(p.locator('#edit')).to_be_hidden()
    second=signed_copy(2)
    assert second.startswith(first)
    assert first.startswith((fixtures/'fields.pdf').read_bytes())
    p.set_input_files('#file',fixtures/'bad-image.pdf')
    expect(p.locator('footer')).to_contain_text('Image decoding incomplete')
    expect(p.locator('#edit')).to_be_hidden()
    big=fixtures.parent/'oversized.pdf'
    with big.open('wb') as f:f.truncate(51*1024**2)
    p.set_input_files('#file',big)
    expect(p.locator('footer')).to_contain_text('50 MiB')
    load('100.pdf')
    p.locator('#jump').fill('99')
    p.locator('#jump').press('Enter')
    check(99)
    for selector in ['#plus','#minus','#next','#prev']:
        p.click(selector)
    load('1.pdf')
    expect(p.locator('#count')).to_have_text('/ 1')
    expect(p.locator('#name')).to_have_text('1.pdf')
    other=p.context.new_page()
    other.goto(p.url)
    other.set_input_files('#file',fixtures/'10.pdf')
    expect(other.locator('#count')).to_have_text('/ 10')
    expect(p.locator('#count')).to_have_text('/ 1')
    other.close()
    p.bring_to_front()
    for w,h in [(1920,1080),(1280,720),(760,540)]:
        p.set_viewport_size({'width':w,'height':h})
        p.click('#fit')
        p.wait_for_timeout(300)
        assert p.evaluate('innerWidth>=document.body.scrollWidth && document.querySelector("section").clientHeight>160')
        print('Viewport',p.evaluate('[innerWidth,innerHeight]'))
    p.set_viewport_size({'width':1280,'height':720})
    if not component:
        from Xlib import display,X
        from Xlib.ext import xtest
        d=display.Display()
        def chord(key):
            for event,code in [(X.KeyPress,37),(X.KeyPress,key),(X.KeyRelease,key),(X.KeyRelease,37)]:
                xtest.fake_input(d,event,code)
            d.sync()
            p.wait_for_timeout(180)
        for count in [-2,0,2,3]:
            chord(19)
            for _ in range(abs(count)):chord(20 if count<0 else 21)
            print('Chrome zoom probe',count,p.evaluate('[devicePixelRatio,innerWidth,innerHeight]'))
            expect(p.locator('#save')).to_be_visible()
        chord(19)
    import statistics
    metrics={k:[] for k in ['open','navigate','export','heap']}
    p.evaluate("""()=>{window.stalls=[];new PerformanceObserver(list=>stalls.push(...list.getEntries().map(e=>e.duration))).observe({type:'longtask'})}""")
    for i in range(10):
        start=time.monotonic()
        load('10.pdf')
        metrics['open'].append(round((time.monotonic()-start)*1000))
        start=time.monotonic()
        p.click('#next')
        check(2)
        metrics['navigate'].append(round((time.monotonic()-start)*1000))
        p.click('#sign')
        type_mark('#typed')
        expect(p.locator('.mark')).to_have_count(1)
        start=time.monotonic()
        with save('repeat.pdf') as doc:
            metrics['export'].append(round((time.monotonic()-start)*1000))
            assert len(doc)==10 and len(doc[1].get_images())==1 and not doc[0].get_images()
            assert 'Sample page 2' in doc[1].get_text()
        expect(p.locator('.mark')).to_have_count(0)
        metrics['heap'].append(p.evaluate('performance.memory.usedJSHeapSize'))
    print('Measured cycles',json.dumps(metrics))
    print('10 cycles min/median/max', {k:[min(v),statistics.median(v),max(v)] for k,v in metrics.items()})
    print('long tasks count/max',p.evaluate('[stalls.length,Math.max(0,...stalls)]'))
    assert len(p.workers)==1
    assert not p.evaluate('localStorage.length')

if __name__=='__main__':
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
