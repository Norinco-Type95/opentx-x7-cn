# Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
"""Run with python3 verify.py /path/to/build, from a writable output directory."""
from preview import *
import hashlib

fw=(root/'firmware.bin').read_bytes()
assert 0x8184 < len(fw) <= 512*1024
assert fw[0x8184:].startswith(b'opentx-x7-2.3.15-CN (1004ef7c)')
for off in (0,0x8000):
 sp,pc=struct.unpack_from('<II',fw,off)
 assert sp==0x20020000 and pc&1 and 0x8000000+off<pc<0x8000000+(0x8000 if not off else len(fw))
print('OpenTX 2.3.15-CN / Q X7 ACCST')
print('Flash bytes',len(fw),'available',524288-len(fw))
print('SHA256',hashlib.sha256(fw).hexdigest())
# Compare the table byte strides with the EN-based executable.
tr=Path(__file__).resolve().parents[1]/'zh_CN.txt'
data=dict(l.split(' ',1) for l in tr.read_text('utf-8').splitlines() if l and not l.startswith('#'))
han=sorted(set(c for v in data.values() for c in v if ord(c)>127))
def encode(text):
 result=bytearray()
 for c in text:
  if ord(c)<128:result.append(ord(c))
  else:
   i=han.index(c)
   result.extend([0xe0+(i>>6),0x80+(i&63)])
 return result
def flashstr(key):
 n='STR_'+key
 size=elf.get_section_by_name('.symtab').get_symbol_by_name(n)[0]['st_size']
 off=sym[n]-0x8000000
 return fw[off:off+size-1]
count=0
for k,v in data.items():
 if '|' not in v or k=='POT_MODES':continue # POT_MODES is inlined, no STR symbol
 b=flashstr(k)
 stride=b[0]
 expected=b''.join(encode(s).ljust(stride,b'\0') for s in v.split('|'))
 assert expected==b[1:],k
 count+=1
assert flashstr('MMMINV')==bytes([3])+b'---INV'
print(len(data),'dictionary entries;',len(han),'glyphs at each size;',count,'fixed-width option tables checked')
u=init()
for size in (8,12):
 u.mem_write(sym['cnLarge'],bytes([int(size==12)]))
 addr=0x2001a000
 for i,c in enumerate(han):
  u.mem_write(addr,bytes(encode(c))+b'\0')
  assert call(u,'getTextWidth',addr,2,0)==size
  call(u,'lcdClear')
  call(u,'lcdDrawSizedText(int, int, char const*, unsigned char, unsigned long)',2,12,addr,2,0)
  assert any(u.mem_read(sym['displayBuf'],1024)),(c,size)
 # truncated token and stray second byte, next byte is unmapped
 for c in [0xe0,0x88]:
  u.mem_write(0x2001ffff,bytes([c]))
  assert 0<call(u,'getTextWidth',0x2001ffff,1,0)<=6
  call(u,'lcdDrawSizedText(int, int, char const*, unsigned char, unsigned long)',1,15,0x2001ffff,1,0)
print('Both font sizes rendered. Truncated token and stray continuation handled.')
total=0
for key in settings:
 name='menu'+key
 u=newPage(name)
 pics=[]; prev=-1; positions=[]
 def pos():
  return val(u,'menuVerticalPosition'),val(u,'menuHorizontalPosition',1)
 p=page(u,name,ENTRY)
 for i in range(256):
  if pos() in positions:break
  positions.append(pos())
  offset=val(u,'menuVerticalOffset')
  if offset-prev>=3 or not pics:pics.append(p);prev=offset
  last=p
  p=page(u,name,NEXT)
 assert pos()==positions[0],name
 for x in reversed(positions):
  page(u,name,PREVIOUS)
  assert pos()==x,(name,x,pos())
 if pics[-1]!=last:pics.append(last)
 total+=len(positions)
 print(key,len(positions),'cursor positions, forward and reverse OK',flush=True)
 sheet(pics,key+'.png',min(4,len(pics)),2)
print(len(settings),'settings screens,',total,'cursor positions')
for n in range(1,6):
 for i in range(n):
  u,items=popup(n)
  renderPopup(u,PREVIOUS)
  assert val(u,'popupMenuOffset')+val(u,'popupMenuSelectedItem',1)==n-1
  renderPopup(u,NEXT)
  assert val(u,'popupMenuOffset')+val(u,'popupMenuSelectedItem',1)==0
  for j in range(i):renderPopup(u,NEXT)
  assert renderPopup(u,ENTER)==sym[items[i]],(i,n,items[i])
  assert not val(u,'popupMenuItemsCount')
print('1 to 5 popup entries: 15 action selections and wrap-around OK')
u=newPage('menuRadioCalibration')
images=[page(u,'menuRadioCalibration',ev) for ev in [ENTRY,ENTER,ENTER]]
for title,text in [('THROTTLEWARN','THROTTLENOTIDLE'),('FAILSAFEWARN','NO_FAILSAFE')]:
 call(u,'drawAlertBox',sym['STR_'+title],sym['STR_'+text],sym['STR_PRESSANYKEYTOSKIP'])
 images.append(screen(u))
call(u,'lcdClear')
call(u,'drawMessageBox',sym['STR_CONFIRMRESET'])
images.append(screen(u))
sheet(images,'alerts.png')
print('UI emulation only. No USB, physical controls, RF or flight tests.')

