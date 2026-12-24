"""Test-only loopback OCSP transport and independent DER checks. No browser access."""
from datetime import datetime,timezone,timedelta
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection,RemoteDisconnected
from threading import Thread
from cryptography import x509
from cryptography.x509 import ocsp
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
from policy import issue

issuer=issue('Offline test issuer',301)
leaf=issue('Offline test subject',302,issuer)
query=ocsp.OCSPRequestBuilder().add_certificate(leaf[1],issuer[1],hashes.SHA256()).build()
encoded=query.public_bytes(serialization.Encoding.DER)
now=datetime.now(timezone.utc).replace(microsecond=0)
responses={}
for mode in ['revoked','good','stale','unknown']:
    state=getattr(ocsp.OCSPCertStatus,mode.upper() if mode!='stale' else 'GOOD')
    data=(ocsp.OCSPResponseBuilder().add_response(cert=leaf[1],issuer=issuer[1],algorithm=hashes.SHA256(),
        cert_status=state,this_update=now-timedelta(hours=1),
        next_update=now+timedelta(minutes=-1 if mode=='stale' else 10),
        revocation_time=now-timedelta(hours=2) if mode=='revoked' else None,revocation_reason=None)
        .responder_id(ocsp.OCSPResponderEncoding.HASH,issuer[1]).sign(issuer[0],hashes.SHA256()))
    responses[mode]=data.public_bytes(serialization.Encoding.DER)

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_POST(self):
        assert self.path=='/check' and int(self.headers['Content-Length'])==len(encoded)
        assert self.rfile.read(len(encoded))==encoded
        if self.server.mode=='offline':
            self.close_connection=True
            return
        data=responses[self.server.mode]
        self.send_response(200)
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

def check(port,consent):
    if not consent:return 'declined'
    conn=HTTPConnection('127.0.0.1',port,timeout=2)
    try:
        conn.request('POST','/check',encoded,{'Content-Type':'application/ocsp-request'})
        result=conn.getresponse()
        assert result.status==200 and int(result.getheader('Content-Length'))<=65536
        response=ocsp.load_der_ocsp_response(result.read(65536))
        assert response.response_status==ocsp.OCSPResponseStatus.SUCCESSFUL
        issuer[1].public_key().verify(response.signature,response.tbs_response_bytes,padding.PKCS1v15(),response.signature_hash_algorithm)
        assert query.serial_number==response.serial_number and query.issuer_name_hash==response.issuer_name_hash and query.issuer_key_hash==response.issuer_key_hash
        if not response.this_update_utc<=now<response.next_update_utc:return 'stale'
        return response.certificate_status.name.lower()
    except RemoteDisconnected:return 'indeterminate'
    finally:conn.close()

with HTTPServer(('127.0.0.1',0),Handler) as server:
    Thread(target=server.serve_forever,daemon=True).start()
    try:
        assert check(server.server_port,False)=='declined'
        for i in range(50):
            server.mode=list(responses)[i%4]
            assert check(server.server_port,True)==server.mode
            server.mode='offline'
            assert check(server.server_port,True)=='indeterminate'
    finally:server.shutdown()
print('Loopback harness only: 50 OCSP responses, 50 disconnects and denied consent passed')
