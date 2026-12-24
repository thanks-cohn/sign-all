"""Run as its own installed session. Every counted case must finish all assertions."""
import hashlib,json,os,random,sys,tempfile,time,zipfile,statistics,shutil
from pathlib import Path
from collections import Counter
from test import toolbar,fixtures,root
from playwright.sync_api import sync_playwright,expect
from campaign.proof import check
from concurrent.futures import ThreadPoolExecutor
import fitz

seed=int(sys.argv[1])
rng=random.Random(seed)
samples=[]
clean_heap=[]
issues=[]
counts=Counter()
sha=lambda data:hashlib.sha256(data).hexdigest()
archive=next(root.parent.glob('Certified-*.zip'))
digest=sha(archive.read_bytes())
originals={f:sha(f.read_bytes()) for f in fixtures.glob('*.pdf')}
pool=ThreadPoolExecutor(1)

def launch(pw,profile,install):
    ctx=pw.chromium.launch_persistent_context(profile,headless=False,no_viewport=True,offline=True,
        executable_path=os.environ['CHROME_PATH'],args=['--window-position=0,0','--window-size=1280,850',
            '--host-resolver-rules=MAP * ~NOTFOUND','--disable-extensions-except='+str(install),'--load-extension='+str(install)])
    ctx.on('weberror',lambda e:issues.append('page error'))
    ctx.on('console',lambda m:issues.append('console error') if m.type=='error' or 'WebAssembly' in m.text or 'fake worker' in m.text else None)
    ctx.on('request',lambda r:issues.append('remote or WASM') if r.url.startswith(('http:','https:')) or '.wasm' in r.url else None)
    initial=ctx.pages[0]
    toolbar(initial)
    for _ in range(50):
        if len(ctx.pages)>1:break
        initial.wait_for_timeout(100)
    p=ctx.pages[-1]
    p.wait_for_url('chrome-extension://*/index.html')
    assert initial!=p and not initial.is_closed()
    p.set_default_timeout(15000)
    return ctx,p

def load(p,src,label):
    data=(fixtures/src).read_bytes() if isinstance(src,str) else src
    p.set_input_files('#file',{'name':label+'.pdf','mimeType':'application/pdf','buffer':data})
    expect(p.locator('#name')).to_have_text(label+'.pdf')
    expect(p.locator('.sheet canvas')).to_be_visible()
    return data

def identity(p,label):
    p.click('#identity')
    p.fill('#localName',label)
    p.click('#createLocal')
    expect(p.locator('#identityInfo')).to_contain_text('Unlocked',timeout=30000)
    p.locator('#vault form button').click()

def download(p,selector):
    with p.expect_download() as dl:p.locator(selector).click()
    return dl.value.path().read_bytes()

def report(p,data,n,expected):
    p.click('#verify')
    expect(p.locator('#verdict')).to_contain_text(expected)
    info=json.loads(download(p,'#report'))
    assert info['sha256']==sha(data) and info['size']==len(data)
    assert len(info['signatures'])==n and info['identity']=='unverified'
    assert info['signatures'][-1]['revisionSHA256']==sha(data)
    p.locator('#review form button').click()

def sign(p,label,raw,n):
    identity(p,label)
    p.click('#secure')
    p.locator('#intent form button').click()
    p.click('#secure')
    p.click('#approve')
    expect(p.locator('#name')).to_contain_text('-signed'*n+'.pdf',timeout=30000)
    expect(p.locator('#edit')).to_be_hidden()
    expect(p.locator('#identity')).to_have_text('Identity')
    result=download(p,'#signedDownload')
    assert p.locator('#staged').text_content()==sha(result)
    assert result.startswith(raw) and result==download(p,'#signedDownload')
    report(p,result,n,'intact signed ranges')
    pool.submit(check,PathForCheck(result),n).result()
    return result

def PathForCheck(data):
    path=fixtures.parent/'signature-check.pdf'
    path.write_bytes(data)
    return path

def roundtrip(p,label,second):
    load(p,'fields.pdf',label)
    p.click('#forms')
    p.get_by_label('Reference').fill(label)
    p.click('#applyFields')
    expect(p.locator('#name')).to_contain_text('Unsaved')
    for button in ['#text','#typed']:
        if button=='#typed':p.click('#sign')
        p.once('dialog',lambda d:d.accept(label))
        p.click(button)
    expect(p.locator('.mark')).to_have_count(2)
    p.click('#undo')
    expect(p.locator('.mark')).to_have_count(1)
    p.click('#sign')
    p.click('#date')
    expect(p.locator('.mark')).to_have_count(2)
    data=download(p,'#save')
    first=sign(p,label,data,1)
    out=sign(p,label+'B',first,2) if second else first
    n=2 if second else 1
    with fitz.open(stream=out,filetype='pdf') as doc:
        page=doc[0]
        assert 'Sample page 1' in page.get_text() and len(page.get_images())>=2
        assert next(page.annots()).info['content']=='Keep this'
        assert any(w.field_name=='Reference' and w.field_value==label for w in page.widgets())
    load(p,out,'reopened-'+label)
    expect(p.locator('#edit')).to_be_hidden()
    expect(p.locator('#secure')).to_be_hidden()
    report(p,out,n,'intact signed ranges')
    # Change only the synthetic file's declared minor version, preserving length.
    assert out.startswith(b'%PDF-1.')
    changed=out[:7]+(b'6' if out[7:8]!=b'6' else b'7')+out[8:]
    load(p,changed,'changed-'+label)
    report(p,changed,n,'invalid')
    pool.submit(check,PathForCheck(changed),n,False).result()
    counts.update({'sign':n,'interop':n,'tamper':1,'form':1,'visual':1,'undo':1,'annotation':1,'reopen':1,'multi':n-1})

def pages(p,label):
    load(p,'10.pdf',label)
    ids=list(range(1,11))
    dest=rng.randint(2,9)
    for action,arg in [('move',str(dest)),('remove',None),('extract','1-3'),('merge',None)]:
        p.click('#pages')
        if action=='merge':
            with p.expect_file_chooser() as picker:p.click('#merge')
            picker.value.set_files(fixtures/'1.pdf')
            ids.append(1)
        else:
            p.once('dialog',lambda d:d.accept(arg) if arg else d.accept())
            p.click('#'+action)
            if action=='move':ids.insert(dest-1,ids.pop(0))
            elif action=='remove':ids.pop(0)
            else:ids=ids[:3]
        expect(p.locator('#name')).to_contain_text('Unsaved')
        data=download(p,'#save')
        with fitz.open(stream=data,filetype='pdf') as doc:
            assert [page.get_text().strip() for page in doc]==[f'Sample page {i}' for i in ids]
    p.click('#pages')
    p.click('#split')
    for i,order in enumerate([ids[:1],ids[1:]]):
        with p.expect_download() as dl:p.locator('#parts a').nth(i).click()
        with fitz.open(dl.value.path()) as doc:
            assert [page.get_text().strip() for page in doc]==[f'Sample page {i}' for i in order]
    p.locator('#organize form button').click()
    counts['structure']+=1

def cycle(p,kind,label):
    if kind in ('single','multi'):roundtrip(p,label,kind=='multi')
    elif kind=='structure':pages(p,label)
    elif kind=='tabs':
        load(p,'10.pdf',label)
        identity(p,label)
        other=p.context.new_page()
        other.goto(p.url)
        other.bring_to_front()
        expect(other.locator('#identity')).to_have_text('Identity')
        expect(p.locator('#identity')).to_have_text('Identity')
        other.close()
        p.bring_to_front()
        counts['switch']+=1
    elif kind=='recover':
        p.set_input_files('#file',fixtures/'broken.pdf')
        expect(p.locator('footer')).to_contain_text('Cannot open')
        load(p,'1.pdf',label)
    elif kind=='locked':
        data=load(p,'signed.pdf',label)
        expect(p.locator('#edit')).to_be_hidden()
        report(p,data,1,'intact signed ranges')
    elif kind=='scan':
        load(p,'codecs.pdf',label)
        p.fill('#jump',str(rng.randint(1,6)))
        p.press('#jump','Enter')
        expect(p.locator('.sheet canvas')).to_be_visible()
    else:
        load(p,rng.choice(['10.pdf','100.pdf']),label)
        p.locator('.textLayer span').first.click(click_count=3)
        assert 'Sample' in p.evaluate('getSelection().toString()')
        target=rng.randint(2,9)
        p.fill('#query',f'page {target}')
        p.click('#find')
        expect(p.locator('#jump')).to_have_value(str(target))
        before=p.inner_text('#zoom')
        p.click('#plus')
        expect(p.locator('#zoom')).not_to_have_text(before)
        counts['read']+=1
    assert not p.evaluate('localStorage.length || sessionStorage.length')
    assert not issues,issues
    assert all(sha(f.read_bytes())==d for f,d in originals.items())

def summary():
    times=sorted(x['ms'] for x in samples)
    heaps=[x['heap'] for x in samples]
    return dict(seed=seed,cycles=len(samples),sha256=digest,counts=dict(counts),p50=statistics.median(times),
        p95=times[int(len(times)*.95)],heap=[min(heaps),max(heaps)],clean_heap=clean_heap,issues=issues)

if __name__=='__main__':
    plan=['multi']*6+['single']*6+['structure']*6+['tabs']*6+['locked']*16+['recover']*12+['scan']*12+['read']*48
    rng.shuffle(plan)
    with sync_playwright() as pw,tempfile.TemporaryDirectory() as profile:
        ctx,p=launch(pw,profile,root)
        p.evaluate("""()=>{window.stalls=[];new PerformanceObserver(l=>stalls.push(...l.getEntries().map(e=>e.duration))).observe({type:'longtask'})}""")
        cdp=ctx.new_cdp_session(p)
        for i,kind in enumerate(plan):
            start=time.monotonic()
            print(seed,i,kind,flush=True)
            cycle(p,kind,f'S{seed}N{i}')
            assert sha(archive.read_bytes())==digest
            samples.append(dict(case=kind,ms=round(1000*(time.monotonic()-start)),heap=p.evaluate('performance.memory.usedJSHeapSize')))
            if (i+1)%16==0:
                # Standardize the resident document outside timed cycles.
                load(p,'1.pdf','cleanup'+str(i))
                p.wait_for_timeout(200)
                cdp.send('HeapProfiler.collectGarbage')
                clean_heap.append(cdp.send('Runtime.getHeapUsage')['usedSize'])
            Path(f'../build/metrics-{seed}.json').write_text(json.dumps(dict(summary=summary(),cycles=samples)))
        print('RESULT',json.dumps(summary()),'stalls',p.evaluate('[stalls.length,Math.max(0,...stalls)]'))
        ctx.close()
