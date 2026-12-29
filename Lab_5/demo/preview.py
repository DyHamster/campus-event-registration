"""Local viewer for Lab 5. Run in the API container's network namespace."""
import http.client
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = Path(__file__).with_name("index.html").read_bytes()
HOST = '127.0.0.1:8085'


class Preview(BaseHTTPRequestHandler):
    def handle_request(self):
        if self.headers.get("Host") != HOST or self.headers.get('Origin') not in (None,'http://'+HOST):
            self.send_error(403)
            return
        if self.path == '/' and self.command=='GET':
            return self.reply(200,PAGE,'text/html; charset=utf-8')
        if not self.path.startswith('/v1/'):
            self.send_error(404)
            return
        data=self.rfile.read(int(self.headers.get('Content-Length', '0')))
        headers={'Content-Type':'application/json'}
        if self.headers.get('Authorization'):
            headers['Authorization']=self.headers['Authorization']
        if self.path=='/v1/auth/login' and self.command=='POST':
            account=json.loads(data)['username']
            if account not in ('demo_admin','demo_student'):
                self.send_error(403)
                return
            data=json.dumps({'username':account,'password':os.environ[account.upper()]}).encode()
        conn=http.client.HTTPConnection('127.0.0.1',8080,timeout=10)
        try:
            conn.request(self.command,self.path,data,headers)
            r=conn.getresponse()
            self.reply(r.status,r.read(),'application/json; charset=utf-8')
        finally:
            conn.close()

    def reply(self,status,data,media):
        self.send_response(status)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Type',media)
        if status!=204:
            self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    do_GET=do_POST=do_PATCH=do_DELETE=handle_request


ThreadingHTTPServer(('0.0.0.0',8085),Preview).serve_forever()
