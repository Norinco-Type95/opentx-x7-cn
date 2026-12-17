# Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
"""Run unmodified Thumb menu code from the compiled ELF under Unicorn."""
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_MODE_MCLASS,UC_HOOK_MEM_INVALID
from unicorn.arm_const import *
from elftools.elf.elffile import ELFFile
from PIL import Image, ImageOps
from pathlib import Path
import os,sys,struct,subprocess
root=Path(sys.argv[1] if len(sys.argv)>1 else 'cn')
elf=ELFFile((root/'firmware.elf').open('rb'))
sym={}
for l in subprocess.check_output(['arm-none-eabi-nm','-C',str(root/'firmware.elf')],text=True).splitlines():
 if len(l)<10:continue
 try:a=int(l[:8],16)
 except:continue
 name=l[11:]
 sym[name]=a
 sym.setdefault(name.split('(')[0],a)
ret=0x807fff0
def init():
 u=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
 for base,size in [(0x8000000,0x80000),(0x20000000,0x20000),(0x40000000,0x30000),(0xe000e000,0x2000)]:u.mem_map(base,size)
 for seg in elf.iter_segments():
  if seg['p_type']=='PT_LOAD':u.mem_write(seg['p_vaddr'],seg.data())
 u.hook_add(UC_HOOK_MEM_INVALID,lambda u,t,a,n,*args:print('unmapped',hex(a),hex(u.reg_read(UC_ARM_REG_PC))))
 # No physical SPI LCD is attached. Skip only the contrast write in emulation.
 from unicorn import UC_HOOK_CODE
 a=sym['lcdSetContrast']
 u.hook_add(UC_HOOK_CODE,lambda u,*args:u.reg_write(UC_ARM_REG_PC,u.reg_read(UC_ARM_REG_LR)),begin=a,end=a)
 return u
def call(u,name,*args):
 u.reg_write(UC_ARM_REG_SP,0x2001ff00)
 u.reg_write(UC_ARM_REG_LR,ret|1)
 for i,v in enumerate(args):
  if i<4:u.reg_write(UC_ARM_REG_R0+i,v)
  else:u.mem_write(0x2001ff00+4*(i-4),struct.pack('<I',v))
 u.emu_start(sym[name]|1,ret,count=4000000)
 if u.reg_read(UC_ARM_REG_PC)!=ret:raise RuntimeError('timeout '+name+' '+hex(u.reg_read(UC_ARM_REG_PC)))
 return u.reg_read(UC_ARM_REG_R0)
def screen(u):
 buf=u.mem_read(sym['displayBuf'],1024)
 pic=Image.new('L',(128,64))
 pic.putdata([0 if buf[x+y//8*128]&(1<<(y%8)) else 255 for y in range(64) for x in range(128)])
 return pic
def val(u,k,n=2):return int.from_bytes(u.mem_read(sym[k],n),'little')
def newPage(name):
 u=init()
 call(u,'generalDefault')
 call(u,'modelDefault',0)
 call(u,'loadCurves')
 # The mixer task normally initializes these before the screen is drawn.
 u.mem_write(sym['safetyCh'],struct.pack('<h',-4096)*32)
 u.mem_write(sym['menuHandlers'],struct.pack('<I',sym[name]|1))
 u.mem_write(sym['g_rtcTime'],struct.pack('<I',1797496200))
 return u
def page(u,name,ev):
 call(u,'lcdClear')
 call(u,name,ev)
 assert val(u,'cnLarge',1)==0 and val(u,'cnTable',1)==0
 return screen(u)
def sheet(pics,path,cols=3,zoom=3):
 pic=Image.new('L',(cols*132+4,((len(pics)+cols-1)//cols)*68+4),150)
 for i,p in enumerate(pics):pic.paste(p,(4+(i%cols)*132,4+(i//cols)*68))
 pic=ImageOps.colorize(pic,'#10222c','#c2d8c7')
 pic.resize((pic.width*zoom,pic.height*zoom),0).save(path)

ENTRY, NEXT, PREVIOUS, ENTER = 0xbf, 0xde00, 0xdf00, 0x22
settings = ['RadioSetup','ModelSetup','RadioHardware','ModelTelemetry','ModelDisplay','ModelHeli','ModelFlightModeOne','ModelLogicalSwitchOne','ModelMixOne','ModelGVarOne','ModelSensor','ModelLimitsOne','ModelExpoOne']
def popup(n=5):
 name='menuModelSelect'
 u=newPage(name)
 page(u,name,ENTRY)
 items=['STR_'+key+'_MODEL' for key in ['SELECT','BACKUP','COPY','MOVE','DELETE']][:n]
 u.mem_write(sym['popupMenuItemsCount'],bytes([len(items)]))
 u.mem_write(sym['popupMenuItems'],struct.pack('<'+'I'*n,*[sym[i] for i in items]))
 return u,items
def renderPopup(u,ev=0):
 page(u,'menuModelSelect',0)
 r=call(u,'runPopupMenu',ev)
 assert val(u,'cnLarge',1)==0 and val(u,'cnTable',1)==0
 return r
if __name__=='__main__':
 pics={}
 for key in settings+['RadioVersion','ModelExposAll','ModelMixAll','ModelCurvesAll','ChannelsView','ModelLimits','ModelSelect','ModelSpecialFunctions','RadioTrainer','ModelFlightModesAll']:
  name='menu'+key
  u=newPage(name)
  p=page(u,name,ENTRY)
  print(name,'row',val(u,'menuVerticalPosition'),'ink',p.histogram()[0])
  assert 0 < p.histogram()[0] < 8192
  pics[key]=p
 u,items=popup()
 renderPopup(u)
 pics['Actions']=screen(u)
 sheet(list(pics.values()),'preview.png')
 sheet([pics[k] for k in ['RadioSetup','ModelSetup','Actions','ModelMixOne','ModelMixAll','ChannelsView','ModelCurvesAll','RadioVersion']],'overview.png',2,4)
