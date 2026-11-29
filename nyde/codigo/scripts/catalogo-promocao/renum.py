import re
s = open('cat.html').read()
s = s.replace('font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#9A9994;margin-top:12px">',
              'font-size:19px;letter-spacing:.12em;text-transform:uppercase;color:#9A9994;margin-top:12px;white-space:nowrap">')
secs = s.split('<section class="pg"')
out = [secs[0]]
for i, sec in enumerate(secs[1:], start=1):
    sec = re.sub(r'(<div class="ft"[^>]*><img src="img/nyde-logo-[a-z]+\.png"><span>)\d\d(</span>)',
                 lambda m: f'{m.group(1)}{i:02d}{m.group(2)}', sec)
    out.append(sec)
open('cat.html', 'w').write('<section class="pg"'.join(out))
print('ok')
