# Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
from preview import *
# Use independent ELF sessions. Both versions use the same simulated inputs.
keys=['ModelMixAll','ChannelsView','ModelExpoOne','RadioTrainer']
def show(k):
 name='menu'+k
 u=newPage(name)
 if k=='ChannelsView':
  u.mem_write(sym['channelOutputs'],struct.pack('<8h',-1024,-256,340,938,-75,500,0,180))
 call(u,'lcdClear')
 call(u,name,ENTRY)
 return screen(u)
if len(sys.argv)==2:
 for k in keys:show(k).save('prior-'+k+'.png')
else:
 pics=[]
 for k in keys:
  pics.append(Image.open('prior-'+k+'.png'))
  pics.append(show(k))
 sheet(pics,'comparison.png',2,3)
