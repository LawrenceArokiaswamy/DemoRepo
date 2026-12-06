"""Runs cinematic-skill's fetch_commons.py with fixes for this environment:
- Wikimedia's resized images come from thumb.wikimedia.org (not allowed here); the same files are
  served by upload.wikimedia.org, so those requests go there (standard 1920 px size).
- API lookups and downloads wait patiently when Wikimedia rate-limits (HTTP 429) instead of
  crashing, because a crash loses the progress that fetch_commons only saves at the end.
usage: python fetch.py get --project ."""
import importlib.util, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from urllib.parse import urlsplit, urlunsplit

FETCH = '/home/user/moh4696/cinematic-skill/skills/cinematic-film/scripts/fetch_commons.py'
spec = importlib.util.spec_from_file_location('fetch_commons', FETCH)
fc = importlib.util.module_from_spec(spec); spec.loader.exec_module(fc)


def patient(open_fn):
    for attempt in range(8):
        try:
            time.sleep(6)
            return open_fn()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < 7:
                wait = 60 * (attempt + 1)
                print(f'  rate-limited, waiting {wait}s', flush=True); time.sleep(wait); continue
            raise


def api(**params):
    params.update(format='json', formatversion='2')
    req = urllib.request.Request(fc.API + '?' + urllib.parse.urlencode(params), headers={'User-Agent': fc.UA})
    def go():
        with urllib.request.urlopen(req, timeout=40) as r:
            return json.loads(r.read())
    return patient(go)


def upload_url(url):
    u = urlsplit(url)
    if u.netloc != 'thumb.wikimedia.org':
        return url
    return urlunsplit(('https', 'upload.wikimedia.org', re.sub(r'/\d+px-', '/1920px-', u.path), '', ''))


def download(url, dst):
    req = urllib.request.Request(upload_url(url), headers={'User-Agent': fc.UA})
    def go():
        with urllib.request.urlopen(req, timeout=180) as r:
            dst.write_bytes(r.read())
    patient(go)


fc.api, fc.download = api, download
sys.argv = [FETCH] + sys.argv[1:]
fc.main()
