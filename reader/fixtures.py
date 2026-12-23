"""Generate synthetic PDFs outside the checkout."""
from pathlib import Path
import fitz
root = Path('/tmp/sign-all-tests')
root.mkdir(exist_ok=True)
for n in [1,10,100]:
    with fitz.open() as doc:
        for i in range(n):
            page = doc.new_page(width=420,height=600)
            page.insert_text((50,80), f"Sample page {i+1}", fontsize=20)
            page.draw_rect((50,110,150,210),fill=(1,0,0))
            page.set_cropbox(fitz.Rect(10,20,410,580))
            page.set_rotation(90*(i%4))
        data=doc.tobytes(no_new_id=True)
        (root/f'{n}.pdf').write_bytes(data)
        with fitz.open(stream=data,filetype='pdf') as check:
            assert len(check)==n
            for i,p in enumerate(check):
                assert p.rotation==90*(i%4) and p.get_text().strip()==f'Sample page {i+1}'
(root/'broken.pdf').write_bytes(b'%PDF-broken')
