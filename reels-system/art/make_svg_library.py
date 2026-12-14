# Code-drawn SVG asset library (our own art, MIT with repo). No external assets.
import os
ROOT=os.path.join(os.path.dirname(__file__),'svg')
INK='#1A1714';CREAM='#FFFDF6';YEL='#EDBD2E';RED='#C8402A';PINK='#F2A7A7'
def mascot(pose):
    arms={'wave':('<path d="M70 250 L20 170" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="18" cy="160" r="26" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK),
                  '<path d="M330 250 L385 320" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="390" cy="330" r="24" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK)),
          'point':('<path d="M70 260 L25 330" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="22" cy="340" r="24" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK),
                   '<path d="M330 240 L420 215" stroke="%s" stroke-width="34" stroke-linecap="round"/><path d="M420 215 l38 -8 -30 30z" fill="%s" stroke="%s" stroke-width="6"/>'%(INK,YEL,INK)),
          'celebrate':('<path d="M70 240 L15 140" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="14" cy="130" r="26" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK),
                       '<path d="M330 240 L390 140" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="392" cy="130" r="26" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK)),
          'think':('<path d="M70 260 L40 350" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="38" cy="360" r="24" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK),
                   '<path d="M330 260 L285 185" stroke="%s" stroke-width="34" stroke-linecap="round"/><circle cx="282" cy="178" r="24" fill="%s" stroke="%s" stroke-width="7"/>'%(INK,CREAM,INK))}
    a,b=arms[pose]
    mouth='<path d="M170 168 Q200 196 230 168 Q200 182 170 168" fill="%s"/>'%INK
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 480">
<g stroke-linejoin="round">
<g stroke="{YEL}" stroke-width="9" stroke-linecap="round"><path d="M200 6v22M150 18l12 20M250 18l-12 20M128 52l22 8M272 52l-22 8"/></g>
<circle cx="200" cy="72" r="34" fill="{YEL}" stroke="{INK}" stroke-width="7"/>
<path d="M188 96h24M190 108h20" stroke="{INK}" stroke-width="7"/>
{a}{b}
<rect x="82" y="118" width="236" height="118" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>
<circle cx="82" cy="177" r="20" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
<circle cx="318" cy="177" r="20" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
<circle cx="158" cy="168" r="15" fill="{INK}"/><circle cx="242" cy="168" r="15" fill="{INK}"/>
<circle cx="132" cy="196" r="16" fill="{PINK}"/><circle cx="268" cy="196" r="16" fill="{PINK}"/>
{mouth}
<rect x="96" y="248" width="208" height="150" rx="12" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>
<rect x="112" y="264" width="82" height="72" fill="{YEL}" stroke="{INK}" stroke-width="6"/>
<rect x="206" y="264" width="82" height="72" fill="{RED}" stroke="{INK}" stroke-width="6"/>
<rect x="112" y="348" width="82" height="34" fill="{RED}" stroke="{INK}" stroke-width="6"/>
<rect x="206" y="348" width="82" height="34" fill="{YEL}" stroke="{INK}" stroke-width="6"/>
<path d="M150 398v42M250 398v42" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>
</g></svg>'''
for p in ['wave','point','celebrate','think']:
    open(f'{ROOT}/mascot/paper_robot_{p}.svg','w').write(mascot(p))
props={
'star':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><path d="M100 8l26 58 63 7-47 43 13 62-55-32-55 32 13-62L11 73l63-7z" fill="{YEL}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></svg>',
'bulb':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 240"><g stroke="{YEL}" stroke-width="10" stroke-linecap="round"><path d="M100 4v26M34 30l18 20M166 30l-18 20M14 92h28M158 92h28"/></g><circle cx="100" cy="104" r="62" fill="{YEL}" stroke="{INK}" stroke-width="8"/><path d="M78 158h44M82 178h36M88 198h24" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></svg>',
'scissors':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 200"><g fill="none" stroke="{INK}" stroke-width="12"><circle cx="52" cy="52" r="30"/><circle cx="52" cy="148" r="30"/><path d="M76 68 L220 160M76 132 L220 40"/></g><circle cx="128" cy="100" r="10" fill="{RED}"/></svg>',
'chart_up':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200"><path d="M20 180h220M20 180V20" stroke="{INK}" stroke-width="8"/><rect x="48" y="118" width="36" height="62" fill="{RED}"/><rect x="104" y="86" width="36" height="94" fill="{YEL}" stroke="{INK}" stroke-width="5"/><rect x="160" y="44" width="36" height="136" fill="#2E7D5B"/><path d="M40 130 L120 84 L196 34" fill="none" stroke="{INK}" stroke-width="9"/><path d="M196 34l-30 2 16 24z" fill="{INK}"/></svg>',
'phone':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 280"><rect x="14" y="8" width="132" height="264" rx="24" fill="{INK}"/><rect x="28" y="34" width="104" height="196" rx="8" fill="{CREAM}"/><circle cx="80" cy="252" r="11" fill="{YEL}"/><rect x="44" y="58" width="72" height="18" fill="{YEL}"/><rect x="44" y="92" width="52" height="14" fill="#CFC6B4"/><rect x="44" y="120" width="64" height="14" fill="#CFC6B4"/><rect x="44" y="156" width="72" height="34" rx="17" fill="{RED}"/></svg>',
'magnifier':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220"><circle cx="92" cy="92" r="70" fill="#BFE3F0" fill-opacity=".65" stroke="{INK}" stroke-width="14"/><path d="M146 146 L206 206" stroke="{RED}" stroke-width="30" stroke-linecap="round"/></svg>',
'train':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220"><rect x="30" y="40" width="260" height="110" rx="26" fill="#2E7D5B" stroke="{INK}" stroke-width="8"/><rect x="52" y="62" width="52" height="42" fill="{CREAM}"/><rect x="122" y="62" width="52" height="42" fill="{CREAM}"/><rect x="192" y="62" width="52" height="42" fill="{YEL}"/><rect x="30" y="118" width="260" height="18" fill="{YEL}"/><circle cx="86" cy="172" r="24" fill="{INK}"/><circle cx="234" cy="172" r="24" fill="{INK}"/><path d="M10 204h300" stroke="{INK}" stroke-width="8" stroke-dasharray="26 14"/></svg>',
'bill_torn':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 220"><path d="M20 20h110l-14 30 20 26-18 30 16 28-20 30 14 36H20z" fill="{CREAM}" stroke="{INK}" stroke-width="7"/><path d="M280 20H170l14 30-20 26 18 30-16 28 20 30-14 36h108z" fill="{CREAM}" stroke="{INK}" stroke-width="7"/><path d="M44 58h58M44 92h44M198 58h58M212 92h44" stroke="#CFC6B4" stroke-width="12"/></svg>',
'rocket':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280"><path d="M100 6c42 38 52 96 38 150H62C48 102 58 44 100 6z" fill="{CREAM}" stroke="{INK}" stroke-width="8"/><circle cx="100" cy="92" r="26" fill="#BFE3F0" stroke="{INK}" stroke-width="7"/><path d="M62 140l-38 58 40-12M138 140l38 58-40-12" fill="{RED}" stroke="{INK}" stroke-width="7"/><path d="M82 168h36l-18 66z" fill="{YEL}" stroke="{INK}" stroke-width="6"/></svg>',
'gear':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><g fill="{YEL}" stroke="{INK}" stroke-width="6"><path d="M88 8h24l6 28 26-12 17 17-20 21 28 8v24l-28 8 20 21-17 17-26-12-6 28H88l-6-28-26 12-17-17 20-21-28-8V70l28-8-20-21 17-17 26 12z"/></g><circle cx="100" cy="100" r="34" fill="{CREAM}" stroke="{INK}" stroke-width="7"/></svg>'}
for k,v in props.items(): open(f'{ROOT}/props/{k}.svg','w').write(v)
scenes={
'halftone_cream':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#F6EFE3"/><defs><pattern id="d" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="5" fill="{YEL}"/></pattern></defs><circle cx="920" cy="180" r="300" fill="url(#d)" opacity=".55"/><circle cx="120" cy="1180" r="260" fill="url(#d)" opacity=".4"/></svg>',
'burst_yellow':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="{YEL}"/><g fill="#F6EFE3" opacity=".5">' + ''.join(f'<path d="M540 675 L{540+900*__import__("math").cos(a):.0f} {675+900*__import__("math").sin(a):.0f} L{540+900*__import__("math").cos(a+0.16):.0f} {675+900*__import__("math").sin(a+0.16):.0f}z"/>' for a in [i*0.52 for i in range(12)]) + '</g></svg>',
'noir_board':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#211D18"/><g stroke="{RED}" stroke-width="5" opacity=".8"><path d="M140 240 L520 420 L900 260M520 420 L360 820 L820 900"/></g><g fill="{CREAM}"><rect x="70" y="150" width="180" height="130" transform="rotate(-5 160 215)"/><rect x="820" y="170" width="180" height="130" transform="rotate(4 910 235)"/><rect x="250" y="760" width="200" height="140" transform="rotate(3 350 830)"/><rect x="720" y="830" width="200" height="140" transform="rotate(-4 820 900)"/></g><g fill="{RED}"><circle cx="160" cy="165" r="13"/><circle cx="910" cy="185" r="13"/><circle cx="350" cy="775" r="13"/><circle cx="820" cy="845" r="13"/></g></svg>'}
for k,v in scenes.items(): open(f'{ROOT}/scenes/{k}.svg','w').write(v)
print('svg assets:',sum(len(f) for _,_,f in os.walk(ROOT)))
