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

from PIL import Image, ImageCms
from io import BytesIO
import struct
# One generic JBIG2 region with Group 4 coding from Pillow.
def jbig2():
    bitmap=Image.new('1',(64,64),0)
    bitmap.paste(1,(0,0,32,64))
    buf=BytesIO()
    bitmap.save(buf,'TIFF',compression='group4')
    tiff=Image.open(buf)
    start=tiff.tag_v2[273][0]
    payload=buf.getvalue()[start:start+tiff.tag_v2[279][0]]
    def segment(i,t,b):
        return struct.pack('>IBBBI',i,t,0,1,len(b))+b
    return segment(1,48,struct.pack('>IIIIBH',64,64,0,0,0,0))+segment(2,38,struct.pack('>IIIIBB',64,64,0,0,0,1)+payload)+segment(3,49,b'')

with fitz.open() as doc:
    for kind in ['PNG','JPEG','JPEG2000','CMYK','ICC','JBIG2']:
        p=doc.new_page(width=200,height=200)
        im=Image.new('RGB',(64,64),'red')
        buf=BytesIO()
        im.save(buf,'PNG' if kind in ['CMYK','ICC','JBIG2'] else kind)
        ref=p.insert_image(fitz.Rect(0,0,200,200),stream=buf.getvalue())
        if kind in ['JPEG2000','JBIG2','ICC','CMYK']:
            ref2=doc.get_new_xref()
            doc.update_object(ref2,doc.xref_object(ref))
            doc.update_stream(ref2,im.tobytes())
            resources=int(doc.xref_get_key(p.xref,'Resources')[1].split()[0])
            key=p.get_images()[0][7]
            doc.xref_set_key(resources,'XObject/'+key,f'{ref2} 0 R')
            if kind=='ICC':
                profile=doc.get_new_xref()
                doc.update_object(profile,'<< /N 3 >>')
                doc.update_stream(profile,ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
                doc.xref_set_key(ref2,'ColorSpace',f'[/ICCBased {profile} 0 R]')
            if kind=='CMYK':
                doc.update_stream(ref2,im.convert('CMYK').tobytes())
                doc.xref_set_key(ref2,'ColorSpace','/DeviceCMYK')
            if kind in ['JPEG2000','JBIG2']:
                doc.update_stream(ref2,jbig2() if kind=='JBIG2' else buf.getvalue(),compress=False)
                doc.xref_set_key(ref2,'Filter','/JBIG2Decode' if kind=='JBIG2' else '/JPXDecode')
                if kind=='JBIG2':
                    doc.xref_set_key(ref2,'BitsPerComponent','1')
                    doc.xref_set_key(ref2,'ColorSpace','/DeviceGray')
    p=doc.new_page(width=200,height=200)
    p.insert_text((20,50),'Καλημέρα',fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',fontname='Greek')
    (root/'codecs.pdf').write_bytes(doc.tobytes())
with fitz.open(root/'codecs.pdf') as doc:
    for p in doc:
        pix=p.get_pixmap()
        a,b=pix.pixel(50,100),pix.pixel(150,100)
        print(p.number,a,b)
        if p.number<5: assert a[0]>180 and a[1]<100
        elif p.number==5: assert a!=b
        else: assert 'Καλημέρα' in p.get_text()

Image.new('RGB',(120,60),'green').save(root/'mark.png')
with fitz.open(root/'10.pdf') as doc:
    p=doc[0]
    w=fitz.Widget()
    w.field_name='Reference'
    w.field_type=fitz.PDF_WIDGET_TYPE_TEXT
    w.field_value='Original'
    w.rect=fitz.Rect(35,390,190,420)
    p.add_widget(w)
    p.add_text_annot((20,340),'Keep this')
    doc.save(root/'fields.pdf')
    doc.save(root/'locked.pdf',encryption=fitz.PDF_ENCRYPT_AES_256,user_pw='synthetic',owner_pw='test-only')

# Ephemeral test-only identity. No keys saved to disk.
from datetime import datetime, timedelta, timezone
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from asn1crypto import keys, x509 as asn_x509
from pyhanko.sign import signers,fields
from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter
from pyhanko_certvalidator.registry import SimpleCertificateStore
key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
name=x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME,'Synthetic fixture')])
now=datetime.now(timezone.utc)
cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name)
      .public_key(key.public_key()).serial_number(42)
      .not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=1))
      .sign(key,hashes.SHA256()))
der=serialization.Encoding.DER
signer=signers.SimpleSigner(asn_x509.Certificate.load(cert.public_bytes(der)),
    keys.PrivateKeyInfo.load(key.private_bytes(der,serialization.PrivateFormat.PKCS8,serialization.NoEncryption())),
    SimpleCertificateStore())
writer=IncrementalPdfFileWriter(BytesIO((root/'1.pdf').read_bytes()))
fields.append_signature_field(writer,fields.SigFieldSpec('Certificate'))
unsigned=BytesIO()
writer.write(unsigned)
(root/'unsigned.pdf').write_bytes(unsigned.getvalue())
signed=signers.sign_pdf(IncrementalPdfFileWriter(BytesIO(unsigned.getvalue())),
    signers.PdfSignatureMetadata(field_name='Certificate'),signer=signer)
(root/'signed.pdf').write_bytes(signed.getvalue())

from reportlab.pdfgen import canvas
form=canvas.Canvas(str(root/'common.pdf'),pagesize=(420,600),invariant=1)
form.drawString(35,550,'Registration')
fields=form.acroForm
fields.textfield(name='Name',x=40,y=460,width=180,height=26,value='Taylor')
fields.checkbox(name='Accepted',x=40,y=400,checked=False)
for i,v in enumerate(['A','B']):
    fields.radio(name='Plan',value=v,x=40+i*70,y=340,selected=i==0)
fields.choice(name='City',x=40,y=260,options=['Oslo','Lima'],value='Oslo',fieldFlags='combo')
form.save()
with fitz.open(root/'common.pdf') as doc:
    p=doc[0]
    p.add_text_annot((250,350),'Preserve')
    doc.save(root/'registration.pdf')
with fitz.open(root/'registration.pdf') as doc:
    ref=int(doc.xref_get_key(doc.pdf_catalog(),'AcroForm')[1].split()[0])
    doc.xref_set_key(ref,'XFA','(synthetic)')
    doc.save(root/'xfa.pdf')

with fitz.open(root/'codecs.pdf') as doc:
    doc.select([2])
    ref=doc[0].get_images()[0][0]
    doc.update_stream(ref,b'not a valid jpeg2000 stream',compress=False)
    doc.xref_set_key(ref,'Filter','/JPXDecode')
    doc.save(root/'bad-image.pdf')
