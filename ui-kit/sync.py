#!/usr/bin/env python3
"""Vendor the local UI kit into sibling repositories. Run from any directory.
python ui-kit/sync.py --workspace /path/to/checkouts [--check]
"""
from pathlib import Path
import argparse,json,os,re,sys
p=argparse.ArgumentParser();p.add_argument('--workspace',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--check',action='store_true');args=p.parse_args()
source=Path(__file__).resolve().parent;tokens=json.loads((source/'tokens.json').read_text())
def mix(a,b,t):
 x,y=[[int(c[i:i+2],16) for i in (1,3,5)] for c in (a,b)]
 return '#'+''.join('%02x'%round(p+(q-p)*t) for p,q in zip(x,y))
def palette(g,i,s,o,light=False):
 """Every shade comes from the pair: g is the ground, i the ink, s the signal colour, o the ink on it."""
 v={'bg':g,'text':i,'text-2':mix(g,i,.92),'muted':mix(g,i,.74),'faint':mix(g,i,.66),'line':mix(g,i,.16),'field':mix(g,i,.11),'field-hover':mix(g,i,.18),'track':mix(g,i,.24),'card':g,
  'accent':s,'accent-ink':o,'signal':s,'signal-ink':o,'fill':s,'thumb':i,'off':mix(g,i,.24),'knob-off':mix(g,i,.7),'on':s,'knob-on':o,'sel-bg':s,'sel-text':o,'check':mix(g,i,.45),'ok':s,
  'warn':'#8a4b00' if light else '#ffcf7a','warn-bg':mix(g,'#8a4b00' if light else '#ffcf7a',.14)}
 v.update({'soft':v['field'],'chip':v['field'],'bar':g,'fg':i,'dim':v['muted'],'brand':s,'brand-strong':s,'accent-2':s,'shadow':'none'})
 return ''.join('--'+k+':'+x+';' for k,x in v.items())
def stylesheet(app,fonts):
 c=tokens['apps'][app]
 # Light is the same pair turned over: the pale ink becomes the paper.
 light=palette(mix(c['ink'],'#ffffff',.45),c['ground'],c['ground'],c['ink'],True)
 return ('/* vkardin UI '+tokens['version']+', '+app+'. Source: video-glow/ui-kit. */\n:root:not([data-theme]),:root[data-theme=cinema]{'+palette(c['ground'],c['ink'],c['signal'],c['on-signal'])+'color-scheme:dark}\n@media(prefers-color-scheme:light){:root:not([data-theme]){'+light+'color-scheme:light}}\n'
  +(source/'components.css').read_text().replace('FONTS/',fonts))
js=(source/'controls.js').read_text()
targets={'video-glow':'extension','leveler':'extension/shared','video-drift':'extension/shared','snapt':'extension/src','uni-homebot':'homebot/web/static'}
errors=[]
for repo,directory in targets.items():
 root=args.workspace/repo
 if not root.is_dir():continue
 dest=root/directory
 for name,data in [('family-ui.css',stylesheet(repo,'/static/ui-fonts/' if repo=='uni-homebot' else 'ui-fonts/')),('family-ui.js',js)]:
  path=dest/name
  if args.check:
   if not path.exists() or path.read_text()!=data:errors.append(str(path))
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(data)
 for font in sorted((source/'fonts').iterdir()):
  path=dest/'ui-fonts'/font.name
  if args.check:
   if not path.exists() or path.read_bytes()!=font.read_bytes():errors.append(str(path))
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(font.read_bytes())
 if args.check:continue
 htmlroot=root/('extension' if repo in ['video-glow','leveler','video-drift'] else 'extension/src' if repo=='snapt' else 'homebot/web/static')
 for path in htmlroot.rglob('*.html'):
  if path.name=='offscreen.html':continue
  text=path.read_text()
  if repo=='uni-homebot':text=text.replace('src="family-ui.js"','src="/static/family-ui.js"').replace('href="family-ui.css"','href="/static/family-ui.css"')
  text=re.sub(r'<html(?![^>]*data-family-app)',f'<html data-family-app="{repo}"',text,count=1)
  rel=Path(os.path.relpath(dest,path.parent)).as_posix();rel='' if rel=='.' else rel+'/'
  if repo=='uni-homebot':rel='/static/'
  if 'family-ui.css' not in text:text=text.replace('</head>',f'<link rel="stylesheet" href="{rel}family-ui.css">\n</head>',1)
  if 'family-ui.js' not in text:
   script=f'<script src="{rel}family-ui.js"></script>\n'
   if '<script' in text:text=text.replace('<script',script+'<script',1)
   else:text=text.replace('</head>',script+'</head>',1)
  path.write_text(text)
if errors:sys.exit('UI copies differ: '+', '.join(errors))
print('UI kit '+tokens['version']+': '+('verified' if args.check else 'synchronized'))
