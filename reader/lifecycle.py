"""Five same-path, persistent-profile upgrades per shard. Only synthetic marks."""
from endurance import launch,load,identity,archive,sha,fixtures,issues
from playwright.sync_api import sync_playwright,expect
from pathlib import Path
from zipfile import ZipFile
import tempfile,shutil,sys

shard=int(sys.argv[1])
golden=Path('../Sign-All-foundation-unpacked.zip')
assert sha(golden.read_bytes())=='a68c46969962f5a4a39f86ca504caa922df8bb4233f0a9ceffb6a9d61a9c0851'
with sync_playwright() as pw:
    for i in range(5):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            extension=folder/'extension'
            profile=folder/'profile'
            with ZipFile(golden) as z:z.extractall(extension)
            ctx,p=launch(pw,str(profile),extension)
            url=p.url
            load(p,'fields.pdf','prior')
            p.click('#sign')
            p.check('#remember')
            p.once('dialog',lambda d:d.accept(f'Synthetic {shard}/{i}'))
            p.click('#typed')
            p.click('#cancel')
            mark=p.evaluate("localStorage.getItem('sign-all.signature')")
            assert mark.startswith('data:image/png')
            ctx.close()
            # Same install path and profile, changed package only.
            shutil.rmtree(extension)
            with ZipFile(archive) as z:z.extractall(extension)
            for restart in range(3):
                ctx,p=launch(pw,str(profile),extension)
                assert p.url==url
                expect(p.locator('#identity')).to_have_text('Identity')
                expect(p.locator('#signedDownload')).to_be_hidden()
                assert p.evaluate("localStorage.getItem('sign-all.signature')")==mark
                assert p.evaluate('localStorage.length')==1
                source=load(p,'fields.pdf',f'profile-{restart}')
                expect(p.locator('.mark')).to_have_count(0)
                if restart==2:
                    p.click('#sign')
                    p.click('#forget')
                    p.locator('#signature form button').click()
                    assert p.evaluate('localStorage.length')==0
                else:
                    identity(p,f'Fixture {shard}/{i}/{restart}')
                    p.click('#secure')
                    expect(p.locator('#intent')).to_be_visible()
                    if restart==1:p.click('#approve')
                    # Close with an active credential or just after explicit approval.
                    # No automatic Download is ever permitted.
                    assert not p.evaluate('sessionStorage.length')
                ctx.close()
                assert source==(fixtures/'fields.pdf').read_bytes()
                assert not issues
            print('UPGRADE',shard,i,'one upgrade and two restarts passed',flush=True)
