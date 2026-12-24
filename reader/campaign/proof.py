"""Test-only certificates generated in memory. No private files."""
import base64,json,secrets,subprocess,tempfile,sys,hashlib
from datetime import datetime,timezone,timedelta
from pathlib import Path
from io import BytesIO
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.serialization import pkcs12
from cryptography.hazmat.primitives.asymmetric import rsa
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import validate_pdf_signature
from pyhanko_certvalidator import ValidationContext

def identity(i):
    key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    name=x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME,f'Fixture {i}')])
    now=datetime.now(timezone.utc)
    cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name)
          .public_key(key.public_key()).serial_number(i)
          .not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=1))
          .add_extension(x509.KeyUsage(True,True,False,False,False,False,False,None,None),critical=True)
          .sign(key,hashes.SHA256()))
    password=secrets.token_hex(24)
    pfx=pkcs12.serialize_key_and_certificates(b'fixture',key,cert,None,serialization.BestAvailableEncryption(password.encode()))
    pem=cert.public_bytes(serialization.Encoding.PEM)+key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.BestAvailableEncryption(password.encode()))
    return dict(pem=base64.b64encode(pem).decode(),password=password,pfx=base64.b64encode(pfx).decode())

def check(path,count,expected=True):
    raw=path.read_bytes()
    signatures=PdfFileReader(BytesIO(raw)).embedded_signatures
    assert len(signatures)==count
    for sig in signatures:
        status=validate_pdf_signature(sig,signer_validation_context=ValidationContext(trust_roots=[sig.signer_cert],allow_fetching=False))
        print(sig.field_name,status.summary(),status.coverage)
        assert (status.valid and status.intact)==expected
    proc=subprocess.run(['pdfsig','-nocert',str(path)],capture_output=True,text=True)
    result=proc.stdout
    assert proc.returncode in ((0,) if expected else (0,1)),proc.returncode
    assert result.count('Signature is Valid.')==(count if expected else 0),result
    if not expected: assert result.count('Digest Mismatch')+result.count('Signature is Invalid')==count,result
    print(path.name, hashlib.sha256(raw).hexdigest())

if __name__=='__main__':
    root=Path('/tmp/sign-all-tests')
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(sys.argv[1] if len(sys.argv)>1 else tmp)
        out.mkdir(exist_ok=True)
        subprocess.run(['node','credentials.mjs'],input=json.dumps([identity(3)]),text=True,check=True)
        subprocess.run(['node','proof.mjs',root/'fields.pdf',out],input=json.dumps([identity(1),identity(2)]),text=True,check=True)
        check(out/'1.pdf',1)
        check(out/'2.pdf',2)
        raw=(out/'2.pdf').read_bytes()
        assert raw.startswith((out/'1.pdf').read_bytes())
        assert b'Original' in raw
        (out/'changed.pdf').write_bytes(raw.replace(b'Original',b'Modified',1))
        check(out/'changed.pdf',2,False)
