"""Optional local launcher; Python 3 standard library only."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import threading,webbrowser,os
root=Path(__file__).resolve().parent
handler=partial(SimpleHTTPRequestHandler,directory=str(root))
for port in range(8080,8101):
 try:
  server=ThreadingHTTPServer(('127.0.0.1',port),handler)
  break
 except OSError:
  continue
else:raise SystemExit('No free local port in 8080-8100')
url=f'http://127.0.0.1:{port}/'
print(f'BART ENERGY DEMO\n{url}\nKeep this window open. Ctrl+C to stop.')
if not os.getenv('BART_NO_OPEN'):threading.Timer(.4,lambda:webbrowser.open(url)).start()
try:server.serve_forever()
except KeyboardInterrupt:server.server_close()
