#!/usr/bin/env python3
"""Re-download every raw file used by this project from the UN Data Portal API.

The data endpoints require a Bearer token in the Authorization header. Request one
from https://population.un.org/dataportalapi/token/index.html (it is emailed to the
address you enter), then run:

    UNPD_TOKEN=<your token> python3 fetch.py raw/

fetch_urls.txt holds the exact URL of every file, one per line; the file name in
raw/ is derived from indicator, location, variant and year range.
"""
import os, re, sys, time, urllib.request

BASE_TOKEN = os.environ.get('UNPD_TOKEN', '')
URLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fetch_urls.txt')

def name_for(url):
    m = re.search(r'indicators/(\d+)/locations/(\d+)/start/(\d+)/end/(\d+).*?(?:variants=(\d+))?$', url)
    ind, loc, y1, y2, var = m.groups()
    return 'ind%03d_loc%04d_%s_%s_%s.csv' % (int(ind), int(loc), ('M' if not var else 'v' + var), y1, y2)

def main(outdir):
    if not BASE_TOKEN:
        sys.exit('set UNPD_TOKEN to the Bearer token from the portal token form')
    os.makedirs(outdir, exist_ok=True)
    for i, url in enumerate(open(URLS).read().split(), 1):
        path = os.path.join(outdir, name_for(url))
        if os.path.exists(path):
            continue
        req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + BASE_TOKEN})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        open(path, 'wb').write(body)
        print(i, path, len(body))
        time.sleep(0.2)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'raw')
