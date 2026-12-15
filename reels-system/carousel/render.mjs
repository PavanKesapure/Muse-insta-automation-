#!/usr/bin/env node
// Paper-brand carousel renderer v4 (poster typography, pillar palettes, gradient mesh, duotone art) (full-bleed AI art, mascot, dark-drama, poster type): spec JSON -> 1080x1350 PNG slides + QA lint + contact sheet.
// Architecture informed by MIT agent skills dean9703111/ig-card-generator (DSL + lint gate
// + contact sheet + cover A/B) and idrsdev/instagram-carousel-generator (design-token JSON
// -> HTML -> PNG). Creativity layer (v2) informed by MIT design skills Dragoon0x/taste-skills
// (hierarchy/visual-audit), connerkward/ckw-design-skill (distinctive direction, anti-generic),
// wshobson/agents visual-design-foundations (type/spacing/icon systems) and carousel component
// patterns (progress bar, arrow indicators) from jeevanbavandla/instagram-carousel-skill.
// All code/templates written for this system; no upstream code copied.
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync } from 'fs';
import { dirname, join, resolve } from 'path';
import { fileURLToPath } from 'url';
import { execFileSync } from 'child_process';

const here = dirname(fileURLToPath(import.meta.url));
const tokens = JSON.parse(readFileSync(join(here, 'tokens.json'), 'utf8'));
const spec0 = JSON.parse(readFileSync(process.argv[process.argv.indexOf('--spec') + 1], 'utf8'));
const PAL = (tokens.palettes && tokens.palettes[spec0.palette]) || {};
const C = { ...tokens.colors, ...PAL }; C.tape = C.yellow + '8C';
const FONT_DIR = resolve(here, '../../assets/fonts');

const args = process.argv.slice(2);
const specPath = args[args.indexOf('--spec') + 1];
const outDir = resolve(args[args.indexOf('--out') + 1] || '.');
if (!specPath) { console.error('usage: render.mjs --spec spec.json --out dir'); process.exit(2); }
const spec = JSON.parse(readFileSync(specPath, 'utf8'));
mkdirSync(outDir, { recursive: true });

const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// **bold** -> yellow marker highlight; __word__ -> hand-circled; ~~word~~ -> red strikethrough
const rich = s => esc(s)
  .replace(/\*\*(.+?)\*\*/g, '<mark>$1</mark>')
  .replace(/__(.+?)__/g, '<span class="circled">$1</span>')
  .replace(/~~(.+?)~~/g, '<span class="strike">$1</span>')
  .replace(/\^\^(.+?)\^\^/g, '<span class="outline-word">$1</span>')
  .replace(/\^(.+?)\^/g, '<span class="script-word">$1</span>');

function chromePath() {
  const base = join(process.env.HOME, '.cache/puppeteer/chrome-headless-shell');
  for (const v of readdirSync(base)) {
    const p = join(base, v, 'chrome-headless-shell-linux64/chrome-headless-shell');
    if (existsSync(p)) return p;
  }
  throw new Error('chrome-headless-shell not found');
}
async function loadPlaywright() {
  try { return (await import('playwright-core')).chromium; }
  catch { return (await import(resolve(here, '../../video-studio/repos/paper-reel/node_modules/playwright-core/index.mjs'))).chromium; }
}

// ---- hand-drawn SVG doodles (emoji-free icon drawings) ----
const doodle = {
  spark: (x, y, s, col = C.stampRed, r = 0) => `<svg class="doodle" style="left:${x}px;top:${y}px;width:${s}px;transform:rotate(${r}deg)" viewBox="0 0 100 100"><path d="M50 2 L58 38 L96 30 L64 52 L88 84 L54 64 L42 98 L38 62 L4 72 L34 48 L10 18 L44 36 Z" fill="${col}" stroke="${C.ink}" stroke-width="4" stroke-linejoin="round"/></svg>`,
  arrow: (x, y, w, r = 0, col = C.stampRed) => `<svg class="doodle" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg)" viewBox="0 0 200 90"><path d="M8 18 C70 70 130 78 178 44" fill="none" stroke="${col}" stroke-width="9" stroke-linecap="round"/><path d="M150 22 L184 40 L156 68" fill="none" stroke="${col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  scribble: (x, y, w, col = C.ink) => `<svg class="doodle" style="left:${x}px;top:${y}px;width:${w}px" viewBox="0 0 300 40"><path d="M6 26 C60 8 110 34 160 18 C210 4 255 30 294 16" fill="none" stroke="${col}" stroke-width="8" stroke-linecap="round"/></svg>`,
  asterisk: (x, y, s, col = C.yellow, r = 12) => `<svg class="doodle" style="left:${x}px;top:${y}px;width:${s}px;transform:rotate(${r}deg);opacity:.9" viewBox="0 0 100 100"><g stroke="${col}" stroke-width="15" stroke-linecap="round"><path d="M50 6 V94"/><path d="M12 28 L88 72"/><path d="M88 28 L12 72"/></g></svg>`,
  scissors: (x, y) => `<div class="doodle" style="left:${x}px;top:${y}px;font-size:44px;transform:rotate(-8deg)">✂</div>`,
};

const fontB64 = f => readFileSync(join(FONT_DIR, f)).toString('base64');
const specDir = dirname(resolve(specPath));
const artCache = {};
const artURI = (rel) => { if (!rel) return ''; if (!artCache[rel]) {
  const fp = resolve(specDir, rel); const ext = fp.split('.').pop().toLowerCase();
  const mime = ext === 'png' ? 'image/png' : ext === 'webp' ? 'image/webp' : ext === 'svg' ? 'image/svg+xml' : 'image/jpeg';
  artCache[rel] = `data:${mime};base64,` + readFileSync(fp).toString('base64'); } return artCache[rel]; };
const css = `
@font-face{font-family:Anton;src:url(data:font/ttf;base64,${fontB64('Anton-Regular.ttf')})}
@font-face{font-family:Bebas;src:url(data:font/ttf;base64,${fontB64('BebasNeue-Regular.ttf')})}
@font-face{font-family:Archivo;src:url(data:font/ttf;base64,${fontB64('Archivo.ttf')})}
@font-face{font-family:'Noto Sans Devanagari';src:url(data:font/ttf;base64,${fontB64('NotoSansDevanagari.ttf')})}
@font-face{font-family:'Archivo Black';src:url(data:font/ttf;base64,${fontB64('ArchivoBlack-Regular.ttf')})}
@font-face{font-family:Caveat;src:url(data:font/ttf;base64,${fontB64('Caveat.ttf')});font-weight:400 700}
@font-face{font-family:'Space Grotesk';src:url(data:font/ttf;base64,${fontB64('SpaceGrotesk.ttf')});font-weight:300 700}
@font-face{font-family:'Baloo 2';src:url(data:font/ttf;base64,${fontB64('Baloo2.ttf')});font-weight:400 800}
@font-face{font-family:Hind;src:url(data:font/ttf;base64,${fontB64('Hind-Regular.ttf')});font-weight:400}
@font-face{font-family:Hind;src:url(data:font/ttf;base64,${fontB64('Hind-SemiBold.ttf')});font-weight:600}
@font-face{font-family:Hind;src:url(data:font/ttf;base64,${fontB64('Hind-Bold.ttf')});font-weight:700}
@font-face{font-family:Fraunces;src:url(data:font/ttf;base64,${fontB64('Fraunces.ttf')})}
.script-word{font-family:Caveat,'Baloo 2',cursive;font-weight:700;text-transform:none;letter-spacing:0;color:${C.stampRed};font-size:1.38em;line-height:.8;display:inline-block;transform:rotate(-3deg)}
.outline-word{color:transparent;-webkit-text-stroke:3px ${C.ink};text-shadow:none}
.poster-frame{position:absolute;inset:18px;border:5px solid ${C.ink};z-index:5;pointer-events:none}
.poster-frame::after{content:'';position:absolute;inset:7px;border:2px solid ${C.ink}66}
.grain{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:.16;mix-blend-mode:multiply;background-image:radial-gradient(${C.ink} 1px,transparent 1.2px);background-size:7px 7px}
.index-rail{position:absolute;right:27px;top:50%;transform:translateY(-50%) rotate(90deg);transform-origin:center;font-family:Bebas;font-size:26px;letter-spacing:5px;color:${C.inkSoft};z-index:5;white-space:nowrap}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:${C.cream};color:${C.ink};
 font-family:'Space Grotesk',Hind,'Noto Sans Devanagari',sans-serif;overflow:hidden;position:relative;
 background-image:radial-gradient(circle at 12% 8%,${(C.mesh||[])[0]||C.yellow}3D 0 340px,transparent 420px),radial-gradient(circle at 92% 22%,${(C.mesh||[])[1]||C.stampRed}30 0 300px,transparent 400px),radial-gradient(circle at 78% 96%,${(C.mesh||[])[2]||C.accent2||C.yellow}2B 0 360px,transparent 460px)}
body::before{content:'';position:absolute;inset:0;opacity:.45;z-index:0;
 background-image:radial-gradient(${C.ink}26 1.3px,transparent 1.4px);background-size:26px 26px}
body::after{content:'';position:absolute;inset:0;z-index:0;opacity:.55;
 background:
  radial-gradient(circle at 108% -6%, ${C.yellow}66 0 240px, transparent 245px),
  radial-gradient(circle at -12% 104%, ${C.stampRed}30 0 210px, transparent 215px)}
.ghost{position:absolute;font-family:Anton;color:transparent;-webkit-text-stroke:3px ${C.ink}2E;
 z-index:0;line-height:.85;pointer-events:none}
.halftone{position:absolute;z-index:0;opacity:.5;
 background-image:radial-gradient(${C.stampRed}88 5px,transparent 6px);background-size:30px 30px}
.ruled{position:absolute;left:0;right:0;z-index:0;opacity:.35;
 background:repeating-linear-gradient(transparent 0 63px, ${C.ink}30 63px 65px)}
.cutline{position:absolute;left:36px;right:36px;border-top:4px dashed ${C.ink}55;z-index:1}
.doodle{position:absolute;z-index:4;pointer-events:none}
.frame{position:absolute;inset:0;padding:64px 72px 56px;display:flex;flex-direction:column;z-index:2}
.progress{height:12px;border:3px solid ${C.ink};background:${C.paper};margin-bottom:30px;position:relative;z-index:3}
.progress i{display:block;height:100%;background:repeating-linear-gradient(-45deg,${C.yellow} 0 18px,${C.stampRed} 18px 24px)}
.top{display:flex;justify-content:space-between;align-items:center;z-index:3}
.handle{background:${C.ink};color:${C.cream};font-weight:700;font-size:30px;
 padding:10px 26px;border-radius:999px;letter-spacing:.5px;box-shadow:5px 5px 0 ${C.yellow}}
.count{font-family:Bebas;font-size:42px;letter-spacing:2px;color:${C.inkSoft}}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;z-index:3;padding-top:26px}
.dots{display:flex;gap:12px}.dot{width:16px;height:16px;border-radius:50%;background:${C.ink}33}
.dot.on{background:${C.stampRed};width:46px;border-radius:999px}
.swipe{font-family:Bebas;font-size:44px;letter-spacing:2px;background:${C.yellow};
 border:3px solid ${C.ink};padding:4px 20px;transform:rotate(-1.5deg);box-shadow:5px 5px 0 ${C.ink}}
.card{background:${C.paper};border:4px solid ${C.ink};padding:52px;display:flex;flex-direction:column;min-height:790px;position:relative;z-index:1;
 box-shadow:16px 16px 0 ${C.ink};
 clip-path:polygon(0 1.2%,3% 0,97% .6%,100% 2%,99.4% 98%,96% 100%,2% 99.3%,0 97%)}
.card.ink{background:${C.ink};color:${C.cream};box-shadow:16px 16px 0 ${C.yellow}}
.card.yellow{background:#FFF3C4}
.tape{position:absolute;width:240px;height:58px;background:${C.tape};top:-28px;left:50%;
 transform:translateX(-50%) rotate(-3deg);z-index:5;border-left:3px dashed ${C.ink}44;border-right:3px dashed ${C.ink}44}
.tape.corner{left:auto;right:-40px;top:26px;transform:rotate(38deg);width:190px}
.kicker{display:inline-block;background:${C.yellow};border:3px solid ${C.ink};font-weight:800;
 font-size:32px;padding:8px 22px;transform:rotate(-1.5deg);letter-spacing:1px;text-transform:uppercase;
 box-shadow:5px 5px 0 ${C.ink}}
.tab{display:inline-block;background:${C.stampRed};color:#fff;font-family:Bebas;font-size:36px;
 letter-spacing:3px;padding:6px 22px;transform:rotate(-2deg);border:3px solid ${C.ink};box-shadow:5px 5px 0 ${C.ink}}
h1{font-family:Anton,'Baloo 2','Noto Sans Devanagari',sans-serif;letter-spacing:.2px;font-weight:400;line-height:1.03;text-transform:uppercase}
mark{background:linear-gradient(transparent 52%,${C.yellow} 52%);color:inherit;padding:0 6px}
.circled{position:relative;padding:0 10px;white-space:nowrap}
.circled::after{content:'';position:absolute;inset:-6px -4px;border:6px solid ${C.stampRed};
 border-radius:50%;transform:rotate(-2deg)}
.strike{position:relative;color:${C.inkSoft}}
.strike::after{content:'';position:absolute;left:-4px;right:-4px;top:52%;height:8px;
 background:${C.stampRed};transform:rotate(-3deg);border-radius:4px}
.body{font-size:46px;line-height:1.4;letter-spacing:.1px;color:${C.inkSoft};font-weight:500}
.body b{color:${C.ink}}
.nickname{font-family:Bebas;font-size:40px;letter-spacing:3px;color:${C.stampRed};text-transform:uppercase}
.num{font-family:'Archivo Black',Anton;font-size:235px;line-height:.88;color:${C.yellow};
 -webkit-text-stroke:6px ${C.ink};text-shadow:10px 10px 0 ${C.ink}}
.stamp{display:inline-block;border:5px solid ${C.stampRed};color:${C.stampRed};font-family:Anton;
 font-size:42px;padding:10px 30px;transform:rotate(-4deg);letter-spacing:2px;border-radius:8px;
 text-transform:uppercase;background:${C.paper}CC}
.badge{position:absolute;width:230px;height:230px;z-index:6;display:flex;align-items:center;justify-content:center;text-align:center}
.badge svg{position:absolute;inset:0;width:100%;height:100%}
.badge span{position:relative;font-family:Anton;font-size:40px;line-height:1.05;color:${C.ink};
 transform:rotate(-10deg);text-transform:uppercase;padding:0 34px}
.chat{display:flex;flex-direction:column;gap:20px}
.bubble{max-width:88%;padding:24px 32px;font-size:39px;line-height:1.38;position:relative;
 border:4px solid ${C.ink};background:${C.paper};box-shadow:9px 9px 0 ${C.ink}}
.bubble.me{align-self:flex-end;background:#FFF3C4;border-radius:34px 34px 6px 34px;transform:rotate(.6deg)}
.bubble.ai{align-self:flex-start;border-radius:34px 34px 34px 6px;transform:rotate(-.6deg)}
.bubble .who{font-family:Bebas;font-size:30px;letter-spacing:3px;display:block;margin-bottom:8px}
.bubble.bad{opacity:.92}
.bubble.bad .who{color:${C.stampRed}}
.xstamp{position:absolute;right:-26px;top:-34px;font-family:Anton;font-size:64px;color:#fff;
 background:${C.stampRed};border:4px solid ${C.ink};width:96px;height:96px;border-radius:50%;
 display:flex;align-items:center;justify-content:center;transform:rotate(10deg);box-shadow:6px 6px 0 ${C.ink}}
.checkstamp{position:absolute;right:-26px;top:-34px;font-family:Anton;font-size:60px;color:${C.ink};
 background:${C.yellow};border:4px solid ${C.ink};width:96px;height:96px;border-radius:50%;
 display:flex;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:6px 6px 0 ${C.ink}}
.meter{margin-top:18px}
.meter .lbl{display:flex;justify-content:space-between;font-family:Bebas;font-size:34px;letter-spacing:2px}
.meter .bar{height:28px;border:4px solid ${C.ink};background:${C.paper};margin:8px 0 22px;overflow:hidden}
.meter .bar i{display:block;height:100%}
.meter .bar i.weak{background:repeating-linear-gradient(-45deg,${C.stampRed} 0 14px,#E88 14px 28px)}
.meter .bar i.strong{background:repeating-linear-gradient(-45deg,${C.yellow} 0 16px,#F5D76E 16px 32px)}
.flow{display:flex;align-items:stretch;gap:0;margin-top:10px}
.flow .node{flex:1;color:${C.ink};background:${C.paper};border:4px solid ${C.ink};padding:28px 20px;text-align:center;
 box-shadow:8px 8px 0 ${C.ink};font-weight:700;font-size:36px;line-height:1.25}
.flow .node.hot{background:${C.yellow};transform:rotate(-1.5deg) scale(1.04)}
.flow .arr{align-self:center;font-family:Anton;font-size:56px;padding:0 10px;color:${C.stampRed}}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:36px}
.vs .col{background:${C.paper};border:4px solid ${C.ink};padding:32px;box-shadow:10px 10px 0 ${C.ink};position:relative}
.vs .bad{transform:rotate(-1deg)}.vs .good{transform:rotate(1deg);background:#FFF6D8}
.vs h3{font-family:Anton;font-size:44px;margin-bottom:20px;text-transform:uppercase}
.vs p{font-size:38px;line-height:1.4;color:${C.inkSoft}}
.step{display:flex;gap:36px;align-items:flex-start}
.stepn{font-family:Anton;font-size:96px;background:${C.ink};color:${C.yellow};width:130px;height:130px;
 display:flex;align-items:center;justify-content:center;flex:none;transform:rotate(-3deg);box-shadow:8px 8px 0 ${C.stampRed}}
.bigstat{font-family:Anton;font-size:320px;line-height:.95;color:${C.stampRed};text-shadow:12px 12px 0 ${C.ink}}
.checkrow{display:flex;gap:26px;align-items:center;background:${C.paper};border:4px solid ${C.ink};
 padding:17px 28px;margin-bottom:17px;box-shadow:8px 8px 0 ${C.ink}}
.checkrow .box{width:58px;height:58px;border:5px solid ${C.ink};flex:none;display:flex;align-items:center;
 justify-content:center;font-family:Anton;font-size:44px;color:${C.stampRed};background:#FFF3C4;transform:rotate(-3deg)}
.checkrow p{font-size:46px;font-weight:700;color:${C.ink}}
.checkrow .n{margin-left:auto;font-family:Bebas;font-size:38px;color:${C.inkSoft};letter-spacing:2px}
.marquee{position:absolute;left:-20px;right:-20px;background:${C.ink};color:${C.yellow};
 font-family:Bebas;font-size:40px;letter-spacing:4px;padding:12px 0;transform:rotate(-1.6deg);z-index:3;
 white-space:nowrap;overflow:hidden}
/* ---- v3: full-bleed art, poster type, dark drama, mockups ---- */
.artbg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;filter:saturate(1.15) contrast(1.05)}
.artbg.pos-top{object-position:center 18%}.artbg.pos-bottom{object-position:center 82%}
.scrim-top{position:absolute;left:0;right:0;top:0;height:56%;z-index:1;
 background:linear-gradient(${C.cream}F2 0%,${C.cream}D9 55%,transparent 100%)}
.scrim-bottom{position:absolute;left:0;right:0;bottom:0;height:52%;z-index:1;
 background:linear-gradient(transparent 0%,${C.ink}CC 62%,${C.ink}F2 100%)}
.poster{font-family:Anton,'Baloo 2','Noto Sans Devanagari',sans-serif;text-transform:uppercase;line-height:.98;
 letter-spacing:.5px;text-shadow:6px 6px 0 ${C.yellow}}
.poster .hl{color:${C.stampRed};text-shadow:6px 6px 0 ${C.ink}}
.poster-light{color:${C.cream};text-shadow:7px 7px 0 ${C.stampRed}}
.starpill{display:inline-flex;align-items:center;gap:14px;background:${C.ink};color:${C.yellow};
 font-family:Bebas;font-size:44px;letter-spacing:3px;padding:10px 30px;border:4px solid ${C.ink};
 box-shadow:7px 7px 0 ${C.stampRed};transform:rotate(-1.5deg)}
.artstrip{position:relative;border:5px solid ${C.ink};box-shadow:14px 14px 0 ${C.ink};overflow:hidden;background:${C.paper}}
.artstrip img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(1.18) contrast(1.06)}
.artstrip::after{content:'';position:absolute;inset:0;background:linear-gradient(160deg,${C.accent2||C.yellow}2E,transparent 45%,${C.stampRed}26);mix-blend-mode:multiply;pointer-events:none}
.artstrip .tape{z-index:6}
.window{background:${C.paper};border:5px solid ${C.ink};box-shadow:16px 16px 0 ${C.ink};overflow:hidden}
.window .bar{background:${C.ink};color:${C.cream};display:flex;align-items:center;gap:14px;
 padding:16px 24px;font-family:Bebas;font-size:34px;letter-spacing:2px}
.window .bar .wdot{width:22px;height:22px;border-radius:50%;border:3px solid ${C.cream}}
.window .winbody{padding:36px 40px}
.terminal{background:${C.ink};color:#B8F7C1;font-family:'Courier New',monospace;font-size:38px;
 line-height:1.5;padding:32px 36px;border:5px solid ${C.ink};box-shadow:14px 14px 0 ${C.stampRed}}
.terminal .prompt{color:${C.yellow}}
.timeline{position:relative;margin-left:44px;padding-left:64px;border-left:7px dashed ${C.ink}}
.timeline .tev{position:relative;margin-bottom:24px}
.timeline .tev::before{content:'';position:absolute;left:-97px;top:6px;width:52px;height:52px;border-radius:50%;
 background:${C.yellow};border:5px solid ${C.ink};box-shadow:5px 5px 0 ${C.stampRed}}
.timeline .tev h3{font-family:Anton,'Baloo 2';font-size:50px;text-transform:uppercase}
.timeline .tev p{font-size:40px;color:${C.inkSoft};line-height:1.38}
.darkslide{background:${C.ink};color:${C.cream}}
.pricetag{display:inline-block;background:${C.stampRed};color:#fff;font-family:Anton;font-size:52px;
 padding:14px 36px;transform:rotate(-3deg);border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};
 clip-path:polygon(0 0,92% 0,100% 50%,92% 100%,0 100%)}
.mascot-strip{width:100%;border:5px solid ${C.ink};box-shadow:12px 12px 0 ${C.ink};display:block}

/* ---- v5: format families (case-file noir / comic-strip) anti-sameness ---- */
.case-tag{display:inline-block;background:${C.stampRed};color:#fff;font-family:Bebas;font-size:38px;letter-spacing:4px;padding:8px 26px;transform:rotate(-2deg);border:4px solid ${C.ink};box-shadow:7px 7px 0 ${C.ink}}
.evidence-photo{position:relative;background:${C.paper};padding:18px 18px 64px;border:5px solid ${C.ink};box-shadow:16px 16px 0 ${C.ink};transform:rotate(-1.6deg)}
.evidence-photo img{width:100%;display:block;object-fit:cover}
.evidence-photo .cap{position:absolute;left:24px;bottom:10px;font-family:Caveat;font-weight:700;font-size:44px;color:${C.ink}}
.pin{position:absolute;top:-22px;left:50%;width:44px;height:44px;border-radius:50%;background:${C.stampRed};border:5px solid ${C.ink};z-index:7;box-shadow:4px 4px 0 ${C.ink}}
.redstring{position:absolute;height:6px;background:${C.stampRed};z-index:3;border-radius:3px;transform-origin:left center}
.verdict-stamp{display:inline-block;border:7px solid ${C.stampRed};color:${C.stampRed};font-family:Anton;font-size:64px;padding:12px 40px;transform:rotate(-6deg);letter-spacing:3px;border-radius:10px;text-transform:uppercase;background:${C.paper}E6}
.case-head{font-family:Fraunces,Anton,serif;font-weight:900;text-transform:uppercase;line-height:1.02}
.speech{position:relative;background:#fff;border:5px solid ${C.ink};border-radius:44px;padding:30px 38px;font-size:44px;font-weight:700;line-height:1.32;box-shadow:10px 10px 0 ${C.ink}}
.speech::after{content:'';position:absolute;bottom:-34px;left:90px;border:20px solid transparent;border-top:34px solid ${C.ink};border-left:0}
.speech::before{content:'';position:absolute;bottom:-18px;left:98px;border:14px solid transparent;border-top:24px solid #fff;border-left:0;z-index:2}
.speech .who{font-family:Bebas;font-size:32px;letter-spacing:3px;color:${C.stampRed};display:block;margin-bottom:6px}
.comic-panel{position:relative;border:6px solid ${C.ink};background:#fff;overflow:hidden;box-shadow:12px 12px 0 ${C.ink}}
.comic-panel img{width:100%;height:100%;object-fit:cover;display:block}
.panel-cap{position:absolute;left:0;right:0;bottom:0;background:${C.yellow};border-top:5px solid ${C.ink};font-family:Bebas;font-size:38px;letter-spacing:2px;padding:10px 22px}
.day-stamp{display:inline-block;background:${C.accent2};color:#fff;font-family:Anton,'Baloo 2';font-size:52px;padding:12px 38px;transform:rotate(-3deg);border:5px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};border-radius:999px}
.diary-paper{background:#FFFDF4;border:5px solid ${C.ink};box-shadow:16px 16px 0 ${C.ink};padding:52px 56px;position:relative;
 background-image:repeating-linear-gradient(transparent 0 62px,#0E7C7B33 62px 64px)}
.diary-hand{font-family:Caveat,'Baloo 2',cursive;font-weight:700;font-size:58px;line-height:1.28;color:${C.ink}}
.burst{position:absolute;z-index:6;background:${C.stampRed};color:#fff;font-family:Anton,'Baloo 2';text-align:center;

 clip-path:polygon(50% 0,62% 18%,82% 6%,84% 28%,100% 34%,90% 52%,100% 68%,84% 74%,86% 96%,66% 86%,50% 100%,36% 86%,14% 96%,16% 72%,0 62%,10% 46%,0 28%,18% 24%,20% 4%,38% 16%)}

/* ---- v6: visual-dictionary + khata-bahi ledger families ---- */
.dict-tabs{position:absolute;right:0;top:250px;display:flex;flex-direction:column;gap:10px;z-index:6}
.dict-tabs i{font-style:normal;font-family:Anton;font-size:34px;line-height:1;padding:14px 16px 14px 24px;border:4px solid ${C.ink};border-right:0;background:${C.paper};color:${C.inkSoft}}
.dict-tabs i.on{background:${C.stampRed};color:#fff;transform:translateX(-18px);box-shadow:6px 6px 0 ${C.ink}}
.dict-card{background:${C.paper};border:5px solid ${C.ink};box-shadow:16px 16px 0 ${C.ink};padding:34px 42px;position:relative;
 background-image:repeating-linear-gradient(transparent 0 62px,${C.accent2||C.ink}24 66px 68px)}
.dict-pron{font-family:Fraunces,serif;font-style:italic;font-size:42px;color:${C.inkSoft}}
.dict-def{font-size:45px;line-height:1.32;font-weight:700;color:${C.ink}}
.dict-pic{font-family:Caveat,cursive;font-weight:700;font-size:52px;line-height:1.15;color:${C.accent2||C.ink};transform:rotate(-1.2deg)}
.dict-chip{display:inline-block;background:${C.accent2||C.ink};color:#fff;font-weight:800;font-size:35px;line-height:1.25;padding:12px 26px;border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};transform:rotate(.8deg)}
.dict-ex{font-family:Fraunces,serif;font-style:italic;font-size:41px;line-height:1.3;color:${C.inkSoft}}
.cheat-row{display:flex;align-items:baseline;gap:22px;padding:15px 6px;border-bottom:4px dashed ${C.cream}55}
.cheat-row .term{font-family:Anton;font-size:50px;color:${C.yellow};text-transform:uppercase;white-space:nowrap}
.cheat-row .def{font-size:43px;font-weight:600;color:${C.cream};line-height:1.25}
.ledger-paper{position:relative;border:5px solid ${C.ink};filter:drop-shadow(14px 14px 0 ${C.ink});padding:48px 44px 56px 96px;min-height:940px;display:flex;flex-direction:column;background-color:${C.paper};
 background-image:linear-gradient(90deg,transparent 0 66px,${C.stampRed}99 66px 70px,transparent 70px),repeating-linear-gradient(transparent 0 64px,${C.accent2||C.ink}2E 64px 66px);
 clip-path:polygon(0 0,100% 0,100% 98.6%,97% 100%,93% 98.8%,88% 100%,82% 98.7%,76% 100%,70% 98.8%,63% 100%,57% 98.7%,50% 100%,44% 98.8%,38% 100%,31% 98.7%,25% 100%,19% 98.8%,13% 100%,7% 98.7%,3% 100%,0 98.8%)}
.ledger-paper.dark{background-color:${C.ink};color:${C.cream};
 background-image:linear-gradient(90deg,transparent 0 66px,${C.stampRed}CC 66px 70px,transparent 70px),repeating-linear-gradient(transparent 0 64px,${C.cream}26 64px 66px)}
.ledger-head{font-family:'Baloo 2',Anton,'Noto Sans Devanagari',sans-serif;font-weight:800;line-height:1.06}
.ledger-head .hl{color:${C.stampRed}}
.ledger-body{font-size:46px;line-height:1.42;font-weight:600}
.amount-col{flex:none;width:322px;border-left:5px double ${C.stampRed};padding-left:28px;display:flex;flex-direction:column;gap:18px}
.amount-row{font-family:Caveat,cursive;font-weight:700;font-size:45px;line-height:1.12;color:#1D4E9E;border-bottom:3px dashed ${C.ink}44;padding-bottom:10px}
.ledger-paper.dark .amount-row{color:${C.yellow};border-bottom-color:${C.cream}55}
.ink-note{font-family:Caveat,cursive;font-weight:700;font-size:58px;line-height:1.15;color:#1D4E9E;transform:rotate(-1.4deg)}
.ledger-paper.dark .ink-note{color:${C.yellow}}
`;

const badge = (text, x, y) => `<div class="badge" style="left:${x}px;top:${y}px">
  <svg viewBox="0 0 200 200"><path d="M100 4 L118 34 L152 16 L158 52 L194 48 L184 82 L214 100 L184 118 L194 152 L158 148 L152 184 L118 166 L100 196 L82 166 L48 184 L42 148 L6 152 L16 118 L-14 100 L16 82 L6 48 L42 52 L48 16 L82 34 Z" fill="${C.yellow}" stroke="${C.ink}" stroke-width="5" transform="translate(0,0) scale(.93)"/></svg>
  <span>${esc(text)}</span></div>`;

function chrome(s, i, n, inner, decor = '') {
  const dots = Array.from({ length: n }, (_, k) => `<div class="dot${k === i ? ' on' : ''}"></div>`).join('');
  const pct = Math.round(((i + 1) / n) * 100);
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
  ${decor}<div class="grain"></div><div class="poster-frame"></div>${['visual-dictionary','khata-bahi'].includes(spec.format) ? '' : `<div class="index-rail">${esc(spec.palette||'PAPER BRAND')} ✂ ${i+1} — ${n}</div>`}
  <div class="frame">
    <div class="progress"><i style="width:${pct}%"></i></div>
    <div class="top"><div class="handle">${esc(spec.handle)}</div><div class="count">${i + 1} / ${n}</div></div>
    ${inner}
    <div class="foot"><div class="dots">${dots}</div>${i < n - 1 ? `<div class="swipe">${esc(spec.swipe || 'SWIPE →')}</div>` : `<div class="swipe">${esc(spec.endMark || '✂ AI ON PAPER')}</div>`}</div>
  </div></body></html>`;
}

const chatBlock = (s) => `<div class="chat">
  ${s.chatWeak ? `<div class="bubble me bad"><span class="who">${esc(s.chatWeakWho || 'YOU ✗')}</span>${rich(s.chatWeak)}<div class="xstamp">✗</div></div>` : ''}
  ${s.chatStrong ? `<div class="bubble me"><span class="who">${esc(s.chatStrongWho || 'YOU ✓')}</span>${rich(s.chatStrong)}<div class="checkstamp">✓</div></div>` : ''}
  ${s.chatAi ? `<div class="bubble ai"><span class="who">${esc(s.chatAiWho || 'AI')}</span>${rich(s.chatAi)}</div>` : ''}
</div>`;

const meterBlock = (s) => `<div class="meter">
  <div class="lbl"><span>${esc(s.meterWeakLabel || 'WEAK')}</span><span>${s.meterWeak ?? 25}%</span></div>
  <div class="bar"><i class="weak" style="width:${s.meterWeak ?? 25}%"></i></div>
  <div class="lbl"><span>${esc(s.meterStrongLabel || 'STRONG')}</span><span>${s.meterStrong ?? 92}%</span></div>
  <div class="bar"><i class="strong" style="width:${s.meterStrong ?? 92}%"></i></div>
</div>`;

const flowBlock = (s) => `<div class="flow">${s.flow.map((f, k) =>
  `${k ? '<div class="arr">→</div>' : ''}<div class="node${k === (s.flowHot ?? 1) ? ' hot' : ''}">${rich(f)}</div>`).join('')}</div>`;

const deviceBlock = (s) => {
  if (s.device === 'chat') return chatBlock(s);
  if (s.device === 'meter') return meterBlock(s);
  if (s.device === 'flow') return flowBlock(s);
  if (s.device === 'beforeafter') return `<div class="vs">
      <div class="col bad"><h3 style="color:${C.stampRed}">${esc(s.leftTitle || 'BEFORE')}</h3><p>${rich(s.left)}</p></div>
      <div class="col good"><h3>${esc(s.rightTitle || 'AFTER')}</h3><p>${rich(s.right)}</p><div class="checkstamp">✓</div></div>
    </div>`;
  return s.example ? `<div class="bubble me" style="max-width:100%;margin-top:6px"><span class="who">${esc(s.exampleWho || 'TRY THIS PROMPT')}</span>${rich(s.example)}</div>` : '';
};


// dictionary A-Z side tabs: letters from this spec's entry words, active = current word
const dictTabs = (active) => {
  const letters = [...new Set(spec.slides.filter(x => x.type === 'dictEntry' && x.word)
    .map(x => String(x.word).trim()[0].toUpperCase()))].sort();
  const show = letters.length ? letters : ['A','C','O','R','T'];
  return `<div class="dict-tabs">${show.map(L =>
    `<i class="${L === active ? 'on' : ''}">${esc(L)}</i>`).join('')}</div>`;
};
const posterHl = s => rich(s).replace(/<mark>/g, '<span class="hl">').replace(/<\/mark>/g, '</span>');

const T = {
  cover: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;position:relative">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
      <h1 style="font-size:126px;margin:36px 0 28px">${rich(s.headline)}</h1>
      ${s.sub ? `<p class="body" style="font-size:46px;max-width:700px">${rich(s.sub)}</p>` : ''}
      ${s.chatWeak || s.chatStrong ? `<div style="margin-top:36px;max-width:900px">${chatBlock(s)}</div>` : ''}
      ${s.stamp ? `<div style="margin-top:48px"><span class="stamp">${esc(s.stamp)}</span></div>` : ''}
    </div>`,
    `${s.ghost ? `<div class="ghost" style="right:-30px;top:120px;font-size:560px">${esc(s.ghost)}</div>` : ''}
     <div class="halftone" style="right:0;bottom:150px;width:300px;height:300px"></div>
     ${doodle.asterisk(880, 210, 130)}${doodle.spark(70, 1080, 84, C.yellow, 14)}
     ${s.badge ? badge(s.badge, 800, 620) : ''}
     ${s.marquee ? `<div class="marquee" style="bottom:118px">${esc(s.marquee)}</div>` : ''}`),
  list: (s, i, n) => {
    const tilt = i % 2 ? 'transform:rotate(.7deg)' : 'transform:rotate(-.7deg)';
    const cardCls = s.cardStyle === 'ink' ? 'card ink' : s.cardStyle === 'yellow' ? 'card yellow' : 'card';
    const bodyCol = s.cardStyle === 'ink' ? `color:${C.cream}` : '';
    return chrome(s, i, n, `
    <div style="margin:auto 0">
      ${s.tab ? `<div class="tab" style="margin-bottom:34px">${esc(s.tab)}</div>` : ''}
      <div class="${cardCls}" style="${tilt}"><div class="tape${i % 2 ? ' corner' : ''}"></div>
        <div style="display:flex;align-items:flex-end;gap:36px">
          <div class="num">${esc(s.number)}</div>
          <div style="padding-bottom:26px">${s.nickname ? `<div class="nickname">${esc(s.nickname)}</div>` : ''}
          <h1 style="font-size:84px;margin-top:10px">${rich(s.headline)}</h1></div>
        </div>
        <p class="body" style="margin:26px 0 28px;${bodyCol}">${rich(s.body)}</p>
        <div style="margin-top:auto;padding-top:10px">${deviceBlock(s)}</div>
      </div>
    </div>`,
    `<div class="ghost" style="left:-46px;bottom:60px;font-size:430px">${esc(s.number)}</div>
     ${doodle.spark(920, 300, 76, C.yellow, -10)}${doodle.arrow(760, 1120, 210, 6)}
     <div class="cutline" style="bottom:150px"></div>${doodle.scissors(60, 1128)}`);
  },
  steps: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      <h1 style="font-size:80px;margin-bottom:56px">${rich(s.headline)}</h1>
      ${s.steps.map((st, k) => `<div class="step" style="margin-bottom:46px"><div class="stepn">${k + 1}</div>
        <div><p class="body" style="color:${C.ink};font-weight:700;font-size:46px">${rich(st.title)}</p>
        <p class="body">${rich(st.body)}</p></div></div>`).join('')}
      ${s.flow ? flowBlock(s) : ''}
    </div>`,
    `<div class="ruled" style="top:340px;height:760px"></div>${doodle.asterisk(900, 240, 110, C.stampRed, -8)}`),
  comparison: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      ${s.tab ? `<div class="tab" style="margin-bottom:30px">${esc(s.tab)}</div>` : ''}
      <h1 style="font-size:80px;margin-bottom:34px">${rich(s.headline)}</h1>
      ${s.device === 'chat' ? chatBlock(s) : `<div class="vs">
        <div class="col bad"><h3 style="color:${C.stampRed}">${esc(s.leftTitle)}</h3><p>${rich(s.left)}</p><div class="xstamp">✗</div></div>
        <div class="col good"><h3>${esc(s.rightTitle)}</h3><p>${rich(s.right)}</p><div class="checkstamp">✓</div></div>
      </div>`}
      ${s.meterWeak !== undefined ? `<div style="margin-top:34px">${meterBlock(s)}</div>` : ''}
      ${s.note ? `<p class="body" style="margin-top:32px;text-align:center;font-size:43px">${rich(s.note)}</p>` : ''}
    </div>`,
    `${doodle.spark(60, 300, 80)}${doodle.arrow(120, 1090, 220, -4)}
     <div class="halftone" style="left:0;top:180px;width:240px;height:240px"></div>`),
  stat: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;text-align:center;position:relative">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
      <div class="bigstat" style="margin:30px 0">${esc(s.stat)}</div>
      <h1 style="font-size:72px">${rich(s.headline)}</h1>
      ${s.body ? `<p class="body" style="margin-top:28px">${rich(s.body)}</p>` : ''}
      ${s.meterWeak !== undefined ? `<div style="text-align:left;margin-top:40px">${meterBlock(s)}</div>` : ''}
    </div>`,
    `<div class="halftone" style="right:0;top:160px;width:320px;height:320px"></div>
     ${doodle.spark(90, 420, 96, C.yellow, 18)}${s.badge ? badge(s.badge, 70, 830) : ''}`),
  recap: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      ${s.tab ? `<div class="tab" style="margin-bottom:32px">${esc(s.tab)}</div>` : ''}
      <h1 style="font-size:86px;margin-bottom:42px">${rich(s.headline)}</h1>
      ${s.items.map((it, k) => `<div class="checkrow" style="transform:rotate(${k % 2 ? .6 : -.6}deg)">
        <div class="box">✓</div><p>${rich(it)}</p><div class="n">0${k + 1}</div></div>`).join('')}
      ${s.art ? `<img class="mascot-strip" src="${artURI(s.art)}" style="margin-top:34px;height:${s.artH || 300}px;object-fit:cover;object-position:${s.artPos || 'center'}">` : ''}
      ${s.note ? `<p class="body" style="margin-top:30px;text-align:center">${rich(s.note)}</p>` : ''}
    </div>`,
    `${doodle.asterisk(905, 215, 120)}${doodle.arrow(790, 1115, 200, 8)}
     <div class="cutline" style="bottom:150px"></div>${doodle.scissors(60, 1128)}`),
  cta: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;text-align:center;position:relative">
      <div class="stamp">${esc(s.stamp || 'SAVE THIS')}</div>
      <h1 style="font-size:116px;margin:52px 0 38px">${rich(s.headline)}</h1>
      <p class="body" style="font-size:46px;max-width:860px;margin:0 auto">${rich(s.body)}</p>
      ${s.flow ? `<div style="margin:48px 0 8px;text-align:left">${flowBlock(s)}</div>` : ''}
      ${s.question ? `<div class="bubble ai" style="margin:52px auto 0;text-align:left;max-width:900px">
        <span class="who">${esc(s.questionWho || 'YOUR TURN')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `${doodle.spark(80, 330, 92, C.yellow, -12)}${doodle.spark(905, 560, 72)}
     ${s.badge ? `<div style="transform:scale(.78);transform-origin:bottom right;position:absolute;right:18px;bottom:150px;z-index:6">${badge(s.badge,0,0).replace('position:absolute','position:relative')}</div>` : ''}
     ${s.marquee ? `<div class="marquee" style="bottom:118px">${esc(s.marquee)}</div>` : ''}`),
  coverArt: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      ${s.kicker ? `<div class="kicker" style="font-size:38px">${esc(s.kicker)}</div>` : ''}
      <h1 class="poster" style="font-size:${s.headlinePx || 148}px;margin:30px 0 24px">${rich(s.headline).replace(/<mark>/g, '<span class="hl">').replace(/<\/mark>/g, '</span>')}</h1>
      ${s.sub ? `<p style="font-size:47px;font-weight:700;line-height:1.35;max-width:800px;background:#F6EFE3E6;border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};padding:20px 28px;transform:rotate(-.6deg)">${rich(s.sub)}</p>` : ''}
      ${s.starpill ? `<div style="margin-top:34px"><span class="starpill">★ ${esc(s.starpill)}</span></div>` : ''}
    </div>`,
    `<img class="artbg ${s.artPos || ''}" src="${artURI(s.art)}"><div class="scrim-top"></div>
     ${s.badge ? badge(s.badge, 790, 560) : ''}`),
  hero: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      <div class="artstrip" style="height:${s.artH || 470}px;transform:rotate(${i % 2 ? .8 : -.8}deg)">
        <div class="tape"></div><img src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 30%'}">
        ${s.starpill ? `<div style="position:absolute;left:26px;bottom:24px;z-index:6"><span class="starpill">★ ${esc(s.starpill)}</span></div>` : ''}
      </div>
      <div style="display:flex;align-items:flex-end;gap:34px;margin-top:40px">
        <div class="num" style="font-size:200px">${esc(s.number || '')}</div>
        <div style="padding-bottom:20px">${s.nickname ? `<div class="nickname" style="font-size:46px">${esc(s.nickname)}</div>` : ''}
        <h1 class="poster" style="font-size:96px;margin-top:8px">${rich(s.headline)}</h1></div>
      </div>
      <p class="body" style="font-size:47px;margin-top:22px">${rich(s.body)}</p>
      ${s.device ? `<div style="margin-top:30px">${deviceBlock(s)}</div>` : ''}
    </div>`,
    `${doodle.spark(930, 250, 80, C.yellow, -10)}<div class="cutline" style="bottom:150px"></div>${doodle.scissors(60, 1128)}`),
  window: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      ${s.tab ? `<div class="tab" style="margin-bottom:32px">${esc(s.tab)}</div>` : ''}
      <h1 class="poster" style="font-size:88px;margin-bottom:36px">${rich(s.headline)}</h1>
      <div class="window" style="transform:rotate(-.6deg)">
        <div class="bar"><span class="wdot" style="background:${C.stampRed}"></span><span class="wdot" style="background:${C.yellow}"></span><span class="wdot" style="background:#7BC47F"></span><span style="margin-left:12px">${esc(s.windowTitle || 'github.com')}</span></div>
        ${s.art ? `<img src="${artURI(s.art)}" style="width:100%;height:${s.artH || 420}px;object-fit:cover;object-position:${s.artPos || 'center'};display:block">` : ''}
        <div class="winbody">${s.terminal ? `<div class="terminal"><span class="prompt">$</span> ${esc(s.terminal)}</div>` : ''}
        ${s.body ? `<p class="body" style="font-size:46px;${s.terminal ? 'margin-top:28px' : ''}">${rich(s.body)}</p>` : ''}
        ${s.starpill ? `<div style="margin-top:28px"><span class="starpill">★ ${esc(s.starpill)}</span></div>` : ''}</div>
      </div>
    </div>`,
    `${doodle.asterisk(900, 220, 115)}${doodle.arrow(770, 1115, 210, 6)}`),
  darkStat: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;text-align:center;position:relative;z-index:3">
      ${s.kicker ? `<div class="kicker" style="font-size:38px">${esc(s.kicker)}</div>` : ''}
      <div class="poster poster-light" style="font-size:${s.statPx || 330}px;margin:36px 0 10px">${esc(s.stat)}</div>
      <h1 class="poster" style="font-size:84px;color:${C.yellow};text-shadow:6px 6px 0 ${C.stampRed}">${rich(s.headline)}</h1>
      ${s.body ? `<p style="font-size:46px;line-height:1.42;color:${C.cream};margin-top:30px;font-weight:600">${rich(s.body)}</p>` : ''}
      ${s.pricetag ? `<div style="margin-top:44px"><span class="pricetag">${esc(s.pricetag)}</span></div>` : ''}
    </div>`,
    `<div style="position:absolute;inset:0;background:${C.ink};z-index:0"></div>
     <div class="halftone" style="right:0;top:140px;width:340px;height:340px;opacity:.35"></div>
     ${doodle.spark(80, 380, 100, C.yellow, 16)}${doodle.asterisk(880, 900, 130, C.stampRed, -8)}
     ${s.art ? `<img class="artbg" src="${artURI(s.art)}" style="opacity:.32;object-position:${s.artPos || 'center'}">` : ''}`),
  timeline: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      ${s.tab ? `<div class="tab" style="margin-bottom:30px">${esc(s.tab)}</div>` : ''}
      <h1 class="poster" style="font-size:88px;margin-bottom:52px">${rich(s.headline)}</h1>
      <div class="timeline">${s.events.map(e => `<div class="tev"><h3>${rich(e.title)}</h3><p>${rich(e.body)}</p></div>`).join('')}</div>
      ${s.art ? `<img class="mascot-strip" src="${artURI(s.art)}" style="margin-top:26px;height:${s.artH || 260}px;object-fit:cover;object-position:${s.artPos || 'center'}">` : ''}
      ${s.note ? `<p class="body" style="margin-top:24px;text-align:center">${rich(s.note)}</p>` : ''}
    </div>`,
    `${doodle.spark(920, 280, 78, C.yellow, -12)}<div class="ruled" style="top:420px;height:640px"></div>`),
  ctaArt: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3;text-align:center">
      <div class="stamp" style="font-size:50px">${esc(s.stamp || 'SAVE THIS')}</div>
      <h1 class="poster" style="font-size:${s.headlinePx || 132}px;margin:40px 0 30px">${rich(s.headline).replace(/<mark>/g, '<span class="hl">').replace(/<\/mark>/g, '</span>')}</h1>
      ${s.body ? `<p style="font-size:47px;font-weight:700;line-height:1.38;max-width:860px;margin:0 auto;background:#F6EFE3E6;border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};padding:20px 28px">${rich(s.body)}</p>` : ''}
      ${s.question ? `<div class="bubble ai" style="margin:44px auto 0;text-align:left;max-width:900px"><span class="who">${esc(s.questionWho || 'YOUR TURN')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `<img class="artbg ${s.artPos || ''}" src="${artURI(s.art)}"><div class="scrim-top"></div>
     ${s.marquee ? `<div class="marquee" style="bottom:118px">${esc(s.marquee)}</div>` : ''}`),
  // ---- v5 FORMAT FAMILY A: detective case-file (dark editorial) ----
  caseCover: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      <div class="case-tag">${esc(s.kicker || 'CASE FILE NO. 001')}</div>
      <h1 class="case-head" style="font-size:${s.headlinePx || 138}px;color:${C.cream};margin:34px 0 26px;text-shadow:7px 7px 0 ${C.stampRed}">${rich(s.headline)}</h1>
      ${s.sub ? `<p style="font-family:Caveat;font-weight:700;font-size:58px;color:${C.yellow};transform:rotate(-1.5deg)">${rich(s.sub)}</p>` : ''}
      ${s.starpill ? `<div style="margin-top:36px"><span class="starpill">${esc(s.starpill)}</span></div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 70%'}">
     <div style="position:absolute;inset:0;background:linear-gradient(${C.ink}E8 0%,${C.ink}99 42%,transparent 72%);z-index:1"></div>
     ${s.badge ? badge(s.badge, 780, 600) : ''}`),
  evidence: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;position:relative">
      <div class="case-tag">${esc(s.tab || 'EVIDENCE')}</div>
      <div class="evidence-photo" style="margin:30px 6px 0;padding-bottom:52px;transform:rotate(${i % 2 ? 1.4 : -1.6}deg)">
        <div class="pin"></div>
        <img src="${artURI(s.art)}" style="height:${s.artH || 430}px;object-position:${s.artPos || 'center'}">
        <div class="cap">${esc(s.caption || '')}</div>
        ${s.stamp ? `<div style="position:absolute;right:22px;bottom:76px"><span class="verdict-stamp" style="font-size:52px">${esc(s.stamp)}</span></div>` : ''}
      </div>
      <h1 class="case-head" style="font-size:76px;margin:34px 0 14px">${rich(s.headline)}</h1>
      <p class="body" style="font-size:46px">${rich(s.body)}</p>
      ${s.check ? `<div class="speech" style="margin-top:40px;font-size:40px;padding:22px 32px"><span class="who">DETECTIVE CHECK</span>${rich(s.check)}</div>` : ''}
    </div>`,
    `<div class="redstring" style="left:60px;top:300px;width:520px;transform:rotate(14deg)"></div>
     <div class="redstring" style="right:40px;top:640px;width:420px;transform:rotate(-18deg)"></div>
     ${doodle.spark(920, 240, 72, C.stampRed, -10)}`),
  interrogation: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;position:relative;z-index:3">
      <div class="case-tag">${esc(s.tab || 'INTERROGATION ROOM')}</div>
      <h1 class="case-head" style="font-size:86px;color:${C.cream};margin:36px 0 40px;text-shadow:6px 6px 0 ${C.stampRed}">${rich(s.headline)}</h1>
      ${chatBlock(s)}
      ${s.note ? `<p style="font-family:Caveat;font-weight:700;font-size:56px;color:${C.yellow};margin-top:40px;transform:rotate(-1deg)">${rich(s.note)}</p>` : ''}
    </div>`,
    `<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 26%,#F2C23055 0 300px,transparent 520px),${C.ink};z-index:0"></div>
     ${s.art ? `<img class="artbg" src="${artURI(s.art)}" style="opacity:.30;object-position:${s.artPos || 'center'}">` : ''}`),
  verdict: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;text-align:center;position:relative">
      <div class="case-tag">${esc(s.tab || 'THE VERDICT')}</div>
      <h1 class="case-head" style="font-size:92px;margin:38px 0 40px">${rich(s.headline)}</h1>
      <div style="text-align:left">${s.items.map((it, k) => `<div class="checkrow" style="transform:rotate(${k % 2 ? .5 : -.5}deg)"><div class="box">✓</div><p>${rich(it)}</p><div class="n">0${k + 1}</div></div>`).join('')}</div>
      ${s.stamp ? `<div style="margin-top:44px"><span class="verdict-stamp">${esc(s.stamp)}</span></div>` : ''}
      ${s.question ? `<div class="speech" style="margin:48px auto 0;text-align:left;max-width:900px"><span class="who">${esc(s.questionWho || 'CASE OPEN')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `${doodle.asterisk(900, 220, 115, C.stampRed, -8)}<div class="cutline" style="bottom:150px"></div>${doodle.scissors(60, 1128)}`),

  // ---- v5 FORMAT FAMILY B: bright comic strip / diary (desi story) ----
  comicCover: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      <div class="speech" style="max-width:920px;transform:rotate(-1.2deg)">
        <span class="who">${esc(s.kicker || 'EK SACCHI KAHANI')}</span>
        <span style="font-family:'Baloo 2',Anton;font-size:${s.headlinePx || 92}px;line-height:1.08;display:block">${rich(s.headline)}</span>
      </div>
      ${s.sub ? `<div class="day-stamp" style="margin-top:52px">${esc(s.sub)}</div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 78%'}">
     <div style="position:absolute;inset:0;background:linear-gradient(${C.cream}F0 0%,${C.cream}B8 34%,transparent 58%);z-index:1"></div>
     ${s.badge ? `<div class="burst" style="right:56px;top:560px;width:280px;height:280px;display:flex;align-items:center;justify-content:center;padding:44px;font-size:44px;line-height:1.1">${esc(s.badge)}</div>` : ''}`),
  comicDay: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      <div class="day-stamp">${esc(s.tab || 'DIN 1')}</div>
      <div class="comic-panel" style="height:${s.artH || 500}px;margin-top:36px;transform:rotate(${i % 2 ? .8 : -.8}deg)">
        <img src="${artURI(s.art)}" style="object-position:${s.artPos || 'center'}">
        ${s.panelCap ? `<div class="panel-cap">${esc(s.panelCap)}</div>` : ''}
      </div>
      ${s.speech ? `<div class="speech" style="margin-top:56px;transform:rotate(.6deg)"><span class="who">${esc(s.speechWho || 'MUMMY')}</span>${rich(s.speech)}</div>` : ''}
      ${s.body ? `<p class="body" style="font-size:46px;margin-top:36px">${rich(s.body)}</p>` : ''}
    </div>`,
    `<div class="halftone" style="right:0;top:150px;width:280px;height:280px"></div>${doodle.spark(70, 320, 84, C.yellow, 14)}`),
  diary: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0">
      <div class="diary-paper" style="transform:rotate(-.7deg)"><div class="tape"></div>
        <div class="day-stamp" style="font-size:44px">${esc(s.tab || 'DIARY')}</div>
        <h1 style="font-family:'Baloo 2',Anton;font-weight:800;font-size:80px;margin:34px 0 24px;line-height:1.08">${rich(s.headline)}</h1>
        <p class="diary-hand">${rich(s.body)}</p>
        ${s.items ? `<div style="margin-top:36px">${s.items.map(it => `<div class="checkrow" style="box-shadow:6px 6px 0 ${C.ink}"><div class="box">✓</div><p style="font-size:42px">${rich(it)}</p></div>`).join('')}</div>` : ''}
      </div>
      ${s.speech ? `<div class="speech" style="margin-top:52px;transform:rotate(.8deg)"><span class="who">${esc(s.speechWho || 'MUMMY')}</span>${rich(s.speech)}</div>` : ''}
    </div>`,
    `${doodle.asterisk(905, 215, 120, C.accent2)}${doodle.arrow(790, 1115, 200, 8)}`),
  comicCta: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      <div class="speech" style="transform:rotate(-1deg);text-align:center">
        <span class="who">${esc(s.kicker || 'AB TUMHARI BAARI')}</span>
        <span style="font-family:'Baloo 2',Anton;font-size:${s.headlinePx || 88}px;line-height:1.1;display:block">${rich(s.headline)}</span>
      </div>
      ${s.body ? `<div class="day-stamp" style="margin-top:52px;font-size:44px">${esc(s.body)}</div>` : ''}
      ${s.question ? `<div class="speech" style="margin-top:64px;transform:rotate(.8deg)"><span class="who">${esc(s.questionWho || 'BATAO')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 80%'}">
     <div style="position:absolute;inset:0;background:linear-gradient(${C.cream}F0 0%,${C.cream}AA 36%,transparent 60%);z-index:1"></div>
     ${s.marquee ? `<div class="marquee" style="bottom:118px">${esc(s.marquee)}</div>` : ''}`),
  // ---- v6 FORMAT FAMILY C: visual dictionary (A-Z tabs, entry cards) ----
  dictCover: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3;padding-right:64px">
      ${s.kicker ? `<div class="kicker" style="font-size:37px">${esc(s.kicker)}</div>` : ''}
      <h1 class="poster" style="font-size:${s.headlinePx || 138}px;margin:32px 0 26px">${posterHl(s.headline)}</h1>
      ${s.sub ? `<p style="font-family:Fraunces,serif;font-style:italic;font-size:52px;font-weight:700;line-height:1.3;max-width:760px;background:${C.paper}E6;border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};padding:18px 28px;transform:rotate(-.6deg)">${rich(s.sub)}</p>` : ''}
      ${s.starpill ? `<div style="margin-top:34px"><span class="starpill">${esc(s.starpill)}</span></div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 78%'}">
     <div class="scrim-top"></div>${dictTabs(null)}
     ${s.badge ? badge(s.badge, 720, 660) : ''}`),
  dictEntry: (s, i, n) => {
    const wlen = String(s.word || '').length;
    const wpx = s.wordPx || Math.min(wlen > 11 ? 86 : wlen > 7 ? 106 : 134, s.art ? 104 : 999);
    const next = spec.slides.slice(i + 1).find(x => x.type === 'dictEntry');
    return chrome(s, i, n, `
    <div style="margin:auto 0;padding-right:78px;position:relative">
      ${s.tab ? `<div class="tab" style="margin-bottom:20px">${esc(s.tab)}</div>` : ''}
      <h1 class="poster" style="font-size:${wpx}px">${esc(s.word || s.headline || '')}</h1>
      ${s.pron ? `<div class="dict-pron" style="margin:10px 0 4px">/${esc(s.pron)}/</div>` : ''}
      ${s.headline ? `<div style="font-family:Fraunces,serif;font-weight:900;font-size:56px;line-height:1.12;margin-bottom:22px">${rich(s.headline)}</div>` : ''}
      <div class="dict-card" style="transform:rotate(${i % 2 ? .6 : -.6}deg)${s.art ? ';padding:28px 38px' : '' }"><div class="tape"></div>
        <p class="dict-def">${rich(s.body)}</p>
        ${s.paperPicture ? `<div class="dict-pic" style="margin-top:20px">paper picture: ${esc(s.paperPicture)}</div>` : ''}
        ${s.chip ? `<div style="margin-top:24px"><span class="dict-chip">${esc(s.chip)}</span></div>` : ''}
        ${s.example ? `<p class="dict-ex" style="margin-top:22px">&ldquo;${rich(s.example)}&rdquo;</p>` : ''}
        ${next && !s.art ? `<div style="margin-top:24px;border-top:4px dashed ${C.ink}44;padding-top:16px;font-family:Bebas;font-size:36px;letter-spacing:3px;color:${C.inkSoft}">NEXT ENTRY → ${esc(next.word)}</div>` : ''}
      </div>
      ${s.art ? `<div class="artstrip" style="height:${Math.min(s.artH || 175, 175)}px;margin-top:24px;transform:rotate(.7deg)"><img src="${artURI(s.art)}" style="object-position:${s.artPos || 'center'}"></div>` : ''}
    </div>`,
    `${dictTabs(String(s.word || ' ')[0].toUpperCase())}
     <div class="ghost" style="left:-24px;bottom:40px;font-size:400px">${esc(String(s.word || '?')[0].toUpperCase())}</div>
     `);
  },
  dictCheatSheet: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;position:relative;z-index:3">
      ${s.tab ? `<div class="tab" style="margin-bottom:30px">${esc(s.tab)}</div>` : ''}
      <h1 class="poster poster-light" style="font-size:96px;margin-bottom:28px">${posterHl(s.headline)}</h1>
      <div>${(s.items || []).map(it => { const [term, ...rest] = String(it).split('=');
        return `<div class="cheat-row"><span class="term">${esc(term.trim())}</span><span class="def">${rich(rest.join('=').trim())}</span></div>`; }).join('')}</div>
      ${s.stamp ? `<div style="margin-top:38px;text-align:center"><span class="verdict-stamp" style="font-size:52px">${esc(s.stamp)}</span></div>` : ''}
    </div>`,
    `<div style="position:absolute;inset:0;background:${C.ink};z-index:0"></div>${dictTabs(null)}
     <div class="cutline" style="bottom:150px;border-top-color:${C.cream}66"></div>${doodle.scissors(60, 1128)}
`),
  dictCta: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;padding-right:78px;position:relative">
      ${s.kicker ? `<div class="kicker" style="font-size:37px">${esc(s.kicker)}</div>` : ''}
      <h1 class="poster" style="font-size:${s.headlinePx || 96}px;margin:34px 0 40px">${posterHl(s.headline)}</h1>
      ${(s.items || []).map((it, k) => `<div class="checkrow" style="transform:rotate(${k % 2 ? .6 : -.6}deg)"><div class="box">✓</div><p>${rich(it)}</p><div class="n">0${k + 1}</div></div>`).join('')}
      ${s.stamp ? `<div style="margin-top:40px"><span class="stamp">${esc(s.stamp)}</span></div>` : ''}
      ${s.question ? `<div class="speech" style="margin-top:52px;transform:rotate(.7deg)"><span class="who">${esc(s.questionWho || 'YOUR TURN')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `${dictTabs(null)}<div class="ghost" style="right:90px;top:150px;font-size:420px">?</div>
`),

  // ---- v6 FORMAT FAMILY D: khata-bahi ledger (red margin, amount column, ink notes) ----
  ledgerCover: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      ${s.kicker ? `<div class="kicker" style="font-size:37px">${esc(s.kicker)}</div>` : ''}
      <h1 class="ledger-head" style="font-size:${s.headlinePx || 104}px;margin:32px 0 26px;text-shadow:6px 6px 0 ${C.yellow}">${posterHl(s.headline)}</h1>
      ${s.sub ? `<p style="font-size:47px;font-weight:700;line-height:1.35;max-width:800px;background:${C.paper}E6;border:4px solid ${C.ink};box-shadow:8px 8px 0 ${C.ink};padding:20px 28px;transform:rotate(-.6deg)">${rich(s.sub)}</p>` : ''}
      ${s.starpill ? `<div style="margin-top:34px"><span class="starpill">${esc(s.starpill)}</span></div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 78%'}">
     <div class="scrim-top"></div>
     <div style="position:absolute;left:66px;top:0;bottom:0;width:5px;background:${C.stampRed}B3;z-index:2"></div>
     ${s.badge ? badge(s.badge, 770, 620) : ''}`),
  ledgerPage: (s, i, n) => chrome(s, i, n, `
    <div style="margin:auto 0;position:relative">
      <div class="ledger-paper${s.dark ? ' dark' : ''}" style="transform:rotate(${i % 2 ? .5 : -.5}deg)${s.art ? ';min-height:0' : ''}">
        ${s.tab ? `<div class="tab" style="margin-bottom:28px;align-self:flex-start">${esc(s.tab)}</div>` : ''}
        <h1 class="ledger-head" style="font-size:${s.art ? 76 : 84}px;margin-bottom:26px">${rich(s.headline)}</h1>
        ${s.art ? `<div class="artstrip" style="height:${Math.min(s.artH || 215, 215)}px;margin-bottom:26px;transform:rotate(-.6deg)"><img src="${artURI(s.art)}" style="object-position:${s.artPos || 'center'}"></div>` : ''}
        ${s.art && s.amountCol && s.amountCol.length ? `<div style="display:flex;gap:34px;flex-wrap:wrap;border-top:4px dashed ${C.ink}44;border-bottom:4px dashed ${C.ink}44;padding:14px 4px;margin-bottom:28px">${s.amountCol.map(a => `<span class="amount-row" style="border-bottom:0;padding-bottom:0">${esc(a)}</span>`).join('')}</div>` : ''}
        <div style="display:flex;gap:36px;align-items:flex-start">
          <div style="flex:1;min-width:0">
            <p class="ledger-body" style="color:${s.dark ? C.cream : C.inkSoft}${s.art ? ';font-size:43px' : '' }">${rich(s.body)}</p>
            ${s.inkNote ? `<div class="ink-note" style="margin-top:34px">✎ ${esc(s.inkNote)}</div>` : ''}
          </div>
          ${!s.art && s.amountCol && s.amountCol.length ? `<div class="amount-col">${s.amountCol.map(a => `<div class="amount-row">${esc(a)}</div>`).join('')}</div>` : ''}
        </div>
        ${!s.stamp && !s.art && String(s.body||'').length < 90 ? `<div style="margin-top:auto;align-self:flex-end;font-family:Anton;font-size:160px;line-height:.9;color:${C.ink};opacity:.09;padding-right:16px">₹</div>` : ''}
        ${s.stamp ? `<div style="margin-top:auto;padding-top:40px;text-align:right"><span class="verdict-stamp" style="font-size:54px">${esc(s.stamp)}</span></div>` : ''}
      </div>
    </div>`,
    `${doodle.spark(920, 260, 76, C.yellow, -10)}`),
  ledgerCta: (s, i, n) => chrome(s, i, n, `
    <div style="position:relative;z-index:3">
      ${s.kicker ? `<div class="tab" style="font-size:40px">${esc(s.kicker)}</div>` : ''}
      <h1 class="ledger-head" style="font-size:${s.headlinePx || 96}px;margin:36px 0 32px;text-shadow:6px 6px 0 ${C.yellow}">${posterHl(s.headline)}</h1>
      ${s.body ? `<div><span class="stamp" style="font-size:46px">${esc(s.body)}</span></div>` : ''}
      ${s.question ? `<div class="speech" style="margin-top:56px;max-width:860px;transform:rotate(.7deg)"><span class="who">${esc(s.questionWho || 'BATAO')}</span>${rich(s.question)}</div>` : ''}
    </div>`,
    `<img class="artbg" src="${artURI(s.art)}" style="object-position:${s.artPos || 'center 78%'}">
     <div class="scrim-top"></div>
     <div style="position:absolute;left:66px;top:0;bottom:0;width:5px;background:${C.stampRed}B3;z-index:2"></div>
     ${s.marquee ? `<div class="marquee" style="bottom:118px">${esc(s.marquee)}</div>` : ''}`),

};

// ---- QA lint (spec level) ----
const issues = [];
const n = spec.slides.length;
if (n < tokens.rules.slidesMin || n > tokens.rules.slidesMax) issues.push(`slide count ${n} outside ${tokens.rules.slidesMin}-${tokens.rules.slidesMax}`);
// visible-word count: string values only (not JSON keys / art paths / type names).
// Hard cap 55 incl. labels+chips; the <=38-word rule stays copy guidance for body text.
const NON_VISIBLE = new Set(['type','art','artPos','device','cardStyle']);
const visibleWords = (o, k) => NON_VISIBLE.has(k) ? 0
  : typeof o === 'string' ? o.replace(/[*_~^]/g, '').split(/\s+/).filter(Boolean).length
  : Array.isArray(o) ? o.reduce((a, x) => a + visibleWords(x), 0)
  : o && typeof o === 'object' ? Object.entries(o).reduce((a, [kk, v]) => a + visibleWords(v, kk), 0) : 0;
const COVER_TYPES = ['cover','coverArt','caseCover','comicCover','dictCover','ledgerCover'];
spec.slides.forEach((s, i) => {
  const words = visibleWords(s);
  if (words > 55) issues.push(`slide ${i + 1}: ${words} visible words (dense, cap 55)`);
  if (!T[s.type]) issues.push(`slide ${i + 1}: unknown template type "${s.type}" (known: ${Object.keys(T).join(', ')})`);
  if (COVER_TYPES.includes(s.type) && s.headline && s.headline.replace(/[*_~^]/g, '').split(/\s+/).filter(Boolean).length > tokens.rules.hookWordsMax)
    issues.push(`cover headline >${tokens.rules.hookWordsMax} words: "${s.headline}"`);
  if (['coverArt','hero','ctaArt','caseCover','evidence','comicCover','comicDay','comicCta','dictCover','ledgerCover','ledgerCta'].includes(s.type) && !s.art) issues.push(`slide ${i + 1}: ${s.type} needs art`);
  if (s.art && !existsSync(resolve(specDir, s.art))) issues.push(`slide ${i + 1}: art file missing: ${s.art}`);
  if (i === 0 && s.type === 'cover' && (!spec.format || spec.format==='poster-listicle')) issues.push('cover: v3 requires coverArt (full-bleed art), plain cover banned');
  if (/comment\s+\w+\s+(to|for|and)/i.test(JSON.stringify(s))) issues.push(`slide ${i + 1}: comment-keyword bait banned`);
  if (i > 0 && s.type === spec.slides[i - 1].type && s.device && s.device === spec.slides[i - 1].device)
    issues.push(`slides ${i}/${i + 1}: same template+device repeated (rhythm rule)`);
});

// anti-sameness: format family required, skeleton must match format
const FAMILIES = { 'case-file': ['caseCover','evidence','interrogation','verdict','darkStat'],
  'comic-strip': ['comicCover','comicDay','diary','comicCta'],
  'poster-listicle': ['coverArt','hero','window','darkStat','timeline','recap','ctaArt','list','comparison','stat','steps','cta'],
  'visual-dictionary': ['dictCover','dictEntry','dictCheatSheet','dictCta'],
  'khata-bahi': ['ledgerCover','ledgerPage','ledgerCta'] };
// FAMILIES is the authority: a format named in tokens but not implemented here must
// fail loudly at lint, never pass and crash on T[s.type] mid-render.
if (!spec.format) issues.push('spec.format missing (anti-sameness: declare format family)');
else if (!FAMILIES[spec.format]) issues.push(`unknown/unimplemented format "${spec.format}" (implemented: ${Object.keys(FAMILIES).join(', ')})`);
else if (FAMILIES[spec.format]) spec.slides.forEach((s,i)=>{ if(!FAMILIES[spec.format].includes(s.type)) issues.push(`slide ${i+1}: type ${s.type} not in ${spec.format} family (skeleton mismatch)`); });

function lum(hex) { const c = [1, 3, 5].map(i => parseInt(hex.substr(i, 2), 16) / 255).map(v => v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
const contrast = (a, b) => (Math.max(lum(a), lum(b)) + .05) / (Math.min(lum(a), lum(b)) + .05);
for (const [fg, bg] of [[C.ink, C.cream], [C.inkSoft, C.paper], [C.cream, C.ink], [C.ink, C.yellow]])
  if (contrast(fg, bg) < tokens.rules.contrastMin) issues.push(`contrast ${fg} on ${bg} = ${contrast(fg, bg).toFixed(2)} < ${tokens.rules.contrastMin}`);

const fatal = issues.filter(x => /unknown template type|unknown\/unimplemented format|not in .* family|art file missing/.test(x));
if (fatal.length) { console.log('QA ISSUES (fatal, not rendered):\n- ' + issues.join('\n- ')); process.exit(1); }
const chromium = await loadPlaywright();
const browser = await chromium.launch({ executablePath: chromePath(), args: ['--no-sandbox', '--font-render-hinting=none'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });

async function shoot(html, file) {
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const overflow = await page.evaluate(() => {
    const bad = [];
    document.querySelectorAll('p,.checkrow,.node,.dict-card,.ledger-paper,.amount-row,.cheat-row').forEach(el => {
      if (el.scrollHeight > el.clientHeight + 6 || el.scrollWidth > el.clientWidth + 6)
        bad.push(el.className + ':' + el.textContent.slice(0, 40));
    });
    const f = document.querySelector('.frame');
    if (f.scrollHeight > 1350 + 4) bad.push('frame-overflow');
    return bad;
  });
  await page.screenshot({ path: file, type: 'png' });
  return overflow;
}

const files = [];
for (let i = 0; i < n; i++) {
  const s = spec.slides[i];
  const f = join(outDir, `slide_${String(i + 1).padStart(2, '0')}.png`);
  const ov = await shoot(T[s.type](s, i, n), f);
  if (ov.length) issues.push(`slide ${i + 1} overflow: ${ov.join('; ')}`);
  files.push(f);
  console.log(`slide ${i + 1}/${n} ${s.type}${s.device ? '/' + s.device : ''} -> ${f}`);
}
if (spec.coverVariantB) {
  const b = { ...spec.slides[0], ...spec.coverVariantB };
  const f = join(outDir, 'cover_variant_b.png');
  await shoot(T[b.type || 'cover'](b, 0, n), f);
  console.log(`cover B -> ${f}`);
}
await browser.close();

const cols = Math.ceil(Math.sqrt(n)), rows = Math.ceil(n / cols);
try {
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', join(outDir, 'slide_%02d.png'),
    '-filter_complex', `scale=360:450,tile=${cols}x${rows}:margin=8:padding=8:color=0x1A1714`,
    '-frames:v', '1', join(outDir, 'contact_sheet.jpg')]);
  console.log('contact sheet ->', join(outDir, 'contact_sheet.jpg'));
} catch (e) { issues.push('contact sheet failed: ' + e.message); }

writeFileSync(join(outDir, 'alt_text.txt'), spec.slides.map((s, i) =>
  `Slide ${i + 1}: ${(s.headline || s.stat || '').replace(/[*_~]/g, '')} ${(s.body || s.sub || '').replace(/[*_~]/g, '')}`).join('\n'));

console.log(issues.length ? 'QA ISSUES:\n- ' + issues.join('\n- ') : 'QA PASS: no overflow, contrast ok, slide count ok, rhythm ok, no bait');
process.exit(issues.length ? 1 : 0);
