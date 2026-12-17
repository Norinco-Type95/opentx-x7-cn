# Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
"""Q X7 CN R2. Compare headings pixel-for-pixel, scroll both ways, and test channel banks."""
from preview import *

tables = [
    ('ModelExposAll', 'MENUINPUTS', 32),
    ('ModelMixAll', 'MIXES', 32),
    ('ModelCurvesAll', 'MENUCURVES', 32),
    ('ModelLimits', 'MENULIMITS', 33),
    ('ModelSelect', 'MENUMODELSEL', 60),
    ('ModelSpecialFunctions', 'MENUCUSTOMFUNC', 64),
    ('ModelFlightModesAll', 'MENUFLIGHTMODES', 10),
    ('RadioTrainer', 'MENUTRAINER', 6),
    ('RadioSpecialFunctions', 'MENUSPECIALFUNCS', 64),
    ('ModelLogicalSwitches', 'MENULOGICALSWITCHES', 64),
    ('ModelFailsafe', 'FAILSAFESET', 8),
]
samples = {}
tails = {}
renderer = init()
renderer.mem_write(sym['cnLarge'], b'\x01')
def check_header(pic, label, full=False):
    addr = sym['STR_' + label]
    size = call(renderer,'getTextWidth',addr,0,0)
    assert 0 < size <= 128 and size % 12 == 0, (label, size)
    call(renderer,'lcdClear')
    call(renderer,'lcdDrawText(int, int, char const*, unsigned long)',64 if full else 0,0,addr,0x20 if full else 0)
    rect = (0,0,128 if full else size,12)
    expected = ImageOps.invert(screen(renderer).crop(rect))
    assert pic.crop(rect).tobytes() == expected.tobytes(),label

def position(u):
    return val(u,'menuVerticalPosition'),val(u,'menuHorizontalPosition',1)

for key, label, count in tables:
    name = 'menu'+key
    u = newPage(name)
    samples[key] = p = page(u,name,ENTRY)
    items = []
    for i in range(count):
        pos = position(u)
        assert pos[0] == i and pos not in items, (key,i,pos)
        items.append(pos)
        offset = val(u, 'menuVerticalOffset')
        assert offset == max(0,i-5),(key, i, offset)
        check_header(p, label, key=='ModelFailsafe')
        if i == count-1:
            tails[key] = page(u,name,0)
        p = page(u,name,NEXT)
    assert position(u) == items[0] and val(u,'menuVerticalOffset') == 0
    for pos in reversed(items):
        p = page(u,name,PREVIOUS)
        assert pos == position(u)
        offset = val(u,'menuVerticalOffset')
        assert 0 <= pos[0]-offset < 6
        check_header(p,label,key=='ModelFailsafe')
    print(key, count, 'items, 12px heading and both directions OK')
print(len(tables), 'tables;', sum(x[2] for x in tables), 'positions')
for key,label in [('ModelExpoOne','MENUINPUTS'),('ModelCurveOne','MENUCURVES'),
                  ('RadioFirmwareOptions','MENU_FIRM_OPTIONS'),('RadioDiagKeys','MENU_RADIO_SWITCHES'),
                  ('RadioDiagAnalogs','MENU_RADIO_ANALOGS'),('RadioTools','MENUTOOLS'),
                  ('RadioCalibration','MENUCALIBRATION')]:
    name = 'menu'+key
    u = newPage(name)
    samples[key] = p = page(u,name,ENTRY)
    check_header(p,label)
    if key == 'ModelCurveOne':
        for i in range(1,10):
            p = page(u,name,NEXT)
            assert position(u)[0] == i%9
            check_header(p,label)
        for i in range(9):
            p = page(u,name,PREVIOUS)
            assert position(u)[0] == 8-i
            check_header(p,label)
    print(key, '12px title OK')
name = 'menuChannelsView'
u = newPage(name)
p = page(u,name,ENTRY)
banks = []
for i in range(4):
    check_header(p,'CHANNELS_MONITOR',True)
    ids = p.crop((0,14,23,64))
    assert ids.tobytes() not in banks
    banks.append(ids.tobytes())
    for j in range(8):
        y = 15+6*j
        assert 0 in p.crop((0,y,23,y+5)).getdata()
        assert 0 not in p.crop((0,y+5,43,y+6)).getdata()
    p = page(u,name,NEXT)
for bank in reversed(banks):
    p = page(u,name,PREVIOUS)
    assert p.crop((0,14,23,64)).tobytes() == bank
p = page(u,name,ENTER)
check_header(p,'MIXERS_MONITOR',True)
page(u,name,ENTER)
# Simulated inputs only. These are not real transmitter settings.
u.mem_write(sym['channelOutputs'],struct.pack('<8h',-1024,-256,340,938,-75,500,0,180))
samples['ChannelsView'] = page(u,name,0)
print('Channel/mixer monitor titles, 4 x 8 banks, wrap-around and empty separator rows OK')
sheet([samples[k] for k in ['ModelExposAll','ModelMixAll','ModelCurvesAll',
       'ChannelsView','ModelLimits','ModelSelect','ModelSpecialFunctions','ModelExpoOne',
       'RadioTrainer','ModelFlightModesAll','ModelLogicalSwitches','ModelCurveOne']],
       'titles.png',cols=3,zoom=3)
sheet([tails[k] for k in ['ModelExposAll','ModelMixAll','ModelCurvesAll',
       'ModelLimits','ModelSelect','ModelSpecialFunctions','ModelFlightModesAll',
       'RadioTrainer','ModelLogicalSwitches']],'last.png',cols=3,zoom=3)
