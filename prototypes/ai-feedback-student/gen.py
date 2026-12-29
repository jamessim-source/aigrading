# Generates the AI Feedback student prototype: 8 PC + 8 mobile screens × 2 languages (JA / EN).
# Two outputs from the same builders:
#   project/   — .dc.html artboards + canvas.json for the Claude Design canvas
#   deploy/public/ — standalone pages for the Railway static site (see deploy/README.md)
# Design language: Manabie "(Final) Learner app" Figma — Noto Sans JP, #f2f2f4 ground, white paper,
# primary #395ad2 / light #eef1ff, text rgba(28,30,44,.87/.6), border rgba(28,30,44,.12),
# 8px cards with 0 8px 16px rgba(0,0,0,.1), pill buttons, 72px header with 40px bordered icon button.
import json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "project")
SITE = os.path.join(HERE, "deploy", "public")
os.makedirs(ROOT, exist_ok=True)
os.makedirs(SITE, exist_ok=True)
W, H, GAP = 1280, 800, 80

# ---------- icons (inline stroke SVG, 24 viewBox) ----------
def ic(name, size=20, color="currentColor", sw=2):
    paths = {
        "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
        "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
        "down": '<path d="m6 9 6 6 6-6"/>',
        "right": '<path d="m9 6 6 6-6 6"/>',
        "back": '<path d="M19 12H5m7-7-7 7 7 7"/>',
        "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        "sparkle": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/><path d="M19 17l.7 1.8 1.8.7-1.8.7L19 22l-.7-1.8-1.8-.7 1.8-.7L19 17z"/>',
        "upload": '<path d="M12 16V4m0 0-4 4m4-4 4 4"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>',
        "download": '<path d="M12 4v12m0 0-4-4m4 4 4-4"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>',
        "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
        "filetext": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
        "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16M15 4v16"/>',
        "play": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m10 9 5 3-5 3z"/>',
        "check": '<path d="m5 12 5 5L20 7"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "message": '<path d="M21 12a8 8 0 0 1-8 8H5l-2 2V12a8 8 0 0 1 8-8h2a8 8 0 0 1 8 8z"/>',
        "scan": '<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3"/>',
        "x": '<path d="M18 6 6 18M6 6l12 12"/>',
        "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
        "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
        "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
        "alert": '<path d="M12 9v4m0 4h.01"/><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>',
        "minus": '<path d="M5 12h14"/>',
        "refresh": '<path d="M21 12a9 9 0 1 1-2.6-6.4"/><path d="M21 3v6h-6"/>',
        "camera": '<path d="M3 8a2 2 0 0 1 2-2h2l2-3h6l2 3h2a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="4"/>',
        "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
        "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
        "left": '<path d="m15 6-6 6 6 6"/>',
        "plus": '<path d="M12 5v14M5 12h14"/>',
        "flash": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
        "rotate": '<path d="M3 12a9 9 0 1 0 2.6-6.4"/><path d="M3 3v6h6"/>',
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
        "grip": '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>',
        "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="m21 16-5-5-9 9"/>',
        "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
        "trash": '<path d="M4 7h16M10 11v6M14 11v6"/><path d="M6 7l1 13a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1l1-13M9 7V4h6v3"/>',
        "pencil": '<path d="M4 20h4L20 8a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M14 6l4 4"/>',
    }[name]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
            f'style="flex-shrink:0;display:block">{paths}</svg>')

# ---------- shared CSS ----------
CSS = """
body{margin:0;background:#f2f2f4;font-family:'Noto Sans JP',system-ui,sans-serif;color:rgba(28,30,44,.87);-webkit-font-smoothing:antialiased}
a{color:#395ad2;text-decoration:none}a:hover{color:#2c48ae}
*{box-sizing:border-box}
.root{width:1280px;height:800px;display:flex;flex-direction:column;overflow:hidden;background:#f2f2f4;position:relative}
.hdr{height:72px;flex:0 0 72px;background:#fff;border-bottom:1px solid rgba(28,30,44,.12);display:flex;align-items:center;justify-content:space-between;padding:16px 24px;gap:16px}
.hdr-l{display:flex;align-items:center;gap:20px;min-width:0;flex:1 1 auto}
.ibtn{width:40px;height:40px;border:1px solid rgba(28,30,44,.12);border-radius:4px;background:#fff;display:flex;align-items:center;justify-content:center;color:#404564;cursor:pointer;padding:0;flex:0 0 40px}
.ibtn:hover{background:#f2f2f4;color:#404564}
.h4{font-size:18px;line-height:24px;font-weight:500;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.crumb{font-size:12px;line-height:16px;color:rgba(28,30,44,.6);margin:0 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hdr-r{display:flex;align-items:center;gap:20px;flex:0 0 auto}
.seg{display:inline-flex;align-items:center;border:1px solid rgba(28,30,44,.12);border-radius:1000px;padding:3px;background:#fff;height:34px;gap:2px}
.seg-i{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 12px;border-radius:1000px;font-size:12px;line-height:16px;font-weight:700;color:rgba(28,30,44,.6);white-space:nowrap}
a.seg-i:hover{color:#395ad2;background:#f2f2f4}
.seg-i.on{background:#eef1ff;color:#395ad2}
button.seg-i{border:0;background:none;cursor:pointer;font-family:inherit;height:28px;padding:0 14px;font-size:13px}
button.seg-i:hover{color:#395ad2;background:#f2f2f4}
button.seg-i.on{background:#eef1ff;color:#395ad2}
.ta{width:100%;min-height:180px;resize:vertical;border:1px solid rgba(28,30,44,.2);border-radius:8px;padding:12px 14px;font:inherit;font-size:14px;line-height:22px;color:rgba(28,30,44,.87);background:#fff;outline:none}
.ta:focus{border-color:#395ad2;box-shadow:0 0 0 3px rgba(57,90,210,.15)}
.ta::placeholder{color:rgba(28,30,44,.38)}
.bell{position:relative;width:40px;height:40px;display:flex;align-items:center;justify-content:center;color:#404564;background:none;border:0;padding:0;cursor:pointer}
.bell .n{position:absolute;top:4px;left:20px;background:#d13842;color:#fff;border:1px solid #fff;border-radius:4px;font-size:10px;line-height:14px;padding:0 5px;font-weight:500}
.acct{display:flex;align-items:center;gap:8px;font-size:14px;line-height:18px;background:none;border:0;padding:0;cursor:pointer;color:rgba(28,30,44,.87);font-family:inherit;white-space:nowrap}
.av{width:36px;height:36px;border-radius:50%;background:#e4e8ff;border:1px solid rgba(28,30,44,.12);display:flex;align-items:center;justify-content:center;color:#395ad2}
.body{flex:1 1 auto;overflow:auto;padding:24px}
.col{width:880px;margin:0 auto;display:flex;flex-direction:column;gap:16px}
.card{background:#fff;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.1);padding:16px}
.h3{font-size:24px;line-height:36px;font-weight:700;margin:0}
.sub1{font-size:16px;line-height:24px;font-weight:700;margin:0}
.b1{font-size:16px;line-height:24px;margin:0}
.b2{font-size:14px;line-height:18px;margin:0}
.cap{font-size:12px;line-height:16px;margin:0;color:rgba(28,30,44,.6)}
.muted{color:rgba(28,30,44,.6)}
.row{display:flex;align-items:center;gap:16px}
.tile{width:56px;height:56px;border-radius:50%;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2;flex:0 0 56px;position:relative}
.tile.done{background:#f0f0f3;color:#8e939b}
.tile .sp{position:absolute;right:-2px;top:-2px;width:22px;height:22px;border-radius:50%;background:#ffc20a;display:flex;align-items:center;justify-content:center;color:#1c1e2c;border:2px solid #fff}
.lo{display:flex;align-items:center;gap:16px;background:#fff;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.1);padding:16px;color:inherit;text-align:left;width:100%;border:0;font-family:inherit;cursor:pointer}
.lo:hover{color:inherit;background:#fafafc}
.lo.off{opacity:.55;cursor:default;box-shadow:none;border:1px solid rgba(28,30,44,.12)}
.lo .t{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:6px}
.lo .t b{font-size:16px;line-height:24px;font-weight:700;display:block}
.lo .t i{font-style:normal;font-size:14px;line-height:18px;color:rgba(28,30,44,.6);display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.chip{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:360px;font-size:12px;line-height:16px;font-weight:700;white-space:nowrap}
.chip.wait{background:#fff3cc;color:#7a5a00}
.chip.review{background:#eef1ff;color:#395ad2}
.chip.done{background:#e6f5ee;color:#1f7a4d}
.chip.late{background:#fbe7e9;color:#d13842}
.chip.pre{background:#ececef;color:rgba(28,30,44,.6)}
.chip.neutral{background:#f2f2f4;color:rgba(28,30,44,.87);font-weight:500}
.chip.lt{background:#f2f2f4;color:rgba(28,30,44,.6);font-weight:700;height:22px;font-size:11px}
.chip.lt.fb{background:#fff3cc;color:#1c1e2c}
.chip.hl{background:#fff3cc;color:#7a5a00;font-weight:500}
.topic{display:flex;align-items:center;gap:8px;margin:4px 0 -6px 4px;font-size:14px;line-height:18px;font-weight:700;color:rgba(28,30,44,.6)}
.topic::before{content:"";width:3px;height:14px;border-radius:2px;background:#395ad2;opacity:.5}
.chip.pick{height:32px;padding:0 14px;background:#fff;border:1px solid rgba(28,30,44,.2);color:rgba(28,30,44,.87);cursor:pointer;font-family:inherit;font-weight:500}
.chip.pick:hover{background:#f2f2f4}
.chip.pick.sel{background:#eef1ff;border-color:#395ad2;color:#395ad2;font-weight:700}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:44px;padding:0 24px;border-radius:1000px;font-size:14px;line-height:18px;font-weight:700;border:0;cursor:pointer;font-family:inherit;white-space:nowrap}
.btn.primary{background:#395ad2;color:#fff}.btn.primary:hover{background:#2c48ae;color:#fff}
.btn.neutral{background:#fff;color:rgba(28,30,44,.87);border:1px solid rgba(28,30,44,.12)}.btn.neutral:hover{background:#f2f2f4;color:rgba(28,30,44,.87)}
.btn.ghost{background:none;color:#395ad2;padding:0 12px}.btn.ghost:hover{background:#eef1ff}
.btn.dis{background:rgba(28,30,44,.12);color:rgba(28,30,44,.38);cursor:default}
.divider{height:1px;background:rgba(28,30,44,.12);margin:4px 0}
.steps{display:flex;align-items:flex-start;gap:0}
.step{flex:1 1 0;display:flex;flex-direction:column;align-items:center;gap:8px;position:relative;text-align:center;padding:0 8px}
.step .dot{width:32px;height:32px;border-radius:50%;background:#fff;border:2px solid rgba(28,30,44,.24);display:flex;align-items:center;justify-content:center;color:rgba(28,30,44,.6);font-weight:700;font-size:14px;z-index:1}
.step.done .dot{background:#395ad2;border-color:#395ad2;color:#fff}
.step.cur .dot{border-color:#395ad2;color:#395ad2;box-shadow:0 0 0 6px #eef1ff}
.step .l{font-size:14px;line-height:18px;font-weight:700}
.step .s{font-size:12px;line-height:16px;color:rgba(28,30,44,.6)}
.step .line{position:absolute;top:15px;left:50%;width:100%;height:2px;background:rgba(28,30,44,.16)}
.step.done .line{background:#395ad2}
.step:last-child .line{display:none}
.crit{display:flex;flex-wrap:wrap;gap:8px}
.drop{border:2px dashed rgba(57,90,210,.45);background:#fafbff;border-radius:8px;padding:28px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}
.filerow{display:flex;align-items:center;gap:12px;border:1px solid rgba(28,30,44,.12);border-radius:8px;padding:12px 16px;background:#fff}
.filerow .ficon{width:40px;height:40px;border-radius:8px;background:#fbe7e9;color:#d13842;display:flex;align-items:center;justify-content:center;flex:0 0 40px}
.shot{position:relative;display:block;border-radius:6px;overflow:hidden;border:1px solid rgba(28,30,44,.12);background:#f2f2f4}
/* on the phone the thumbnails keep the first line and the detail wraps under them */
.mroot .shots{flex-wrap:wrap}
.mroot .shots .shots-txt{order:3;flex:1 1 100%}
.mroot .shots .ibtn{order:2;margin-left:auto}
.shot i{position:absolute;left:2px;top:2px;z-index:1;background:#395ad2;color:#fff;font-size:10px;font-weight:700;font-style:normal;border-radius:4px;padding:0 5px;line-height:15px}
.fb-card{background:#fff;border-radius:8px;border:1px solid rgba(28,30,44,.12);padding:16px;position:relative;display:flex;flex-direction:column;gap:10px}
.fb-card.next{background:#fffbea;border-color:#f2dc8f}
.badge{display:inline-flex;align-items:center;gap:7px;height:26px;padding:0 11px;border-radius:8px;font-size:13px;font-weight:700;align-self:flex-start}
.badge.sum{background:#1c1e2c;color:#fff}
.badge.good{background:#e6f5ee;color:#1f7a4d}
.badge.ask{background:#eef1ff;color:#395ad2}
.badge.todo{background:#fbe7e9;color:#d13842}
.badge.next{background:#ffc20a;color:#1c1e2c}
.badge .n{width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:11px;color:#fff;font-style:normal}
.badge.good .n{background:#1f7a4d}.badge.ask .n{background:#395ad2}.badge.todo .n{background:#d13842}
.q-item.dismissed{opacity:.55}.q-item.added{background:#FFFDF5;box-shadow:inset 3px 0 0 #ED6C02}
.amv{display:inline-flex;align-items:center;gap:6px;font-size:11px;color:#395ad2;background:#eef1ff;border-radius:6px;padding:2px 8px;align-self:flex-start;font-weight:700}
.alock{border:1px dashed rgba(28,30,44,.3);border-radius:8px;padding:12px 14px;background:#fafafa;font-size:14px;line-height:22px}
.fmt{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:12px;border:1px solid rgba(28,30,44,.16);font-size:12px;color:rgba(28,30,44,.7);background:#fff}
.vd{display:inline-flex;align-items:center;height:22px;padding:0 8px;border-radius:6px;font-size:12px;font-weight:700;white-space:nowrap}
.vd.flag{background:#fbe7e9;color:#d13842}.vd.ok{background:#e6f5ee;color:#1f7a4d}.vd.na{background:#ececef;color:rgba(28,30,44,.6)}
.cov{display:grid;grid-template-columns:1fr 1fr;gap:6px 12px}.cov .r{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:13px;padding:4px 0;border-bottom:1px solid rgba(28,30,44,.08)}
.unc{border-bottom:2px dashed #d13842;background:#fff3f4;padding:0 2px;border-radius:2px;cursor:pointer}
.ctag{display:inline-flex;align-items:center;height:22px;padding:0 8px;border-radius:6px;background:#f2f2f4;color:rgba(28,30,44,.6);font-size:12px;font-weight:700;white-space:nowrap}
.quote{margin:0;padding:2px 0 2px 12px;border-left:3px solid #d5d7dd;font-size:14px;line-height:22px;color:rgba(28,30,44,.6)}
.quote.good{border-left-color:#9ddcbb}.quote.ask{border-left-color:#aeb9ea}.quote.todo{border-left-color:#f3b4b8}
.fbody{margin:0;font-size:15px;line-height:1.85;white-space:pre-wrap}
.ref{display:inline-flex;align-items:center;gap:6px;font-size:12px;line-height:16px;color:#395ad2;background:#eef1ff;border-radius:6px;padding:4px 8px;align-self:flex-start}
.jump{position:absolute;right:10px;top:12px;width:32px;height:32px;border-radius:8px;border:0;background:none;color:#395ad2;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.jump:hover{background:#eef1ff}
.raw{font-size:15px;line-height:2;margin:0 0 16px}
.fbm{display:inline;font:inherit;line-height:inherit;text-align:left;border:0;cursor:pointer;background:none;color:inherit;border-radius:4px;padding:1px 2px;box-shadow:inset 0 -2px 0 #9ddcbb;transition:background .2s}
.fbm:hover{background:#f2f2f4}
.fb-card.hit{border-color:#395ad2;box-shadow:0 0 0 3px #eef1ff}
.fbm.ask{box-shadow:inset 0 -2px 0 #aeb9ea}.fbm.todo{box-shadow:inset 0 -2px 0 #f3b4b8}
.fbm .n{display:inline-flex;width:18px;height:18px;border-radius:50%;background:#1f7a4d;color:#fff;font-size:11px;font-style:normal;align-items:center;justify-content:center;vertical-align:middle;margin:-2px 4px 0 0}
.fbm.ask .n{background:#395ad2}.fbm.todo .n{background:#d13842}
.fbm.hit{background:#e6f5ee}.fbm.ask.hit{background:#eef1ff}.fbm.todo.hit{background:#fbe7e9}
.pane{background:#fff;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.1);display:flex;flex-direction:column;min-height:0;overflow:hidden}
.pane-h{padding:12px 20px;border-bottom:1px solid rgba(28,30,44,.12);display:flex;align-items:center;justify-content:space-between;gap:12px;flex:0 0 auto}
.pane-b{padding:20px 24px;overflow:auto;flex:1 1 auto}
.demo{position:absolute;right:20px;bottom:20px;display:inline-flex;align-items:center;gap:10px;background:#1c1e2c;color:#fff;border-radius:1000px;padding:8px 8px 8px 14px;font-size:12px;font-weight:700;box-shadow:0 8px 16px rgba(0,0,0,.25);z-index:5}
.demo:hover{color:#fff;background:#2b2e42}
.demo .tag{background:#ffc20a;color:#1c1e2c;border-radius:1000px;padding:2px 8px;font-size:10px;letter-spacing:.06em}
.tav{width:40px;height:40px;border-radius:50%;background:#dfe4ff;color:#395ad2;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;flex:0 0 40px}
.chk{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid rgba(28,30,44,.08);width:100%;background:none;border-left:0;border-right:0;border-top:0;text-align:left;font-family:inherit;color:inherit;cursor:pointer}
.chk:last-child{border-bottom:0}
.chk .box{width:22px;height:22px;border-radius:6px;border:2px solid rgba(28,30,44,.24);display:flex;align-items:center;justify-content:center;flex:0 0 22px;color:#fff;margin-top:1px}
.chk.on .box{background:#1f7a4d;border-color:#1f7a4d}
.chk .tt{display:flex;flex-direction:column;gap:2px;min-width:0;flex:1 1 auto}
.chk .tt b{font-size:14px;line-height:20px}
.chk.on .tt b{text-decoration:line-through;color:rgba(28,30,44,.6)}
.pc{display:flex;gap:10px;align-items:flex-start;padding:8px 0}
.pc .st{width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 22px;margin-top:1px}
.pc.ok .st{background:#e6f5ee;color:#1f7a4d}.pc.warn .st{background:#fff3cc;color:#7a5a00}.pc.pend .st{background:#ececef;color:rgba(28,30,44,.5)}
.pc .tt{font-size:14px;line-height:22px}
.pc.warn .tt b{color:#7a5a00}
.chg{display:flex;gap:10px;align-items:center;font-size:14px;line-height:22px}
.chg .st{width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 22px}
.chg.done .st{background:#e6f5ee;color:#1f7a4d}.chg.new .st{background:#fbe7e9;color:#d13842}
.kv{display:flex;align-items:center;gap:8px;font-size:13px;line-height:18px;color:rgba(28,30,44,.6);flex-wrap:wrap}
.kv b{color:rgba(28,30,44,.87);font-weight:500}
.inp{border:1px solid rgba(28,30,44,.2);border-radius:8px;padding:10px 12px;font-size:14px;line-height:20px;color:rgba(28,30,44,.45);background:#fff}
/* prototype-only PC / Mobile switch, bottom-left */
.dev{position:absolute;left:20px;bottom:20px;display:inline-flex;align-items:center;gap:2px;background:#1c1e2c;border-radius:1000px;padding:4px;z-index:60;box-shadow:0 8px 16px rgba(0,0,0,.25)}
.dev-i{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 12px;border-radius:1000px;font-size:12px;line-height:16px;font-weight:700;color:rgba(255,255,255,.72);white-space:nowrap}
a.dev-i:hover{color:#fff;background:rgba(255,255,255,.12)}
.dev-i.on{background:#fff;color:#1c1e2c}
.dev.m{left:12px;bottom:14px}
.dev.m .dev-i:not(.on) .dl{display:none}
.dev.m .dev-i:not(.on){padding:0 9px}
.dev.m.nav{bottom:70px}
/* ---------- mobile (375 x 812, Figma [Mobile-View]) ---------- */
.mroot{width:375px;height:812px;display:flex;flex-direction:column;overflow:hidden;background:#f2f2f4;position:relative}
.mroot.dark{background:#000;color:#fff}
.sb{height:44px;flex:0 0 44px;display:flex;align-items:center;justify-content:space-between;padding:0 14px 0 21px;font-size:15px;font-weight:600;letter-spacing:-.17px;position:relative;z-index:20}
.sb .si{display:flex;align-items:center;gap:5px}
.mhdr{height:64px;flex:0 0 64px;background:#fff;border-bottom:1px solid rgba(28,30,44,.12);display:flex;align-items:center;gap:8px;padding:8px 16px;position:relative;z-index:20}
.mhdr .mib{width:40px;height:40px;display:flex;align-items:center;justify-content:center;color:#404564;background:none;border:0;padding:0;flex:0 0 40px;cursor:pointer}
.mhdr .mt{flex:1 1 auto;min-width:0;font-size:20px;line-height:28px;font-weight:700;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mhdr .mt.h2{font-size:28px;line-height:40px}
.mhdr .mav{width:36px;height:36px;border-radius:50%;background:#e4e8ff;border:1px solid rgba(28,30,44,.12);display:flex;align-items:center;justify-content:center;color:#395ad2;flex:0 0 36px}
.mseg{display:inline-flex;align-items:center;border:1px solid rgba(28,30,44,.12);border-radius:1000px;padding:2px;background:#fff;height:30px;gap:1px;flex:0 0 auto}
.mseg .seg-i{height:24px;padding:0 9px;font-size:11px}
.mbody{flex:1 1 auto;overflow:auto;padding:16px 16px 64px;display:flex;flex-direction:column;gap:16px}
.mbody.nav{padding-bottom:124px}
.mnav{position:absolute;left:0;right:0;bottom:0;height:58px;background:#fff;box-shadow:0 -5px 20px rgba(0,0,0,.05);display:flex;align-items:flex-start;padding-top:8px;z-index:20}
.mnav .ni{flex:1 1 0;display:flex;flex-direction:column;align-items:center;gap:2px;font-size:10px;line-height:12px;color:rgba(28,30,44,.48)}
.mnav .ni.on{color:#395ad2}
.banner{background:#395ad2;color:#fff;border-radius:8px;padding:8px 16px;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}
.banner b{font-size:24px;line-height:36px;font-weight:700}
.banner span{font-size:12px;line-height:16px}
.mcard{background:#fff;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.1);padding:16px;display:flex;flex-direction:column;gap:12px}
.mh{font-size:18px;line-height:26px;font-weight:700;margin:0}
.opt{display:flex;align-items:center;gap:14px;padding:12px;border:1px solid rgba(28,30,44,.12);border-radius:8px;background:#fff;color:inherit;text-align:left;font-family:inherit;cursor:pointer;width:100%}
.opt:hover{background:#fafafc;color:inherit}
.opt.pri{border-color:#395ad2;background:#f7f8ff}
.opt .oi{width:48px;height:48px;border-radius:50%;background:#eef1ff;color:#395ad2;display:flex;align-items:center;justify-content:center;flex:0 0 48px}
.opt.pri .oi{background:#395ad2;color:#fff}
.opt .ot{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:2px}
.opt .ot b{font-size:15px;line-height:22px}
.opt .ot span{font-size:12px;line-height:16px;color:rgba(28,30,44,.6)}
.mbtn{display:flex;align-items:center;justify-content:center;gap:8px;height:48px;border-radius:1000px;font-size:15px;font-weight:700;border:0;cursor:pointer;font-family:inherit;width:100%;white-space:nowrap}
.mbtn.primary{background:#395ad2;color:#fff}.mbtn.primary:hover{background:#2c48ae;color:#fff}
.mbtn.neutral{background:#fff;color:rgba(28,30,44,.87);border:1px solid rgba(28,30,44,.12)}
.mbtn.dis{background:rgba(28,30,44,.12);color:rgba(28,30,44,.38);cursor:default}
.vsteps{display:flex;flex-direction:column}
.vstep{display:flex;gap:12px;align-items:flex-start;position:relative;padding-bottom:18px}
.vstep:last-child{padding-bottom:0}
.vstep .dot{width:28px;height:28px;border-radius:50%;background:#fff;border:2px solid rgba(28,30,44,.24);display:flex;align-items:center;justify-content:center;color:rgba(28,30,44,.6);font-weight:700;font-size:13px;flex:0 0 28px;z-index:1}
.vstep.done .dot{background:#395ad2;border-color:#395ad2;color:#fff}
.vstep.cur .dot{border-color:#395ad2;color:#395ad2;box-shadow:0 0 0 5px #eef1ff}
.vstep .line{position:absolute;left:13px;top:28px;bottom:0;width:2px;background:rgba(28,30,44,.16)}
.vstep.done .line{background:#395ad2}
.vstep:last-child .line{display:none}
.vstep .tt{display:flex;flex-direction:column;gap:2px;padding-top:3px}
.vstep .tt b{font-size:14px;line-height:20px}
.vstep .tt span{font-size:12px;line-height:16px;color:rgba(28,30,44,.6)}
/* camera & crop (unifiedapp snap UX, dark) */
.desk{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 32%,#4b433c 0%,#2a2521 58%,#171412 100%)}
.paper{position:absolute;box-shadow:0 12px 30px rgba(0,0,0,.55);border-radius:2px;overflow:hidden;background:#fdfdfb}
.paper svg{display:block;width:100%;height:100%}
.cam-scrim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0 13%,transparent 26% 60%,rgba(0,0,0,.62) 76%,rgba(0,0,0,.78));pointer-events:none}
.ctop{position:absolute;left:0;right:0;top:44px;height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;z-index:30;color:#fff}
.ctop.flow{position:static;flex:0 0 56px}
.ctop .t{font-size:16px;font-weight:700;flex:1 1 auto;text-align:center}
.cbtn{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.12);border:0;display:flex;align-items:center;justify-content:center;color:#fff;cursor:pointer;padding:0;flex:0 0 40px}
.cbtn:hover{background:rgba(255,255,255,.22);color:#fff}
.cpill{height:30px;padding:0 12px;border-radius:15px;border:1px solid rgba(255,255,255,.32);background:rgba(40,40,42,.5);color:#fff;font-size:13px;font-weight:600;display:flex;align-items:center;gap:6px;white-space:nowrap}
.guide{position:absolute;z-index:25;pointer-events:none}
.guide i{position:absolute;width:28px;height:28px;border:3px solid #fff;border-radius:3px}
.guide i.tl{left:-2px;top:-2px;border-right:0;border-bottom:0}.guide i.tr{right:-2px;top:-2px;border-left:0;border-bottom:0}
.guide i.bl{left:-2px;bottom:-2px;border-right:0;border-top:0}.guide i.br{right:-2px;bottom:-2px;border-left:0;border-top:0}
.chint{position:absolute;left:0;right:0;bottom:184px;text-align:center;color:#fff;font-size:14px;font-weight:600;text-shadow:0 1px 6px rgba(0,0,0,.6);z-index:25;margin:0}
.shutter-row{position:absolute;left:0;right:0;bottom:64px;height:72px;display:flex;align-items:center;justify-content:center;z-index:30}
.shutter{width:68px;height:68px;border-radius:50%;background:#395ad2;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 22px rgba(57,90,210,.55),0 0 0 4px rgba(255,255,255,.9);color:#fff}
.shutter:hover{background:#2c48ae;color:#fff}
.gbtn{position:absolute;top:50%;transform:translateY(-50%);width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.14);border:0;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.gbtn.l{left:64px}.gbtn.r{right:64px}
.gbtn .b{position:absolute;right:-4px;top:-4px;min-width:18px;height:18px;border-radius:9px;background:#ffc20a;color:#1c1e2c;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;padding:0 5px}
.photo{position:relative;flex:1 1 auto;min-height:0;margin:12px 16px 0;background:#1c1c1e;border-radius:6px;overflow:hidden}
.veil{position:absolute;background:rgba(20,20,22,.78);pointer-events:none}
.band{position:absolute;border:2px solid #395ad2;border-radius:5px;box-shadow:0 0 0 2px rgba(255,255,255,.85)}
.hd{position:absolute;width:16px;height:16px;border-radius:50%;background:#395ad2;border:2px solid #fff;z-index:4}
.hd.tl{top:-9px;left:-9px}.hd.tr{top:-9px;right:-9px}.hd.bl{bottom:-9px;left:-9px}.hd.br{bottom:-9px;right:-9px}
.cctl{flex:0 0 auto;display:flex;flex-direction:column;gap:10px;padding:14px 16px 20px}
.crop-cap{text-align:center;color:#fff;font-size:15px;font-weight:600;margin:0;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.ctools{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.tool{height:36px;padding:0 14px;border-radius:18px;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);color:#fff;font-size:13px;font-weight:700;display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-family:inherit;white-space:nowrap}
.tool:hover{background:rgba(255,255,255,.18);color:#fff}
.tool.on{background:#fff;color:#1c1e2c;border-color:#fff}
.cnote{color:rgba(255,255,255,.72);font-size:12px;margin:0}
.thumbs{display:flex;align-items:flex-start;gap:14px}
.thumb-w{display:flex;flex-direction:column;align-items:center;gap:6px;color:rgba(255,255,255,.9);font-size:12px}
.thumb{width:56px;height:56px;border-radius:7px;overflow:hidden;border:2px solid rgba(255,255,255,.45);background:#111;position:relative;display:flex;align-items:center;justify-content:center}
.thumb.on{border-color:#fff}
.thumb .no{position:absolute;left:2px;top:2px;background:#395ad2;color:#fff;font-size:10px;font-weight:700;border-radius:4px;padding:1px 5px}
.thumb.add{border:2px dashed rgba(255,255,255,.75);background:none;color:#fff}
.thumb.add:hover{background:rgba(255,255,255,.1);color:#fff}
.crop-next{align-self:flex-end;height:52px;padding:0 24px;border-radius:26px;border:0;background:#395ad2;color:#fff;font-size:16px;font-weight:700;display:inline-flex;align-items:center;gap:8px;box-shadow:0 6px 20px rgba(57,90,210,.45)}
.crop-next:hover{background:#2c48ae;color:#fff}
/* pages review (light) */
.pstrip{display:flex;gap:12px;align-items:flex-start;overflow-x:auto;padding:2px}
.pth{width:72px;height:92px;border-radius:8px;overflow:hidden;border:2px solid rgba(28,30,44,.12);background:#e9e9ec;position:relative;flex:0 0 72px;display:flex;align-items:center;justify-content:center;padding:0;cursor:pointer}
.pth.on{border-color:#395ad2;box-shadow:0 0 0 2px #eef1ff}
.pth .no{position:absolute;left:4px;top:4px;background:#395ad2;color:#fff;font-size:10px;font-weight:700;border-radius:4px;padding:1px 5px}
.pth.add{border:2px dashed rgba(57,90,210,.5);background:#fafbff;color:#395ad2}
.pth.add:hover{background:#eef1ff;color:#395ad2}
.preview{position:relative;height:300px;border-radius:8px;background:#e9e9ec;overflow:hidden;display:flex;align-items:center;justify-content:center}
.preview .pg{position:absolute;right:10px;bottom:10px;background:rgba(28,30,44,.75);color:#fff;font-size:12px;font-weight:700;border-radius:1000px;padding:3px 10px}
/* feedback: bottom sheet */
.scrim{position:absolute;inset:0;background:rgba(28,30,44,.38);z-index:39;border:0;padding:0;cursor:pointer}
.sheet{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:16px 16px 0 0;box-shadow:0 -8px 24px rgba(0,0,0,.18);padding:8px 20px 56px;z-index:40;display:flex;flex-direction:column;gap:12px;max-height:74%;overflow:auto}
.grab{width:40px;height:4px;border-radius:2px;background:rgba(28,30,44,.2);margin:0 auto 4px;flex:0 0 4px}
.sheet .fbody{font-size:14px;line-height:1.8}
.sheet-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;padding-top:4px;border-top:1px solid rgba(28,30,44,.12)}
.snb{height:40px;padding:0 14px;border-radius:1000px;border:1px solid rgba(28,30,44,.12);background:#fff;color:rgba(28,30,44,.87);font-size:13px;font-weight:700;display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-family:inherit}
.snb:hover{background:#f2f2f4}
.sx{position:absolute;right:12px;top:12px;width:32px;height:32px;border-radius:50%;border:0;background:#f2f2f4;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#404564;padding:0}
.mraw{font-size:14px;line-height:1.9;margin:0 0 12px}
.pts{display:flex;gap:8px;flex-wrap:wrap}
.pt{height:30px;padding:0 10px;border-radius:1000px;border:1px solid rgba(28,30,44,.12);background:#fff;font-size:12px;font-weight:700;display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-family:inherit;color:rgba(28,30,44,.87)}
.pt:hover{background:#f2f2f4}
.pt.hit{border-color:#395ad2;background:#eef1ff}

.ppdf{background:#fff;border:1px solid rgba(28,30,44,.12);border-radius:6px;padding:20px 24px;display:flex;flex-direction:column;gap:12px;box-shadow:0 8px 16px rgba(0,0,0,.08)}
.ppdf.m{padding:14px;gap:10px}
.pq{position:relative;display:flex;flex-direction:column;gap:6px;text-align:left;border:2px dashed rgba(28,30,44,.18);border-radius:6px;padding:10px 12px 10px 14px;background:#fff;font-family:inherit;color:inherit;cursor:pointer}
.pq:hover{border-color:rgba(57,90,210,.5)}
.pq.on{border:2px solid #395ad2;box-shadow:0 0 0 3px rgba(57,90,210,.18);background:#f7f8ff}
.pq .pno{position:absolute;left:-10px;top:-10px;width:22px;height:22px;border-radius:50%;background:#395ad2;color:#fff;font-size:12px;font-weight:700;display:none;align-items:center;justify-content:center}
.pq.on .pno{display:flex}
.popt{display:flex;align-items:center;gap:12px;width:100%;text-align:left;border:1.5px solid rgba(28,30,44,.16);border-radius:10px;padding:12px 14px;background:#fff;font-family:inherit;color:inherit;font-size:15px;line-height:22px;cursor:pointer}
.popt:hover{background:#fafafc}
.popt .mk{width:22px;height:22px;border-radius:50%;border:2px solid rgba(28,30,44,.24);flex:0 0 22px;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:#fff}
.popt.ok{border-color:#1f7a4d;background:#e6f5ee}.popt.ok .mk{background:#1f7a4d;border-color:#1f7a4d}
.popt.ng{border-color:#d13842;background:#fbe7e9}.popt.ng .mk{background:#d13842;border-color:#d13842}
.popt.dis{cursor:default}
.pfb{border-radius:10px;padding:12px 14px;font-size:14px;line-height:22px}
.pfb.ok{background:#e6f5ee;color:#1f7a4d}.pfb.ng{background:#fbe7e9;color:#8a1f2a}
.pfb b{display:block;margin-bottom:2px}
.prange{width:100%;accent-color:#395ad2;height:32px}
.pspin{width:44px;height:44px;border-radius:50%;border:4px solid rgba(57,90,210,.2);border-top-color:#395ad2;animation:pspin 1s linear infinite}
@keyframes pspin{to{transform:rotate(360deg)}}
.psq{padding:12px 0;border-top:1px solid rgba(28,30,44,.1);font-size:14px;line-height:22px}
.psq b{display:inline-block;width:40px}
.psq ol{margin:6px 0 0 40px;padding-left:18px}
.lo.on{border-color:#395ad2!important;box-shadow:0 0 0 3px rgba(57,90,210,.15)}
.gsheet{background:#fff;border:1px solid #E0E0E0;box-shadow:0 1px 3px rgba(0,0,0,.12);padding:22px 26px;display:flex;flex-direction:column;gap:10px;font-size:11px;color:#424242}
.gsheet .ln{height:8px;border-radius:2px;background:#EEEEEE}
.gsheet .q{display:flex;align-items:center;gap:10px;padding:6px 0;border-bottom:1px dashed #EEEEEE}
.gsheet .q b{width:34px;color:#212121}.gsheet .q .ln{flex:1}
.gsheet .q .box{width:64px;height:22px;border:1px solid #9E9E9E;border-radius:2px;display:inline-flex;align-items:center;justify-content:center;font-family:'Noto Sans JP',sans-serif;font-weight:500;color:#1A237E}
.gsheet .q .ai{width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700}
.gsheet .q .ai.o{color:#2E7D32;border:2px solid #2E7D32}.gsheet .q .ai.x{color:#C62828}
/* AI Grading — the student's paper submission */
.qphoto{position:relative;display:inline-block;border-radius:8px;overflow:hidden;background:#2a2521}
.qphoto .desk{position:absolute;inset:0}
.qphoto .qsheet{position:absolute;left:8%;top:5%;width:84%;transform:rotate(-2deg);box-shadow:0 12px 30px rgba(0,0,0,.55)}
.qphoto .gsheet{padding:14px 16px;gap:6px;font-size:10px;border:0}
.qphoto .gsheet .q{padding:4px 0}
.qphoto .gsheet .q .box{width:56px;height:18px;font-size:10px;border-color:#BDBDBD;font-family:'Noto Sans JP',sans-serif;font-style:italic;color:#1A237E}
.qcar{position:relative;display:flex;align-items:center;justify-content:center;background:#e9e9ec;border-radius:8px;overflow:hidden}
.qcar .nv{position:absolute;top:50%;transform:translateY(-50%);width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.92);border:0;display:flex;align-items:center;justify-content:center;color:#1c1e2c;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.2)}
.qcar .nv.l{left:10px}.qcar .nv.r{right:10px}
.qcar .pg{position:absolute;right:10px;bottom:10px;background:rgba(28,30,44,.75);color:#fff;font-size:12px;font-weight:700;border-radius:1000px;padding:3px 10px}
.qcar .del{position:absolute;right:10px;top:10px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.92);border:0;display:flex;align-items:center;justify-content:center;color:#d13842;cursor:pointer}
.qopt{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;height:120px;border-radius:12px;border:1.5px solid rgba(28,30,44,.16);background:#fff;color:#1c1e2c;font-weight:700;font-size:14px;cursor:pointer;font-family:inherit;flex:1 1 0}
.qopt.pri{border-color:#395ad2;background:#eef1ff;color:#395ad2}
.qopt:hover{background:#fafbff;color:inherit}.qopt.pri:hover{background:#e3e8ff;color:#395ad2}
.qtips{background:#fffdf4;border:1px solid #f2e8c4;border-radius:8px;padding:14px 16px;color:#a27a23;font-size:13px;line-height:20px}
.qtips b{display:block;font-size:14px;margin-bottom:6px}
.qtips ul{margin:0;padding-left:16px}
.qbanner{display:flex;gap:10px;align-items:flex-start;border-radius:8px;padding:12px 14px;font-size:14px;line-height:20px}
.qbanner.ai{background:#eef1ff;color:#2c48ae}.qbanner.ok{background:#e6f5ee;color:#1f7a4d}
.qrow-s{display:flex;align-items:center;gap:8px 10px;flex-wrap:wrap;padding:10px 14px;border-radius:8px;border:1px solid rgba(28,30,44,.1);background:#fff}
.qrow-s b{font-size:14px;min-width:44px}
.qrow-s .qfb{flex:1 1 100%;font-size:13px;line-height:19px;color:rgba(28,30,44,.72)}
.qrow-s .qsv{margin-left:auto;display:flex;align-items:baseline;gap:2px}
.qrow-s .qmax{font-size:13px;font-weight:700;color:rgba(28,30,44,.45)}
.qsc{width:44px;height:36px;border:1.5px solid rgba(28,30,44,.16);border-radius:8px;text-align:center;font-size:16px;font-weight:700;font-family:inherit;background:#fff;color:inherit;display:inline-flex;align-items:center;justify-content:center;padding:0}
.qsc.ro{border-color:transparent;background:transparent;width:auto;padding:0 2px}
.qrow-s.full{background:#f2fcf5;border-color:#d1f0d9}.qrow-s.full .qsc{color:#38a169;border-color:#d1f0d9}
.qrow-s.zero{background:#fcf3f3;border-color:#f2d6d6}.qrow-s.zero .qsc{color:#d9534f;border-color:#f2d6d6}
.qrow-s.part{background:#fff9e6;border-color:#f2e8c4}.qrow-s.part .qsc{color:#ad8200;border-color:#f2e8c4}
.qtotal{display:flex;align-items:center;justify-content:space-between;background:#395ad2;color:#fff;border-radius:8px;padding:10px 16px;font-size:14px;font-weight:700}
.qtotal b{font-size:24px;line-height:32px}.qtotal b i{font-style:normal;font-size:14px;opacity:.75;margin-left:2px}
.qprog{height:10px;border-radius:999px;background:#ececef;overflow:hidden}.qprog i{display:block;height:100%;background:#395ad2;border-radius:999px;transition:width .3s}
.qerr{position:absolute;inset:0;background:rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;z-index:50;padding:24px}
.qerr .bx{background:#fff;border-radius:12px;padding:24px;width:100%;max-width:360px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:10px;box-shadow:0 12px 32px rgba(0,0,0,.3)}
.qerr .ic{width:56px;height:56px;border-radius:50%;background:#fbe7e9;color:#d13842;display:flex;align-items:center;justify-content:center}
.qkv{display:flex;flex-direction:column;gap:2px}.qkv .k{font-size:12px;color:rgba(28,30,44,.6)}.qkv .v{font-size:14px;font-weight:700}
.qcheck{width:72px;height:72px;border-radius:50%;background:#1f7a4d;display:flex;align-items:center;justify-content:center;color:#fff}
.qhead{display:flex;align-items:center;gap:12px;background:#1c1e2c;color:#fff;border-radius:8px;padding:12px 16px}
.qhead b{font-size:20px;line-height:26px}.qhead span{font-size:13px;opacity:.85}
.qsum{display:flex;flex-direction:column;gap:4px;border-left:4px solid;border-radius:6px;padding:10px 14px;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.08);font-size:14px;line-height:21px}
.qsum b{font-size:14px}.qsum.s{border-color:#1f7a4d}.qsum.i{border-color:#395ad2}.qsum.f{border-color:#1c1e2c}
.qsum s{background:#fbe7e9;color:#8a1f2a;padding:0 3px;border-radius:3px}.qsum mark{background:#e6f5ee;color:#1f7a4d;padding:0 3px;border-radius:3px;font-weight:700}
.bub{max-width:82%;border-radius:14px;padding:10px 14px;font-size:14px;line-height:21px}
.bub.u{align-self:flex-end;background:#395ad2;color:#fff;border-bottom-right-radius:4px}
.bub.a{align-self:flex-start;background:#fff;border:1px solid rgba(28,30,44,.12);border-bottom-left-radius:4px}
.bub.n{align-self:flex-start;background:#eef1ff;color:#2c48ae;font-size:13px}
.bub .src{display:block;font-size:11px;color:rgba(28,30,44,.55);margin-top:4px}
.chipq{border:1.5px solid #395ad2;color:#395ad2;background:#fff;border-radius:1000px;padding:6px 14px;font-size:13px;font-weight:700;font-family:inherit;cursor:pointer;text-align:left}
.chipq:hover{background:#eef1ff}
.chatin{display:flex;gap:8px;align-items:center;background:#fff;border:1.5px solid rgba(28,30,44,.16);border-radius:1000px;padding:4px 4px 4px 16px}
.chatin input{flex:1;border:0;outline:0;font:inherit;font-size:14px;background:transparent;min-width:0}
"""
HELMET = ('<helmet><link rel="preconnect" href="https://fonts.googleapis.com">'
          '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&amp;display=swap" rel="stylesheet">'
          f'<style>{CSS}</style></helmet>')

# ---------- strings ----------
JA = dict(
    lang="ja", student="山田 花子", back="もどる", menu="メニュー", notif="お知らせ 6件", lang_aria="言語", sep="・",
    crumb_course="コース", crumb_study="学習", todo="やること",
    course="地域環境統計学", course_meta="応用社会学部 2年 ・ 安本 正義 先生 ・ 木曜 3限",
    progress="全16回 ・ 第7回まで公開", book="教材：地域環境統計学 テキスト（2026年度）",
    t71="7-1　相関分析", t72="7-2　仮説検定", t61="6-1　相関と外れ値", t81="8-1　回帰分析", lt_video="動画", lt_doc="資料", lt_file="ファイル", lt_fb="フィードバック",
    lo_fb7_name="第7回 演習レポート", lo_fb6_name="第6回 演習レポート", lo_ref6_name="第6回 週のふりかえり", lo_fb8_name="第8回 演習レポート",
    wk7="第7回　データの分析と仮説検定", wk7_pub="11月6日 公開",
    wk6="第6回　相関と外れ値", wk6_pub="10月30日 公開",
    wk8="第8回　回帰分析の基礎", wk8_from="11月20日から",
    lo_video="第7回 講義動画", lo_video_s="42分 ・ 視聴済み",
    lo_pdf="第7回 講義資料（PDF）", lo_pdf_s="24ページ ・ 閲覧済み",
    lo_xlsx="第7回 演習ファイル（Excel）", lo_xlsx_s="都道府県別データ.xlsx ・ ダウンロード済み",
    lo_fb7="第7回 演習 のフィードバック", lo_fb_s="提出した演習レポートへのコメント",
    chip_notsub="未提出 ・ 11月13日まで",
    lo_fb6="第6回 演習 のフィードバック",
    lo_ref6="第6回 週のふりかえり のフィードバック", lo_ref_s="300字のふりかえり",
    chip_returned="返却済み",
    lo_fb8="第8回 演習 のフィードバック", lo_fb8_s="11月20日 開始 ・ 開始日になると「やること」に表示されます", chip_pre="開始前",
    a_crumb="地域環境統計学 ／ 第7回", a_h="第7回 演習：都道府県別データの相関分析",
    a_meta="安本 正義 先生 ・ 11月6日 出題", a_due="11月13日 23:59 まで",
    a_desc="総務省「社会生活統計指標」の都道府県別データから2つの変数を選び、Excel で相関係数を求めて散布図を作成してください。結果の解釈と、有意性の確認までを A4 2枚程度のレポートにまとめて提出します。",
    a_crit_h="コメントの観点",
    criteria=["Excelスキル","図表の見やすさ","統計処理","解釈","論理構成","生成AIリテラシー"],
    a_flow_h="提出してから返却まで",
    steps=[("提出する","ファイル・写真をアップロード"),("先生がフィードバック","期限のあとに返却"),("返却","お知らせが届きます")],
    a_upload_h="答案を提出する", a_upload_meta="PDF ・ Word ・ Excel ・ PowerPoint ・ 写真（JPG / PNG / HEIC） ・ 20MB まで",
    a_drop="ファイルや写真をここにドロップ", a_drop_s="Excel も PowerPoint もそのまま提出できます。手書きの答案は撮影した写真をまとめてアップロードできます",
    a_photo="答案の写真を選ぶ", a_photo_s="複数枚まとめて選べます。ページ順に並びます",
    a_photos_name="答案の写真 3枚", a_photos_meta="JPG ・ 合計 4.1 MB ・ ページ順 ・ いま選択", a_photos_add="写真を追加",
    a_mode_file="ファイル・写真をアップロード", a_mode_text="AIに質問する", a_q_reply="いい質問ですね。課題が何を比べるよう求めているか、もう一度見てみましょう。選んだ2つの変数は何ですか。まず散布図にすると何が見えそうですか。第7回スライドの12〜15ページに読み取り方があります。", a_q_who="AI", a_q_more="「AIに質問」で続ける",
    a_ta_ph="提出する前に、この課題について質問できます。例：どこから始めればよいですか。",
    a_ta_target="目安 300字", a_ta_unit="文字", a_ta_note="AIはヒントと参照先を示します。答えは出しません。質問は提出にはなりません。",
    a_ta_confirm="質問を送る", a_ta_confirm_note="", a_ta_confirmed="あなたの質問", a_ta_edit="別の質問をする",
    a_pick="ファイルを選ぶ", a_note="提出すると先生に届きます。フィードバックは期限のあとに返却されます。",
    a_submit="この答案を提出する", a_file="第7回_演習_山田花子.pdf", a_file_meta="3ページ ・ 1.2 MB ・ いま選択", a_remove="ファイルを外す",
    pf_h="提出前のAIフィードバック", pf_note="提出する前に、下書きへのAIフィードバックを何度でも受けられます（締切まで）。先生の確認はなく、提出回数には数えません。", pf_btn="下書きにフィードバックをもらう", pf_count="下書きチェック 2回", pf_hist_h="これまでに受けたフィードバック", pf_hist=[("下書き 2", "11/10 21:14", "改善点 3件 ・ 有意性の検定が未記載"), ("下書き 1", "11/9 18:02", "改善点 5件 ・ 散布図の軸ラベルなし")], pf_open="開く", pf_hist_ret=[("返却されたフィードバック", "11/13 18:42", "コメント 3件 ・ 先生からのひとこと", "04-Feedback")], pf_hist_note="下書きへのフィードバックは先生には届きません。提出後に返却されるフィードバックもここに並びます。",
    decl_h="AI 利用の申告", decl_sub="任意",
    decl_note="申告は、安本先生が「生成AIリテラシー」の観点を見るときに参照します。AI がこれを使って不正を判定することはありません。",
    decl=["使っていない","数式・関数の確認","文章の校正","構成の相談"], decl_kept="AI の文をそのまま残した箇所があれば書いてください（任意）",
    p_chip="フィードバック待ち", p_h="提出しました", p_received="11月11日 14:32 に受け付けました",
    p_steps=[("提出","11月11日 14:32"),("先生がフィードバック","期限のあとに返却されます"),("返却","届いたらお知らせします")],
    p_teacher_h="先生からフィードバックが届きます",
    p_teacher_body="期限（{due}）のあと、先生からフィードバックが返却されます。届いたらここに表示され、お知らせでもお伝えします。",
    p_teacher_cap="",
    p_expect="フィードバックが届いたら、お知らせでお伝えします。",
    p_sub_h="提出したもの", p_file_meta="3ページ ・ 1.2 MB ・ 11月11日 14:32", p_view="提出物を見る", p_replace="ファイルを差し替える", p_replace_note="期限の 11月13日 23:59 までは差し替えできます。", p2_replace_note="期限の 11月20日 23:59 までは差し替えできます。", p_due1="11月13日 23:59", p_due2="11月20日 23:59", p_msg="先生にメッセージ",
    p_demo="先生が確認して返却する", tav="安",
    p2_chip="2回目 ・ フィードバック待ち", p2_received="11月19日 16:05 に受け付けました", p2_step1="11月19日 16:05",
    p2_file_meta="3ページ ・ 1.3 MB ・ 11月19日 16:05",
    f_draft_chip="下書き 2 ・ 提出ではありません", f_draft_meta="下書きチェック 11月10日 21:14 ・ 先生には届きません ・ 締切まで何度でも", f_draft_back="課題に戻って提出する", f_draft_note="このフィードバックは下書きに対するものです。直したら課題画面から提出してください。先生の確認はなく、提出回数には数えません。",
    f_chip="返却済み ・ 11月13日", f_meta="提出 11月11日 14:32 ・ 返却 11月13日 18:42",
    f_decl_echo="AI 利用の申告: 数式・関数の確認 ・ 残した文: なし",
    f_ask_ai="AIに質問", f_chat_title="AIに質問", f_chat_titles={"pc": "返却画面 — AIに質問（問い返しのみ）", "m": "モバイル — AIに質問（問い返しのみ）"},
    f_chat_ctx="質問しているコメント", f_chat_lvl="ヒントのみ ・ 答えは出ません", f_chat_note="AIは答えを言わず、どこを見直すか・教材のどこを読むかを示します。この対話は先生も見ることができます。",
    f_chat_u1="「相関がある＝因果がある」じゃないなら、正しい解釈は何て書けばいい？",
    f_chat_a1="ヒント：r = 0.42 が言えるのは「向き」と「強さ」までです。「人口密度が高いから所得が高い」という一文は、相関から因果へ飛んでいます。教科書 第7回 §3 の「相関と因果」の段落を読み直して、逆向きの説明（所得の高い地域に人が集まる）が同じデータで成り立つかを確かめてみてください。",
    f_chat_src="教科書 第7回 §3 擬似相関",
    f_chat_a1b="書き直したら、もう一度ここで聞いてください。答えそのものは出しません。",
    f_chat_chips=["答えを教えて", "第三の変数って何？", "例を一つ出して"],
    f_chat_a2="答えそのものは出せません（このLOはヒントまでです）。見る場所：第7回 §3「第三の変数」。あなたの都道府県データで、人口密度と所得の両方に効きそうな要因を一つ探してみてください。",
    f_chat_generic="教科書 第7回 §3 に手がかりがあります。該当箇所を読んで、自分の言葉で一文にすると、どうなりますか。",
    f_chat_ph="質問を入力…",
    f_ask="先生に質問する", f_resubmit="修正して再提出する", f_resub_due="再提出は 11月20日 23:59 まで", f_pages="3ページ", f_save="コメントを PDF で保存",
    f_legend="コメントの番号は本文の下線と対応しています",
    f_raw_title="第7回 演習　都道府県別データによる相関分析", f_raw_meta="応用社会学部 2年　山田 花子　　提出: 2026年11月11日",
    raw=[
        '本演習では、総務省「社会生活統計指標」から47都道府県の人口密度と一人当たり県民所得のデータを取得し、両者の関係を分析した。Excel の CORREL 関数を用いて相関係数を算出したところ、r = 0.62 となり、正の相関が確認された。',
        '散布図を作成した結果、東京都が他の道府県から大きく離れた位置にあることが分かった。そこで東京都を除いて再計算すると r = 0.41 に低下し、東京都の値が相関係数を押し上げていることが確認できた。',
        'この結果から、人口密度が高い地域ほど所得が高くなるといえる。都市部に企業が集中し、雇用機会が多いためだと考えられる。',
        '有意性を確認するため T.TEST 関数を実行したところ、p 値は 0.03 であった。したがって帰無仮説は棄却され、2つの変数の間には統計的に有意な関係があるといえる。',
        '今後は、第三の変数として高齢化率を加えた分析を行い、地域差の背景をより多角的に捉えたい。',
    ],
    f_tnote_h="先生からのひとこと",
    f_tnote="東京都を除いて再計算したところ、よく気づきました。②の点は次回の授業でも取り上げるので、自分の考えを用意しておいてください。",
    f_hl="この提出は、先生がクラスで紹介する例に選びました",
    f_sum="まとめ",
    f_sum_body="相関係数の算出から外れ値の検討、有意性の確認まで、分析の手順が一通り押さえられています。とくに東京都を除いて再計算した判断は、データを鵜呑みにしない姿勢としてすばらしいです。一方で、相関から因果へと一足で進んでいる箇所と、T.TEST の使い方には見直す余地があります。再提出では「このデータから言えること」と「言えないこと」の線引きを意識してみましょう。",
    labels={"good":"優れた点","ask":"問いかけ","todo":"改善点"},
    cards=[
        ("good","統計処理","そこで東京都を除いて再計算すると r = 0.41 に低下し、東京都の値が相関係数を押し上げていることが確認できた。",
         "外れ値の影響を疑い、除外前後の相関係数を並べて示した点がとても良いです。数値がどう変わったかを具体的に書いているので、読む側も判断の根拠を追うことができます。第6回で扱った「外れ値の扱い」がしっかり生かされています。",
         "第6回 講義資料 p.14「外れ値と相関係数」"),
        ("ask","解釈","この結果から、人口密度が高い地域ほど所得が高くなるといえる。",
         "相関係数が正だったことから「人口密度が高いほど所得が高くなる」と述べていますが、これは因果関係の主張になっています。逆に「所得が高い地域に人が集まる」という説明も、同じデータから成り立ちませんか。相関と因果のちがいを、この文の前後で一度整理してみてください。",
         "第5回 講義資料 p.8「相関と因果」"),
        ("todo","統計処理","有意性を確認するため T.TEST 関数を実行したところ、p 値は 0.03 であった。",
         "T.TEST は2つのグループの平均の差を検定する関数です。2つの変数の相関が有意かどうかを調べたい場合は、相関係数の検定（t = r√(n−2) ／ √(1−r²)）を用います。どの検定が何を調べているのかを講義資料の表で確認してから、計算式を書き直してみましょう。",
         "第7回 講義資料 p.11「検定の使い分け」"),
    ],
    next_h="次の一歩",
    next_body="③の検定を書き直し、②の文は「相関がある」までの主張にとどめてから再提出しましょう。第7回資料 p.11 の表を見て、使った検定の名前を一行で書き添えてください。",
    f_footer="",
    f_jump="本文の該当箇所を見る",
    # resubmit
    r_title="第7回 演習 のフィードバック ― 2回目の提出", r_h="2回目の提出", r_due="11月20日 23:59 まで",
    r_prev_h="前回のコメント", r_prev_sub="直したものにチェックを入れてください", r_keep="維持できているか確認",
    r_self_h="自己チェック", r_self=["自分の言葉で書き直した","AI の文をそのまま使った箇所がある"],
    r_self_note="正直に答えて大丈夫です。先生が次の指導に使います。",
    r_submit="2回目を提出する", r_file="第7回_演習_山田花子_v2.pdf", r_file_meta="3ページ ・ 1.3 MB ・ いま選択",
    r_note="提出すると先生に届きます。前回のコメントが直っているかも見てもらえます。",
    # feedback 2
    f2_chip="返却済み ・ 11月21日", f2_meta="2回目 ・ 提出 11月19日 16:05 ・ 返却 11月21日 17:10",
    f2_raw_meta="応用社会学部 2年　山田 花子　　2回目の提出: 2026年11月19日",
    f2_since={0: "前回の② ― 直りました", 1: "前回の③ ― 直りました", 2: "新しいコメント"},
    f2_chg=[("done","③ 検定の使い分け（統計処理）― 直りました"),("done","② 相関と因果（解釈）― 直りました"),("new","新しいコメント 1件（論理構成）")],
    f2_own="前回の指摘箇所は、自分の言葉で書き直されています。", f2_self_echo="自己チェック: 自分の言葉で書き直した",
    f2_tnote="検定をきちんと直せています。②も「相関がある」までにとどめた書き方になり、ぐっと良くなりました。冒頭に問いを一文置けば、レポートとして完成です。",
    f2_sum_body="前回の2つの改善点が、どちらも自分の言葉で直されています。検定は相関係数の検定に置き換わり、計算過程も示されました。解釈も「相関がある」までにとどめ、逆の説明があり得ることまで書けています。残るのは構成です。冒頭に「何を明らかにしたいのか」が書かれていないため、結論で答えている問いが読者に見えません。",
    raw2=[
        '本演習では、総務省「社会生活統計指標」から47都道府県の人口密度と一人当たり県民所得のデータを取得し、両者の関係を分析した。Excel の CORREL 関数を用いて相関係数を算出したところ、r = 0.62 となり、正の相関が確認された。',
        '散布図を作成した結果、東京都が他の道府県から大きく離れた位置にあることが分かった。そこで東京都を除いて再計算すると r = 0.41 に低下し、東京都の値が相関係数を押し上げていることが確認できた。',
        'この結果から、人口密度と所得の間には正の相関があるといえる。ただし、これは「人口密度が高いから所得が高い」ことを示すものではなく、所得の高い地域に人が集まるという逆の説明も同じデータから成り立つ。',
        '相関係数の有意性を確認するため、t = r√(n−2) ／ √(1−r²) により t 値を求めたところ t = 5.30（自由度 45）となり、p < 0.01 で有意であった。したがって、2つの変数の間の相関は偶然とは考えにくい。',
        'したがって両者には正の相関があるが、因果の方向はこのデータだけでは判断できない。今後は高齢化率を加えた分析を行い、地域差の背景を多角的に捉えたい。',
    ],
    cards2=[
        ("good","解釈","ただし、これは「人口密度が高いから所得が高い」ことを示すものではなく、所得の高い地域に人が集まるという逆の説明も同じデータから成り立つ。",
         "前回の問いかけに、そのまま答える形で書き直せています。相関を述べたうえで因果の方向は判断できないと明記し、逆の説明を自分で挙げている点が、統計を扱う姿勢として大切です。",
         "第5回 講義資料 p.8「相関と因果」"),
        ("good","統計処理","t = r√(n−2) ／ √(1−r²) により t 値を求めたところ t = 5.30（自由度 45）となり、p < 0.01 で有意であった。",
         "検定を相関係数の検定に置き換え、式・t 値・自由度・p 値の順に示せています。r = 0.62、n = 47 からの計算も合っています。何を検定したのかが一読で分かる書き方です。",
         "第7回 講義資料 p.11「検定の使い分け」"),
        ("todo","論理構成","本演習では、総務省「社会生活統計指標」から47都道府県の人口密度と一人当たり県民所得のデータを取得し、両者の関係を分析した。",
         "結論では「正の相関はあるが因果の方向は判断できない」と、はっきりした問いに答えています。ところが冒頭には「関係を分析した」とあるだけで、その問いが書かれていません。「人口密度の高い地域ほど所得が高いといえるか」のように、明らかにしたいことを一文で置くと、結論までの筋が通ります。",
         "第7回 講義資料 p.3「分析の問いを立てる」"),
    ],
    next2_body="冒頭に「何を明らかにしたいか」を一文で。第8回の回帰分析では、今回の相関を説明変数の選び方に使ってみましょう。",
    f2_footer="",
    # todo
    t_week="今週　11月10日 – 16日", t_week_cap="開始日を過ぎたものが表示されます",
    t_fb7_chip="再提出待ち ・ 11月20日まで", t_fb7_when="11月13日 返却 ・ コメントを見る",
    t_ref7="第7回 週のふりかえり のフィードバック", t_ref7_when="11月12日 提出",
    t_sim="素因数分解 の AI演習", t_sim_course="数学基礎", t_sim_chip="11月15日まで",
    t_video="第7回 講義動画 を見る", t_done="完了",
    t_late_h="期限切れ", t_late="第6回 演習 の 再提出", t_late_chip="11月6日まで ・ 期限切れ",
    t_up_h="これから　11月20日から", t_up_cap="開始日になると上に移ります", t_fb8_chip="開始前 ・ 11月27日まで",
    titles={"course":"コース — 地域環境統計学","assign":"課題 — 答案を提出する","pending":"提出済み — 先生の確認待ち","fb":"フィードバック — 返却済み",
            "resub":"2回目の提出","pending2":"2回目 提出済み — 先生の確認待ち","fb2":"フィードバック — 2回目 返却済み","todo":"やること"},
)

EN = dict(
    lang="en", student="Hanako Yamada", back="Back", menu="Menu", notif="6 notifications", lang_aria="Language", sep="·",
    crumb_course="Courses", crumb_study="Learning", todo="To-do",
    course="Regional & Environmental Statistics", course_meta="Faculty of Applied Sociology, Year 2 · Prof. Masayoshi Yasumoto · Thu, 3rd period",
    progress="16 sessions · through Session 7 published", book="Book: Regional & Environmental Statistics — Textbook (2026)",
    t71="7-1 · Correlation analysis", t72="7-2 · Hypothesis testing", t61="6-1 · Correlation and outliers", t81="8-1 · Regression", lt_video="Video", lt_doc="Document", lt_file="File", lt_fb="Feedback",
    lo_fb7_name="Session 7 exercise report", lo_fb6_name="Session 6 exercise report", lo_ref6_name="Session 6 weekly reflection", lo_fb8_name="Session 8 exercise report",
    wk7="Session 7 · Data analysis and hypothesis testing", wk7_pub="Published Nov 6",
    wk6="Session 6 · Correlation and outliers", wk6_pub="Published Oct 30",
    wk8="Session 8 · Basics of regression", wk8_from="From Nov 20",
    lo_video="Session 7 lecture video", lo_video_s="42 min · Watched",
    lo_pdf="Session 7 lecture slides (PDF)", lo_pdf_s="24 pages · Viewed",
    lo_xlsx="Session 7 exercise file (Excel)", lo_xlsx_s="prefecture_data.xlsx · Downloaded",
    lo_fb7="Feedback · Session 7 exercise", lo_fb_s="Comments on your submitted exercise report",
    chip_notsub="Not submitted · due Nov 13",
    lo_fb6="Feedback · Session 6 exercise",
    lo_ref6="Feedback · Session 6 weekly reflection", lo_ref_s="300-character reflection",
    chip_returned="Returned",
    lo_fb8="Feedback · Session 8 exercise", lo_fb8_s="Opens Nov 20 · appears in To-do on its start date", chip_pre="Not started",
    a_crumb="Regional & Environmental Statistics / Session 7", a_h="Session 7 exercise: Correlation analysis of prefectural data",
    a_meta="Prof. Masayoshi Yasumoto · Set Nov 6", a_due="Due Nov 13, 23:59",
    a_desc="Choose two variables from the Statistics Bureau's prefectural social indicators, compute the correlation coefficient in Excel and draw a scatter plot. Submit a report of about two A4 pages covering your interpretation and a check of statistical significance.",
    a_crit_h="What the comments cover",
    criteria=["Excel skills","Clarity of charts","Statistical processing","Interpretation","Logical structure","Generative-AI literacy"],
    a_flow_h="From submission to return",
    steps=[("Submit","Upload a file or photos"),("Teacher feedback","Returned after the due date"),("Returned","You get a notification")],
    a_upload_h="Submit your work", a_upload_meta="PDF · Word · Excel · PowerPoint · Photos (JPG / PNG / HEIC) · up to 20 MB",
    a_drop="Drop a file or photos here", a_drop_s="Excel and PowerPoint can be submitted as they are. Handwritten work can be photographed and uploaded as a set of photos",
    a_photo="Choose photos of your work", a_photo_s="Pick several at once; they are kept in page order",
    a_photos_name="3 photos of your work", a_photos_meta="JPG · 4.1 MB total · in page order · just selected", a_photos_add="Add photos",
    a_mode_file="Upload a file or photos", a_mode_text="Ask the AI a question", a_q_reply="Good question. Look again at what the task asks you to compare: which two variables did you choose, and what would a scatter plot of them show first? Session 7 slides 12 to 15 cover how to read it.", a_q_who="AI", a_q_more="Continue in Ask AI",
    a_ta_ph="Ask about this assignment before you submit, for example: where should I start?",
    a_ta_target="Target about 300 characters", a_ta_unit="characters", a_ta_note="The AI gives hints and points you to the material. It does not give the answer. A question is not a submission.",
    a_ta_confirm="Send question", a_ta_confirm_note="", a_ta_confirmed="Your question", a_ta_edit="Ask another",
    a_pick="Choose a file", a_note="Your submission goes to your teacher. Feedback is returned after the due date.",
    a_submit="Submit this work", a_file="Session7_Exercise_HanakoYamada.pdf", a_file_meta="3 pages · 1.2 MB · just selected", a_remove="Remove file",
    pf_h="AI feedback before you submit", pf_note="Get AI feedback on your draft as many times as you like until the due date. Your teacher does not review it and it does not count as a submission.", pf_btn="Get feedback on this draft", pf_count="Draft checks: 2", pf_hist_h="Feedback you have received so far", pf_hist=[("Draft 2", "Nov 10, 21:14", "3 points to work on · significance test not stated"), ("Draft 1", "Nov 9, 18:02", "5 points to work on · scatter plot has no axis labels")], pf_open="Open", pf_hist_ret=[("Returned feedback", "Nov 13, 18:42", "3 comments · a note from your teacher", "04-Feedback")], pf_hist_note="Feedback on drafts does not go to your teacher. Feedback returned after you submit will be listed here too.",
    decl_h="AI-use declaration", decl_sub="optional",
    decl_note="Your teacher refers to this when looking at the \"generative-AI literacy\" criterion. The AI never uses it to judge misconduct.",
    decl=["Did not use","Checking formulas","Proofreading","Planning the structure"], decl_kept="Passages kept from AI output, if any (optional)",
    p_chip="Awaiting feedback", p_h="Submitted", p_received="Received Nov 11, 14:32",
    p_steps=[("Submitted","Nov 11, 14:32"),("Teacher feedback","Returned after the due date"),("Returned","We'll notify you when it arrives")],
    p_teacher_h="Feedback from your teacher is on its way",
    p_teacher_body="After the due date ({due}), your teacher returns feedback. It will appear here and you'll get a notification.",
    p_teacher_cap="",
    p_expect="You'll get a notification when your feedback arrives.",
    p_sub_h="Your submission", p_file_meta="3 pages · 1.2 MB · Nov 11, 14:32", p_view="View submission", p_replace="Replace file", p_replace_note="You can replace it until the due date, Nov 13, 23:59.", p2_replace_note="You can replace it until the due date, Nov 20, 23:59.", p_due1="Nov 13, 23:59", p_due2="Nov 20, 23:59", p_msg="Message teacher",
    p_demo="Teacher approves and returns", tav="Y",
    p2_chip="2nd submission · Awaiting feedback", p2_received="Received Nov 19, 16:05", p2_step1="Nov 19, 16:05",
    p2_file_meta="3 pages · 1.3 MB · Nov 19, 16:05",
    f_draft_chip="Draft 2 · not a submission", f_draft_meta="Draft check Nov 10, 21:14 · not sent to your teacher · as many times as you like until the due date", f_draft_back="Back to the assignment to submit", f_draft_note="This feedback is on your draft. Fix what you want to, then submit from the assignment screen. Your teacher does not review it and it does not count as a submission.",
    f_chip="Returned · Nov 13", f_meta="Submitted Nov 11, 14:32 · Returned Nov 13, 18:42",
    f_decl_echo="AI-use declaration: checking formulas · kept passages: none",
    f_ask_ai="Ask AI", f_chat_title="Ask AI", f_chat_titles={"pc": "Returned — Ask AI (ask-back only)", "m": "Mobile — Ask AI (ask-back only)"},
    f_chat_ctx="The comment you are asking about", f_chat_lvl="Hints only · no answers", f_chat_note="The AI does not give the answer; it says what to re-check and where in the materials to read. Your teacher can see this dialogue.",
    f_chat_u1="If correlation isn't causation, what should the correct interpretation say?",
    f_chat_a1="A hint: r = 0.42 supports a direction and a strength, nothing more. The sentence \"the denser the population, the higher the income\" jumps from correlation to causation. Re-read the paragraph on correlation and causation in the textbook, Session 7 §3, and check whether the reverse story (people move to regions where income is already high) fits the same data.",
    f_chat_src="Textbook, Session 7 §3 Spurious correlation",
    f_chat_a1b="Rewrite it and ask again here. I will not write the sentence for you.",
    f_chat_chips=["Just tell me the answer", "What is a third variable?", "Give me one example"],
    f_chat_a2="I can't give the answer itself (this LO is set to hints). Where to look: Session 7 §3, \"third variable\". In your prefectural data, which one factor could drive both density and income?",
    f_chat_generic="There is a clue in the textbook, Session 7 §3. Read that passage and put it in one sentence of your own: what would it say?",
    f_chat_ph="Type a question…",
    f_ask="Ask your teacher", f_resubmit="Revise and resubmit", f_resub_due="Resubmit by Nov 20, 23:59", f_pages="3 pages", f_save="Save comments as PDF",
    f_legend="Comment numbers match the underlined passages",
    f_raw_title="Session 7 Exercise: Correlation analysis using prefectural data", f_raw_meta="Faculty of Applied Sociology, Year 2 · Hanako Yamada · Submitted Nov 11, 2026",
    raw=[
        "In this exercise I took population density and per-capita prefectural income for the 47 prefectures from the Statistics Bureau's social indicators and analysed the relationship between them. Using Excel's CORREL function, the correlation coefficient came to r = 0.62, confirming a positive correlation.",
        "The scatter plot showed Tokyo sitting far away from the other prefectures. Recalculating without Tokyo lowered the coefficient to r = 0.41, confirming that Tokyo's values were pulling the correlation up.",
        "From this result it can be said that the denser a region's population, the higher its income. This is likely because companies concentrate in urban areas, creating more employment.",
        "To check significance I ran the T.TEST function, which gave a p-value of 0.03. The null hypothesis is therefore rejected, and there is a statistically significant relationship between the two variables.",
        "Next I would like to add the ageing rate as a third variable, to capture the background of regional differences from more angles.",
    ],
    f_tnote_h="A note from your teacher",
    f_tnote="Good catch recalculating without Tokyo. We'll pick up point ② in the next class, so have your own view ready.",
    f_hl="Your teacher chose this work as an example to show the class",
    f_sum="Summary",
    f_sum_body="You cover the full sequence of the analysis: computing the coefficient, checking for outliers, and testing significance. Recalculating without Tokyo was an excellent decision — it shows you don't take the data at face value. Two things to revisit: one place where you jump from correlation straight to causation, and how T.TEST is used. For the resubmission, keep a clear line between what this data can say and what it cannot.",
    labels={"good":"Strength","ask":"Question","todo":"To improve"},
    cards=[
        ("good","Statistical processing","Recalculating without Tokyo lowered the coefficient to r = 0.41, confirming that Tokyo's values were pulling the correlation up.",
         "Suspecting an outlier and showing the coefficient before and after removing it is very good practice. Because you state exactly how the number changed, a reader can follow the basis of your judgement. This applies what we covered in Session 6 on handling outliers.",
         "Session 6 slides, p.14 — Outliers and the correlation coefficient"),
        ("ask","Interpretation","From this result it can be said that the denser a region's population, the higher its income.",
         "Because the coefficient was positive, you conclude that higher density leads to higher income — but that is a causal claim. Could the reverse explanation, that people move to regions where income is already high, be supported by the same data? Take a moment to separate correlation from causation around this sentence.",
         "Session 5 slides, p.8 — Correlation and causation"),
        ("todo","Statistical processing","To check significance I ran the T.TEST function, which gave a p-value of 0.03.",
         "T.TEST tests the difference between the means of two groups. To test whether a correlation between two variables is significant, use the test for the correlation coefficient (t = r√(n−2) / √(1−r²)). Check which test answers which question in the table in the slides, then rewrite the calculation.",
         "Session 7 slides, p.11 — Choosing the right test"),
    ],
    next_h="Next step",
    next_body="Rewrite the test in ③ and keep the claim in ② to \"there is a correlation\", then resubmit. Look at the table on p.11 of the Session 7 slides and add one line naming the test you used.",
    f_footer="",
    f_jump="Show this passage in the text",
    r_title="Feedback · Session 7 exercise — Second submission", r_h="Second submission", r_due="Due Nov 20, 23:59",
    r_prev_h="Last time's comments", r_prev_sub="Tick what you've addressed", r_keep="Check it still holds",
    r_self_h="Self-check", r_self=["I rewrote it in my own words","Some AI sentences are used as-is"],
    r_self_note="It's fine to be honest. Your teacher uses this for the next round of guidance.",
    r_submit="Submit second draft", r_file="Session7_Exercise_HanakoYamada_v2.pdf", r_file_meta="3 pages · 1.3 MB · just selected",
    r_note="Your submission goes to your teacher, who will also see whether last time's comments were addressed.",
    f2_chip="Returned · Nov 21", f2_meta="2nd submission · Submitted Nov 19, 16:05 · Returned Nov 21, 17:10",
    f2_raw_meta="Faculty of Applied Sociology, Year 2 · Hanako Yamada · 2nd submission: Nov 19, 2026",
    f2_since={0: "Last time's ② — fixed", 1: "Last time's ③ — fixed", 2: "New comment"},
    f2_chg=[("done","③ Choosing the right test (statistical processing) — fixed"),("done","② Correlation vs. causation (interpretation) — fixed"),("new","1 new comment (logical structure)")],
    f2_own="The passages flagged last time have been rewritten in your own words.", f2_self_echo="Self-check: rewrote in my own words",
    f2_tnote="You've fixed the test properly, and ② now stops at \"there is a correlation\" — a big improvement. One sentence stating your question at the start and this is a complete report.",
    f2_sum_body="Both of last time's points have been fixed, in your own words. The test is now the test for the correlation coefficient, with the working shown. The interpretation stops at \"there is a correlation\" and even names the reverse explanation. What remains is structure: the opening never says what you set out to find, so the reader can't see which question the conclusion answers.",
    raw2=[
        "In this exercise I took population density and per-capita prefectural income for the 47 prefectures from the Statistics Bureau's social indicators and analysed the relationship between them. Using Excel's CORREL function, the correlation coefficient came to r = 0.62, confirming a positive correlation.",
        "The scatter plot showed Tokyo sitting far away from the other prefectures. Recalculating without Tokyo lowered the coefficient to r = 0.41, confirming that Tokyo's values were pulling the correlation up.",
        "From this result it can be said that there is a positive correlation between population density and income. This does not, however, show that higher density causes higher income: the reverse explanation, that people move to regions where income is already high, is equally consistent with the data.",
        "To test the significance of the correlation coefficient I computed t = r√(n−2) / √(1−r²), giving t = 5.30 (45 degrees of freedom), significant at p < 0.01. The correlation between the two variables is therefore unlikely to be due to chance.",
        "There is thus a positive correlation between the two, but the direction of causation cannot be judged from this data alone. Next I would like to add the ageing rate to capture the background of regional differences from more angles.",
    ],
    cards2=[
        ("good","Interpretation","This does not, however, show that higher density causes higher income: the reverse explanation, that people move to regions where income is already high, is equally consistent with the data.",
         "You've rewritten this as a direct answer to last time's question. Stating the correlation, saying explicitly that the direction of causation cannot be judged, and naming the reverse explanation yourself — that is exactly the attitude statistics asks for.",
         "Session 5 slides, p.8 — Correlation and causation"),
        ("good","Statistical processing","I computed t = r√(n−2) / √(1−r²), giving t = 5.30 (45 degrees of freedom), significant at p < 0.01.",
         "The test is now the test for the correlation coefficient, shown in order: formula, t value, degrees of freedom, p value. The arithmetic from r = 0.62 and n = 47 is right. A reader sees at once what was tested.",
         "Session 7 slides, p.11 — Choosing the right test"),
        ("todo","Logical structure","In this exercise I took population density and per-capita prefectural income for the 47 prefectures from the Statistics Bureau's social indicators and analysed the relationship between them.",
         "Your conclusion answers a clear question — \"there is a positive correlation, but the direction of causation cannot be judged\". The opening, though, only says you \"analysed the relationship\"; the question itself is never stated. One sentence such as \"Can it be said that denser regions have higher incomes?\" would carry the reader straight through to the conclusion.",
         "Session 7 slides, p.3 — Framing the analytical question"),
    ],
    next2_body="One sentence at the start saying what you want to find out. In Session 8's regression, use this correlation to choose your explanatory variable.",
    f2_footer="",
    t_week="This week · Nov 10 – 16", t_week_cap="Items appear once their start date has passed",
    t_fb7_chip="Awaiting resubmission · by Nov 20", t_fb7_when="Returned Nov 13 · view comments",
    t_ref7="Feedback · Session 7 weekly reflection", t_ref7_when="Submitted Nov 12",
    t_sim="AI Practice · Prime factorisation", t_sim_course="Basic Mathematics", t_sim_chip="Due Nov 15",
    t_video="Watch Session 7 lecture video", t_done="Done",
    t_late_h="Overdue", t_late="Resubmission · Session 6 exercise", t_late_chip="Due Nov 6 · Overdue",
    t_up_h="Upcoming · from Nov 20", t_up_cap="Moves up on its start date", t_fb8_chip="Not started · due Nov 27",
    titles={"course":"Courses — Regional & Environmental Statistics","assign":"Assignment — Submit your work","pending":"Submitted — Awaiting teacher review","fb":"Feedback — Returned",
            "resub":"Second submission","pending2":"2nd submission — Awaiting teacher review","fb2":"Feedback — 2nd submission returned","todo":"To-do"},
)

MJA = dict(
    m_crumb="地域環境統計学 › 第7回 データの分析と仮説検定", m_banner_n="3 / 5", m_banner_l="完了",
    m_nav=["コース", "メッセージ", "カレンダー"],
    m_opt_cam="撮影して提出", m_opt_cam_s="手書きの答案を1ページずつ撮影します",
    m_opt_file="ファイル・写真を選ぶ", m_opt_file_s="PDF ・ Word ・ Excel ・ PowerPoint ・ 写真（複数枚まとめて）",
    m_opt_text="AIに質問する", m_opt_text_s="提出の前に。ヒントのみ、答えは出ません",
    m_cam_title="答案を撮影", m_cam_hint="答案全体が枠に入るように", m_cam_page="1ページ目", m_cam_gallery="写真から選ぶ", m_cam_shutter="撮る", m_cam_flash="フラッシュ",
    m_close="閉じる", m_back="もどる",
    m_crop_title="範囲を切り取る", m_crop_cap="答案の端に合わせて切り取ろう", m_crop_auto="自動で合わせる", m_crop_rotate="回転", m_crop_retake="撮り直す",
    m_crop_note="角を動かして範囲を変えられます", m_add_page="ページを追加", m_next="次へ", m_page1="1", m_page2="2",
    m_read_title="読み取り内容の確認", m_read_note="読み取りにくかった箇所は「未確認」です。タップして直せます。未確認のままの箇所は、誤字や字数として指摘されません。",
    m_read_count="未確認 2か所", m_read_unconf="未確認", m_read_ok="合っている ・ フィードバックを受ける", m_read_edit="ここを直す", m_read_sheet_h="読み取り候補",
    m_read_spans=[("東京都", ["東京都", "東京部"]), ("0.03", ["0.03", "0.08"])],
    m_pages_title="提出するページ", m_pages_hint="長押しで並べ替え ・ タップで確認", m_pages_count="1 / 2",
    m_file_title="ファイル・写真を選ぶ", m_type_title="直接入力する",
    m_pending_pages="2ページ ・ 写真 ・ 11月11日 14:32", m_pending_replace="差し替える",
    m_fb_doc_h="提出した答案（読み取ったテキスト）", m_fb_points="コメント 3件 ・ 下線をタップすると開きます",
    m_prev="前へ", m_next_pt="次へ", m_lang_ja="日本語", m_lang_en="EN",
    m_dev_pc="PC", m_dev_mobile="モバイル", m_dev_teacher="先生（BO）", m_dev_aria="表示デバイス",
    m_titles={"main": "モバイル — LO一覧", "assign": "モバイル — 課題", "cam": "モバイル — 撮影", "crop": "モバイル — 切り取り", "pages": "モバイル — 提出するページ", "read": "モバイル — 読み取り内容の確認",
              "file": "モバイル — ファイル・写真を選ぶ", "type": "モバイル — 直接入力",
              "pending": "モバイル — 提出済み", "fb": "モバイル — 返却済み", "sheet": "モバイル — 返却済み（コメントを開いた状態）"},
)
MEN = dict(
    m_crumb="Regional & Environmental Statistics › Session 7 Data analysis and hypothesis testing", m_banner_n="3 / 5", m_banner_l="Completed",
    m_nav=["Courses", "Message", "Calendar"],
    m_opt_cam="Snap and submit", m_opt_cam_s="Photograph handwritten pages one at a time",
    m_opt_file="Choose a file or photos", m_opt_file_s="PDF · Word · Excel · PowerPoint · Photos (several at once)",
    m_opt_text="Ask the AI a question", m_opt_text_s="Before you submit. Hints only, no answers",
    m_cam_title="Snap your work", m_cam_hint="Fit the whole page inside the frame", m_cam_page="Page 1", m_cam_gallery="From photos", m_cam_shutter="Take photo", m_cam_flash="Flash",
    m_close="Close", m_back="Back",
    m_crop_title="Crop the page", m_crop_cap="Crop to the edges of the page", m_crop_auto="Auto-fit", m_crop_rotate="Rotate", m_crop_retake="Retake",
    m_crop_note="Drag a corner to adjust", m_add_page="Add page", m_next="Next", m_page1="1", m_page2="2",
    m_read_title="Check the reading", m_read_note="Hard-to-read spots are marked unconfirmed. Tap one to correct it. Spots left unconfirmed are never counted as typos or in the character count.",
    m_read_count="2 unconfirmed", m_read_unconf="unconfirmed", m_read_ok="Looks right · get feedback", m_read_edit="Correct this", m_read_sheet_h="Reading candidates",
    m_read_spans=[("Tokyo", ["Tokyo", "Tokyu"]), ("0.03", ["0.03", "0.08"])],
    m_pages_title="Pages to submit", m_pages_hint="Hold to reorder · tap to preview", m_pages_count="1 / 2",
    m_file_title="Choose a file or photos", m_type_title="Type your answer",
    m_pending_pages="2 pages · Photos · Nov 11, 14:32", m_pending_replace="Replace",
    m_fb_doc_h="Your submission (recognised text)", m_fb_points="3 comments · tap an underline to open one",
    m_prev="Previous", m_next_pt="Next", m_lang_ja="日本語", m_lang_en="EN",
    m_dev_pc="PC", m_dev_mobile="Mobile", m_dev_teacher="Teacher (BO)", m_dev_aria="Device",
    m_titles={"main": "Mobile — LO list", "assign": "Mobile — Assignment", "cam": "Mobile — Snap", "crop": "Mobile — Crop", "pages": "Mobile — Pages to submit", "read": "Mobile — Check the reading",
              "file": "Mobile — Choose a file or photos", "type": "Mobile — Type your answer",
              "pending": "Mobile — Submitted", "fb": "Mobile — Returned", "sheet": "Mobile — Returned (comment sheet open)"},
)
JA.update(MJA); EN.update(MEN)

DECL = False  # AI-use declaration removed on PM decision (18 Sep): student self-report is not evidence
SCREENS = ["Main", "02-Assignment", "03-Pending", "04-Feedback", "08-Feedback2", "05-Todo", "F-Chat", "04-Draft"]  # 06-Resubmit folded into 02 (#second), 3 Nov  # 07-Pending2 dropped 3 Nov (same screen as 03 with a chip swap)
MSCREENS = ["M-Main", "M-Assignment", "M-Crop", "M-Pages", "M-Read", "M-Pending", "M-Feedback", "MF-Chat", "M-Draft"]  # M-File / M-Type folded into M-Assignment, 3 Nov  # M-Camera and M-Sheet dropped 3 Nov (no rule on either; the sheet opens on tap)
# PC <-> mobile counterparts for the bottom-left device switch
TO_MOBILE = {"Main": "M-Main", "02-Assignment": "M-Assignment", "03-Pending": "M-Pending", "04-Feedback": "M-Feedback",
             "08-Feedback2": "M-Feedback", "05-Todo": "M-Main", "04-Draft": "M-Draft"}
TO_PC = {"M-Main": "Main", "M-Assignment": "02-Assignment", "M-Crop": "02-Assignment", "M-Pages": "02-Assignment", "M-Read": "02-Assignment",
         "M-Pending": "03-Pending", "M-Feedback": "04-Feedback", "M-Draft": "04-Draft"}
CUR = "Main"  # screen being built (set by the write loop) so page() can place the device switch
def fn(screen, lang):
    return f"{screen}.dc.html" if lang == "ja" else f"{screen}-en.dc.html"

def device_toggle(S, screen, mobile=False, over_nav=False):
    L = S["lang"]
    if mobile:
        pc = f'<a class="dev-i" href="{fn(TO_PC[screen], L)}" aria-label="{S["m_dev_pc"]}">{ic("monitor",14)}<span class="dl">{S["m_dev_pc"]}</span></a>'
        mb = f'<span class="dev-i on">{ic("phone",14)}<span class="dl">{S["m_dev_mobile"]}</span></span>'
    else:
        pc = f'<span class="dev-i on">{ic("monitor",14)}<span class="dl">{S["m_dev_pc"]}</span></span>'
        mb = f'<a class="dev-i" href="{fn(TO_MOBILE[screen], L)}" aria-label="{S["m_dev_mobile"]}">{ic("phone",14)}<span class="dl">{S["m_dev_mobile"]}</span></a>'
    # prototype-only: the teacher's Back Office is one hop away from every student screen
    tc = f'<a class="dev-i" href="{tfn("T-Book", L)}" aria-label="{S["m_dev_teacher"]}">{mi("person", 14)}<span class="dl">{S["m_dev_teacher"]}</span></a>'
    cls = "dev" + (" m" if mobile else "") + (" nav" if over_nav else "")
    return f'<div class="{cls}" role="group" aria-label="{S["m_dev_aria"]}">{pc}{mb}{tc}</div>'

# ---------- chrome ----------
def lang_toggle(S, screen):
    ja_on = S["lang"] == "ja"
    ja = '<span class="seg-i on">日本語</span>' if ja_on else f'<a class="seg-i" href="{fn(screen,"ja")}" lang="ja">日本語</a>'
    en = '<span class="seg-i on">English</span>' if not ja_on else f'<a class="seg-i" href="{fn(screen,"en")}" lang="en">English</a>'
    return f'<div class="seg" role="group" aria-label="{S["lang_aria"]}">{ic("globe",14,"rgba(28,30,44,.6)")}{ja}{en}</div>'

def header(S, screen, title, crumb=None, back_href=None, right_extra=""):
    left_btn = (f'<a class="ibtn" href="{back_href}" aria-label="{S["back"]}">{ic("back",22)}</a>' if back_href
                else f'<button class="ibtn" aria-label="{S["menu"]}">{ic("menu",22)}</button>')
    tt = f'<div style="min-width:0"><p class="crumb">{crumb}</p><h1 class="h4">{title}</h1></div>' if crumb else f'<h1 class="h4">{title}</h1>'
    return f'''<header class="hdr">
  <div class="hdr-l">{left_btn}{tt}</div>
  <div class="hdr-r">{right_extra}{lang_toggle(S, screen)}
    <button class="bell" aria-label="{S["notif"]}">{ic("bell",24)}<span class="n">6</span></button>
    <button class="acct"><span class="av">{ic("person",20)}</span><span>{S["student"]}</span>{ic("down",16,"rgba(28,30,44,.6)")}</button>
  </div>
</header>'''

def page(S, title, body, logic="renderVals(){ return {}; }"):
    return f'''<!doctype html>
<html lang="{S["lang"]}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{HELMET}
<div class="root" style="width: 1280px; height: 800px;">
{body}
{device_toggle(S, CUR)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":800}}}}'>
class Component extends DCLogic {{
  {logic}
}}
</script>
</body>
</html>
'''

def lo_row(icon, title, sub, chip=None, href=None, sparkle=False, done=False, off=False):
    tile_cls = "tile done" if done else "tile"
    sp = f'<span class="sp">{ic("sparkle",12,"#1c1e2c",2.4)}</span>' if sparkle else ""
    inner = f'''<span class="{tile_cls}">{ic(icon,26)}{sp}</span>
    <span class="t"><b>{title}</b><i>{chip or ""}<span>{sub}</span></i></span>
    {ic("check",22,"#1f7a4d",2.4) if done else ic("right",20,"#c7c7cc",2.4)}'''
    cls = "lo off" if off else "lo"
    if href and not off:
        return f'<a class="{cls}" href="{href}">{inner}</a>'
    return f'<div class="{cls}">{inner}</div>'

def lt(label, fb=False):
    return f'<span class="chip lt{" fb" if fb else ""}">{label}</span>'

def sect(title, right="", muted=False):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;margin-top:8px">
    <p class="sub1{" muted" if muted else ""}">{title}</p>{right}</div>'''

# ---------- shared blocks ----------
def prefb_block(S, L, mobile=False, extra=None, extra_if=None):
    """AI feedback before submission (PRD v1.18, 3 Nov): the basic-requirement checks are removed; the hint
    path is draft feedback from the same engine, on by default, unlimited until the due date, never a submission."""
    btn = "mbtn neutral" if mobile else "btn neutral"
    pad = "" if mobile else ' style="padding:20px 24px;display:flex;flex-direction:column;gap:10px"'
    cls = "mcard" if mobile else "card"
    return f'''<div class="{cls}"{pad}>
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px"><p class="sub1"{' style="font-size:14px"' if mobile else ''}>{S["pf_h"]}</p><span class="cap">{S["pf_count"]}</span></div>
    <p class="cap">{S["pf_note"]}</p>
    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{false}}}}"><a class="{btn}" style="align-self:flex-start" href="{fn("M-Draft" if mobile else "04-Draft", L)}">{ic("sparkle",18)}{S["pf_btn"]}</a></sc-if>
    {pf_history(S, L, mobile, extra, extra_if)}
  </div>'''

def pf_history(S, L, mobile=False, extra=None, extra_if=None):
    """The list of feedback already received on earlier drafts (PM, 3 Nov: 'show the list of previous feedback
    received from previous submitted answers'); returned feedback joins the same list once the work is submitted
    (extra = rows for returned feedback, each (label, when, summary, screen))."""
    href = fn("M-Draft" if mobile else "04-Draft", L)
    rows = "".join(f'<a class="chk" style="text-decoration:none;align-items:center" href="{fn(scr, L)}"><span class="st" style="width:28px;height:28px;border-radius:50%;background:#e6f5ee;color:#1f7a4d;display:flex;align-items:center;justify-content:center;flex:0 0 28px">{ic("check",14)}</span><span class="tt"><b>{lbl} <span class="cap" style="font-weight:400">{when}</span></b><span class="cap">{summ}</span></span><span class="cap" style="color:#395ad2;font-weight:700;white-space:nowrap">{S["pf_open"]} {ic("right",14,"#395ad2",2.4)}</span></a>' for lbl, when, summ, scr in (extra or []))
    if extra_if and rows:
        rows = f'<sc-if value="{{{{{extra_if}}}}}" hint-placeholder-val="{{{{false}}}}">{rows}</sc-if>'
    rows += "".join(f'<a class="chk" style="text-decoration:none;align-items:center" href="{href}"><span class="st" style="width:28px;height:28px;border-radius:50%;background:#eef1ff;color:#395ad2;display:flex;align-items:center;justify-content:center;flex:0 0 28px">{ic("sparkle",14)}</span><span class="tt"><b>{lbl} <span class="cap" style="font-weight:400">{when}</span></b><span class="cap">{summ}</span></span><span class="cap" style="color:#395ad2;font-weight:700;white-space:nowrap">{S["pf_open"]} {ic("right",14,"#395ad2",2.4)}</span></a>' for lbl, when, summ in S["pf_hist"])
    return f'''<div style="border-top:1px solid rgba(28,30,44,.08);margin-top:4px;padding-top:10px">
      <p class="sub1" style="font-size:14px;margin-bottom:2px">{S["pf_hist_h"]}</p>
      <div style="display:flex;flex-direction:column">{rows}</div>
      <p class="cap" style="margin-top:6px">{S["pf_hist_note"]}</p>
    </div>'''

def decl_block(S):
    if not DECL:
        return ""
    chips = "".join(f'<button class="chip pick {{{{d{i}}}}}" onClick="{{{{t{i}}}}}">{lbl}</button>' for i, lbl in enumerate(S["decl"]))
    return f'''<div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="display:flex;align-items:center;gap:8px"><p class="sub1">{S["decl_h"]}</p><span class="chip pre" style="height:20px;font-size:11px">{S["decl_sub"]}</span></div>
    <div class="crit">{chips}</div>
    <div class="inp">{S["decl_kept"]}</div>
    <p class="cap">{S["decl_note"]}</p>
  </div>'''

DECL_LOGIC = """
      d0: this.state.d0 ? "sel" : "", d1: this.state.d1 ? "sel" : "", d2: this.state.d2 ? "sel" : "", d3: this.state.d3 ? "sel" : "",
      t0: () => this.setState({ d0: !this.state.d0, d1: false, d2: false, d3: false }),
      t1: () => this.setState({ d0: false, d1: !this.state.d1 }),
      t2: () => this.setState({ d0: false, d2: !this.state.d2 }),
      t3: () => this.setState({ d0: false, d3: !this.state.d3 }),"""

def upload_block(S, submit_label, file_name, file_meta, note, href):
    return f'''<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{true}}}}">
      <div class="drop">
        <span style="width:56px;height:56px;border-radius:50%;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2">{ic("upload",28)}</span>
        <p class="b1" style="font-weight:700">{S["a_drop"]}</p>
        <p class="b2 muted" style="max-width:520px;text-align:center">{S["a_drop_s"]}</p>
        <div style="display:flex;gap:6px;flex-wrap:wrap;justify-content:center">{"".join(f'<span class="fmt">{f}</span>' for f in S["a_formats"])}</div>
        <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:center">
          <button class="btn neutral" onClick="{{{{pick}}}}">{ic("file",18)}{S["a_pick"]}</button>
          <button class="btn neutral" onClick="{{{{pickPhotos}}}}">{ic("camera",18)}{S["a_photo"]}</button>
        </div>
        <p class="cap" style="display:flex;align-items:center;gap:6px">{ic("image",14)}{S["a_photo_s"]}</p>
      </div>
    </sc-if>
    <sc-if value="{{{{pickedFile}}}}" hint-placeholder-val="{{{{false}}}}">
      <div class="filerow">
        <span class="ficon">{ic("filetext",22)}</span>
        <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:2px">
          <p class="b2" style="font-weight:700">{file_name}</p>
          <p class="cap">{file_meta}</p>
        </div>
        <button class="ibtn" style="border:0" onClick="{{{{clear}}}}" aria-label="{S["a_remove"]}">{ic("x",20)}</button>
      </div>
    </sc-if>
    <sc-if value="{{{{pickedPhotos}}}}" hint-placeholder-val="{{{{false}}}}">
      <div class="filerow shots" style="align-items:flex-start">
        <span style="display:flex;gap:8px;flex:0 0 auto">
          <span class="shot"><i>1</i>{paper_inline(44, 58, False)}</span>
          <span class="shot"><i>2</i>{paper_inline(44, 58, False)}</span>
          <span class="shot"><i>3</i>{paper_inline(44, 58, False)}</span>
        </span>
        <div class="shots-txt" style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:4px">
          <p class="b2" style="font-weight:700">{S["a_photos_name"]}</p>
          <p class="cap">{S["a_photos_meta"]}</p>
          <button class="btn ghost" style="height:30px;align-self:flex-start;padding:0 8px">{ic("plus",16)}{S["a_photos_add"]}</button>
        </div>
        <button class="ibtn" style="border:0" onClick="{{{{clear}}}}" aria-label="{S["a_remove"]}">{ic("x",20)}</button>
      </div>
    </sc-if>'''

def submit_row(S, label, note, href):
    return f'''<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{true}}}}">
      <div style="display:flex;align-items:center;justify-content:flex-end;gap:16px">
        <span class="cap" style="text-align:right">{note}</span>
        <span class="btn dis">{ic("sparkle",18,"rgba(28,30,44,.38)")}{label}</span>
      </div>
    </sc-if>
    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{false}}}}">
      <div style="display:flex;align-items:center;justify-content:flex-end;gap:16px">
        <span class="cap" style="text-align:right">{note}</span>
        <a class="btn primary" href="{href}">{ic("sparkle",18,"#fff")}{label}</a>
      </div>
    </sc-if>'''

# ---------- screens ----------
def course(S, L):
    body = header(S, "Main", S["course"], crumb=S["crumb_course"]) + f'''
<div class="body"><div class="col">
  <div class="card row" style="padding:20px 24px">
    <span style="width:72px;height:72px;border-radius:50%;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2;flex:0 0 72px">{ic("book",34)}</span>
    <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:6px">
      <h2 class="h3">{S["course"]}</h2>
      <p class="b2 muted">{S["course_meta"]}</p>
      <p class="cap" style="display:flex;align-items:center;gap:6px">{ic("book",12)}{S["book"]}</p>
    </div>
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:6px">
      <span class="cap">{S["progress"]}</span>
    </div>
  </div>
  {sect(S["wk7"], f'<span class="cap">{S["wk7_pub"]}</span>')}
  <p class="topic">{S["t71"]}</p>
  {lo_row("play", S["lo_video"], S["lo_video_s"], chip=lt(S["lt_video"]), done=True)}
  {lo_row("filetext", S["lo_pdf"], S["lo_pdf_s"], chip=lt(S["lt_doc"]), done=True)}
  {lo_row("pencil", S["g_lo"], S["q_lo_sub"], chip=lt(S["q_lt"], True) + f'<span class="chip wait">{S["q_chip_todo"]}</span>', href=fn("Q-Detail",L), sparkle=True)}
  <p class="topic">{S["t72"]}</p>
  {lo_row("table", S["lo_xlsx"], S["lo_xlsx_s"], chip=lt(S["lt_file"]), done=True)}
  {lo_row("filetext", S["lo_fb7_name"], S["lo_fb_s"], chip=lt(S["lt_fb"], True) + f'<span class="chip wait">{S["chip_notsub"]}</span>', href=fn("02-Assignment",L), sparkle=True)}
  {lo_row("sparkle", S["p_lo"], S["p_course_sub"], chip=lt(S["p_lt"], True) + f'<span class="chip review">{S["p_todo_chip"]}</span>', href=fn("P-Sets",L), sparkle=True)}
  {sect(S["wk6"], f'<span class="cap">{S["wk6_pub"]}</span>')}
  <p class="topic">{S["t61"]}</p>
  {lo_row("filetext", S["lo_fb6_name"], S["lo_fb_s"], chip=lt(S["lt_fb"], True) + f'<span class="chip done">{S["chip_returned"]}</span>', sparkle=True, done=True)}
  {lo_row("message", S["lo_ref6_name"], S["lo_ref_s"], chip=lt(S["lt_fb"], True) + f'<span class="chip done">{S["chip_returned"]}</span>', sparkle=True, done=True)}
  {sect(S["wk8"], f'<span class="chip pre">{ic("lock",12)}{S["wk8_from"]}</span>', muted=True)}
  <p class="topic">{S["t81"]}</p>
  {lo_row("filetext", S["lo_fb8_name"], S["lo_fb8_s"], chip=lt(S["lt_fb"], True) + f'<span class="chip pre">{S["chip_pre"]}</span>', sparkle=True, off=True)}
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["titles"]["course"], body)

def assignment(S, L):
    crit = "".join(f'<span class="chip neutral">{c}</span>' for c in S["criteria"])
    steps = ""
    for i, (l, s) in enumerate(S["steps"]):
        steps += f'<div class="step{" cur" if i == 0 else ""}"><span class="line"></span><span class="dot">{i+1}</span><span class="l">{l}</span><span class="s">{s}</span></div>'
    # second submission (3 Nov, PM: fold board 5 into board 2): the same board, opened with #second from the returned screen —
    # the header carries the second-submission chip, the submit button reads "Submit second draft", the returned feedback sits
    # first in the list of feedback received
    sec_chip = f'<sc-if value="{{{{second}}}}" hint-placeholder-val="{{{{false}}}}"><span class="chip wait" style="height:28px">{ic("refresh",14)}{S["r_h"]} {S["sep"]} {S["r_due"]}</span></sc-if>'
    body = header(S, "02-Assignment", S["lo_fb7"], crumb=S["a_crumb"], back_href=fn("Main",L), right_extra=sec_chip) + f'''
<div class="body"><div class="col">
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px">
      <div style="display:flex;flex-direction:column;gap:6px;min-width:0">
        <h2 class="h3">{S["a_h"]}</h2>
        <p class="b2 muted">{S["a_meta"]}</p>
      </div>
      <span class="chip wait" style="height:28px">{ic("clock",14)}{S["a_due"]}</span>
    </div>
    <p class="b1">{S["a_desc"]}</p>
    <div class="divider"></div>
    <div style="display:flex;flex-direction:column;gap:10px">
      <p class="sub1">{S["a_crit_h"]}</p>
      <div class="crit">{crit}</div>
    </div>
  </div>
  <div class="card" style="padding:24px 24px 20px">
    <p class="sub1" style="margin-bottom:20px">{S["a_flow_h"]}</p>
    <div class="steps">{steps}</div>
  </div>
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px">
      <p class="sub1">{S["a_upload_h"]}</p>
      <sc-if value="{{{{isFile}}}}" hint-placeholder-val="{{{{true}}}}"><span class="cap">{S["a_upload_meta"]}</span></sc-if>
    </div>
    <div class="seg" style="align-self:flex-start;height:36px">
      <button class="seg-i {{{{mf}}}}" onClick="{{{{toFile}}}}">{ic("upload",14)}{S["a_mode_file"]}</button>
      <button class="seg-i {{{{mt}}}}" onClick="{{{{toText}}}}">{ic("filetext",14)}{S["a_mode_text"]}</button>
    </div>
    <sc-if value="{{{{isFile}}}}" hint-placeholder-val="{{{{true}}}}">
    {upload_block(S, S["a_submit"], S["a_file"], S["a_file_meta"], S["a_note"], fn("03-Pending",L))}
    </sc-if>
    <sc-if value="{{{{isTyping}}}}" hint-placeholder-val="{{{{false}}}}">
      <label class="cap" for="ta-answer" style="display:none">{S["a_mode_text"]}</label>
      <textarea id="ta-answer" class="ta" placeholder="{S["a_ta_ph"]}" maxlength="2000" defaultValue="{{{{ttext}}}}" onInput="{{{{onType}}}}"></textarea>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:16px">
        <span class="cap">{S["a_ta_note"]}</span>
        <span class="cap" style="white-space:nowrap;font-weight:700">{{{{tcount}}}} / 2,000 {S["a_ta_unit"]}</span>
      </div>
      <div style="display:flex;align-items:center;justify-content:flex-end;gap:16px">
        <sc-if value="{{{{noText}}}}" hint-placeholder-val="{{{{true}}}}"><span class="btn dis">{ic("check",18,"rgba(28,30,44,.38)")}{S["a_ta_confirm"]}</span></sc-if>
        <sc-if value="{{{{hasText}}}}" hint-placeholder-val="{{{{false}}}}"><button class="btn neutral" onClick="{{{{confirm}}}}">{ic("check",18)}{S["a_ta_confirm"]}</button></sc-if>
      </div>
    </sc-if>
    <sc-if value="{{{{isConfirmed}}}}" hint-placeholder-val="{{{{false}}}}">
      <div class="filerow" style="align-items:flex-start">
        <span class="ficon">{ic("filetext",22)}</span>
        <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:6px">
          <p class="b2" style="font-weight:700;display:flex;align-items:center;gap:6px">{ic("check",14,"#1f7a4d",3)}{S["a_ta_confirmed"]} {S["sep"]} {{{{tcount}}}} {S["a_ta_unit"]}</p>
          <p class="b2 muted" style="white-space:pre-wrap;max-height:88px;overflow:hidden">{{{{ttext}}}}</p>
          <p class="b2" style="background:#f7f8fc;border-radius:10px;padding:10px 12px;margin-top:2px"><b>{S["a_q_who"]}</b>　{S["a_q_reply"]}</p>
          <a class="cap" style="font-weight:700" href="{fn("F-Chat", L)}">{S["a_q_more"]} →</a>
        </div>
        <button class="btn neutral" style="height:36px;font-size:13px" onClick="{{{{edit}}}}">{S["a_ta_edit"]}</button>
      </div>
    </sc-if>
  </div>
  {prefb_block(S, L, extra=S["pf_hist_ret"], extra_if="second")}
  {decl_block(S)}
  <div class="card" style="padding:16px 24px">
    {submit_row(S, "{{submitLbl}}", "{{submitNote}}", fn("03-Pending",L))}
  </div>
  <div style="height:8px"></div>
</div></div>'''
    logic = """state = { picked: "", mode: "file", tlen: 0, ttext: "", confirmed: false, d0: false, d1: false, d2: false, d3: false, second: (typeof location !== "undefined" && location.hash === "#second") };
  renderVals() {
    const isText = this.state.mode === "text";
    const ready = !isText && this.state.picked !== "";
    return {
      second: this.state.second, submitLbl: this.state.second ? %s : %s, submitNote: this.state.second ? %s : %s,
      picked: ready,
      empty: !ready,
      pickedFile: !isText && this.state.picked === "file",
      pickedPhotos: !isText && this.state.picked === "photos",
      isFile: !isText, isText: isText,
      isTyping: isText && !this.state.confirmed,
      isConfirmed: isText && this.state.confirmed,
      noText: this.state.tlen === 0, hasText: this.state.tlen > 0,
      mf: isText ? "" : "on", mt: isText ? "on" : "",
      toFile: () => this.setState({ mode: "file" }),
      toText: () => this.setState({ mode: "text" }),
      onType: (e) => { const v = e.target.value || ""; this.setState({ tlen: v.length, ttext: v }); },
      confirm: () => this.setState({ confirmed: true }),
      edit: () => this.setState({ confirmed: false }),
      ttext: this.state.ttext,
      tcount: String(this.state.tlen),
      pick: () => this.setState({ picked: "file" }),
      pickPhotos: () => this.setState({ picked: "photos" }),
      clear: () => this.setState({ picked: "" }),""" + DECL_LOGIC + """
    };
  }"""
    logic = logic % (json.dumps(S["r_submit"], ensure_ascii=False), json.dumps(S["a_submit"], ensure_ascii=False), json.dumps(S["r_note"], ensure_ascii=False), json.dumps(S["a_note"], ensure_ascii=False))
    return page(S, S["titles"]["assign"], body, logic)

def pending(S, L, draft=1):
    (l1, s1), (l2, s2), (l3, s3) = S["p_steps"]
    if draft == 2:
        s1 = S["p2_step1"]
    chip = S["p_chip"] if draft == 1 else S["p2_chip"]
    received = S["p_received"] if draft == 1 else S["p2_received"]
    expect = S["p_expect"]
    file_name = S["a_file"] if draft == 1 else S["r_file"]
    file_meta = S["p_file_meta"] if draft == 1 else S["p2_file_meta"]
    demo_to = fn("04-Feedback",L) if draft == 1 else fn("08-Feedback2",L)
    back = fn("Main",L) if draft == 1 else fn("04-Feedback",L)
    replace_to = fn("02-Assignment",L) if draft == 1 else fn("02-Assignment",L) + "#second"
    replace_note = S["p_replace_note"] if draft == 1 else S["p2_replace_note"]
    teacher_body = S["p_teacher_body"].replace("{due}", S["p_due1"] if draft == 1 else S["p_due2"])
    screen = "03-Pending" if draft == 1 else "07-Pending2"
    body = header(S, screen, S["lo_fb7"], crumb=S["a_crumb"], back_href=back,
                  right_extra=f'<span class="chip review" style="height:28px">{ic("clock",14)}{chip}</span>') + f'''
<div class="body"><div class="col">
  <div class="card" style="padding:32px 24px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center">
    <span style="width:64px;height:64px;border-radius:50%;background:#e6f5ee;display:flex;align-items:center;justify-content:center;color:#1f7a4d">{ic("check",32,"#1f7a4d",2.6)}</span>
    <h2 class="h3">{S["p_h"]}</h2>
    <p class="b1 muted">{received}</p>
  </div>
  <div class="card" style="padding:24px 24px 20px">
    <div class="steps">
      <div class="step done"><span class="line"></span><span class="dot">{ic("check",16,"#fff",3)}</span><span class="l">{l1}</span><span class="s">{s1}</span></div>
      <div class="step cur"><span class="line"></span><span class="dot">2</span><span class="l">{l2}</span><span class="s">{s2}</span></div>
      <div class="step"><span class="line"></span><span class="dot">3</span><span class="l">{l3}</span><span class="s">{s3}</span></div>
    </div>
    <div class="divider" style="margin:16px 0 12px"></div>
    <div style="display:flex;align-items:center;justify-content:center;gap:10px">
      {ic("bell",16,"#395ad2")}<span class="b2" style="font-weight:500">{expect}</span>
    </div>
  </div>
  <div class="card" style="padding:24px;display:flex;gap:20px;align-items:flex-start">
    <span class="tav">{ic("person",20)}</span>
    <div style="display:flex;flex-direction:column;gap:8px;flex:1 1 auto">
      <p class="sub1">{S["p_teacher_h"]}</p>
      <p class="b1">{teacher_body}</p>
    </div>
  </div>
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
    <p class="sub1">{S["p_sub_h"]}</p>
    <div class="filerow" style="border:0;background:#f2f2f4">
      <span class="ficon">{ic("filetext",22)}</span>
      <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:2px">
        <p class="b2" style="font-weight:700">{file_name}</p>
        <p class="cap">{file_meta}</p>
      </div>
      <button class="btn ghost">{ic("eye",18)}{S["p_view"]}</button>
      <a class="btn neutral" href="{replace_to}">{ic("refresh",18)}{S["p_replace"]}</a>
    </div>
    <p class="cap">{replace_note}</p>
  </div>
  <div style="height:8px"></div>
</div></div>
<a class="demo" href="{demo_to}"><span class="tag">DEMO</span>{S["p_demo"]}{ic("right",16,"#fff",2.4)}</a>'''
    return page(S, S["titles"]["pending" if draft == 1 else "pending2"], body)

def feedback_cards(S, cards, jump_prefix="j", since=None):
    """since: {card index: label} — on a second return, what changed is said inside the card (PM, 3 Nov:
    'can't this just be in the feedback card itself as content?'), not in a block of its own."""
    out = ""
    for i, (kind, crit, quote, body, ref) in enumerate(cards):
        n = i + 1
        vd = "ok" if kind == "good" else "flag"
        sc = f'<span class="chip {"done" if kind == "good" else "wait"}" style="height:22px;font-size:11px">{ic("check" if kind == "good" else "plus", 12, "currentColor", 2.6)}{since[i]}</span>' if since and i in since else ""
        out += f'''<div id="card-{n}" class="fb-card {{{{h{n}}}}}">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding-right:36px"><span class="badge {kind}"><i class="n">{n}</i>{S["labels"][kind]}</span><span class="ctag">{crit}</span><span class="vd {vd}">{S["t_vd"][vd]}</span>{sc}</div>
      <blockquote class="quote {kind}">“{quote}”</blockquote>
      <p class="fbody">{body}</p>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap"><span class="ref">{ic("book",14)}{ref}</span><a class="cap" style="color:#395ad2;font-weight:700;display:inline-flex;align-items:center;gap:4px;text-decoration:none" href="{fn("F-Chat", S["lang"])}">{ic("message",14)}{S["f_ask_ai"]}</a></div>
      <button class="jump" onClick="{{{{jc{n}}}}}" aria-label="{S["f_jump"]}">{ic("scan",18)}</button>
    </div>'''
    return out

def coverage_strip(S, cards):
    """Verdict per rubric criterion (3 Nov; [S35] #6, [S31] F3): every criterion gets exactly one verdict —
    flag where a card points at it, ok otherwise — so the student sees all six, not only the commented ones."""
    flagged = {crit for kind, crit, *_ in cards if kind != "good"}
    rows = ""
    for name, _ in S["t_rubric"]:
        # "not judged" (3 Nov trace): a criterion the pipeline must not judge from the file — Kindai's criterion 6,
        # generative-AI skill, is the professor's from the chat log (Slack 21 Oct); Kyushu's handwriting neatness is the same case
        # a "not judged" value was tried here for Kindai's criterion 6 and reverted (PM, 3 Nov: the AI judges every criterion; the teacher edits before return)
        vd = "flag" if any(f in name or name in f for f in flagged) else "ok"
        rows += f'<span class="r"><span>{name}</span><span class="vd {vd}">{S["t_vd"][vd]}</span></span>'
    return f'<div class="fb-card" style="gap:8px"><span class="badge sum" style="background:#f2f2f4;color:#1c1e2c">{S["f_cov_h"]}</span><div class="cov">{rows}</div><span class="cap">{S["f_cov"]}</span></div>'

def marks_html(raw, kinds_by_para):
    """kinds_by_para: {para_index: (n, kind)}"""
    ps = []
    for i, p in enumerate(raw):
        if i in kinds_by_para:
            n, kind = kinds_by_para[i]
            ps.append(f'<p class="raw"><button id="mark-{n}" class="fbm {kind} {{{{h{n}}}}}" onClick="{{{{jm{n}}}}}"><i class="n">{n}</i>{p}</button></p>')
        else:
            ps.append(f'<p class="raw">{p}</p>')
    return "".join(ps)

HIT_LOGIC = """state = { hit: 0, from: "" };
  componentDidUpdate(prevProps, prevState) {
    if (!this.state.hit || (prevState.hit === this.state.hit && prevState.from === this.state.from)) return;
    const target = (this.state.from === "mark" ? "card-" : "mark-") + this.state.hit;
    const el = document.getElementById(target);
    if (el && el.scrollIntoView) el.scrollIntoView({ block: "center", behavior: "smooth" });
  }
  renderVals() {
    const h = this.state.hit;
    const cls = (n) => (h === n ? "hit" : "");
    const go = (n, from) => () => this.setState({ hit: n, from });
    return {
      h1: cls(1), h2: cls(2), h3: cls(3),
      jm1: go(1, "mark"), jm2: go(2, "mark"), jm3: go(3, "mark"),
      jc1: go(1, "card"), jc2: go(2, "card"), jc3: go(3, "card"),
    };
  }"""

def feedback(S, L, draft=False):
    """draft=True → 04-Draft: the AI feedback on a pre-submission draft (PRD v1.18 C3 pre-submission row; trace 3 Nov:
    the LO's draft feedback used to link into the Kindai Excel trial board X3, a different assignment and rubric).
    Same engine, same rubric, same cards; no teacher note, no ★, no resubmit — a draft is not a submission."""
    screen = "04-Draft" if draft else "04-Feedback"
    raw_html = marks_html(S["raw"], {1: (1, "good"), 2: (2, "ask"), 3: (3, "todo")})
    footer = f'<p class="cap" style="padding:0 4px 8px">{S["f_footer"]}</p>' if S["f_footer"] else ""
    chip = (f'<span class="chip wait" style="height:28px">{ic("sparkle",14)}{S["f_draft_chip"]}</span>' if draft
            else f'<span class="chip done" style="height:28px">{ic("check",14,"#1f7a4d",2.6)}{S["f_chip"]}</span>')
    acts = (f'<a class="btn primary" href="{fn("02-Assignment",L)}">{S["f_draft_back"]}{ic("right",18,"#fff",2.4)}</a>' if draft else
            f'<button class="btn neutral">{ic("download",18)}{S["f_save"]}</button><a class="btn primary" href="{fn("02-Assignment",L) + "#second"}">{S["f_resubmit"]}{ic("right",18,"#fff",2.4)}</a>')
    under = S["f_draft_note"] if draft else S["f_resub_due"]
    tnote = "" if draft else f'''<div class="fb-card" style="background:#eef1ff;border-color:#dfe4ff;flex-direction:row;gap:14px;align-items:flex-start">
          <span class="tav" style="background:#fff">{ic("person",20)}</span>
          <div style="display:flex;flex-direction:column;gap:6px;flex:1 1 auto">
            <p class="sub1" style="font-size:14px;line-height:18px">{S["f_tnote_h"]}</p>
            <p class="b2" style="line-height:22px">{S["f_tnote"]}</p>
            <span class="chip hl" style="align-self:flex-start">{mi("star", 14, "#b7791f")}{S["f_hl"]}</span>
          </div>
        </div>'''
    body = header(S, screen, S["lo_fb7"], crumb=S["a_crumb"], back_href=fn("02-Assignment" if draft else "Main",L), right_extra=chip) + f'''
<div class="body" style="display:flex;flex-direction:column;gap:16px;overflow:hidden">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex:0 0 auto">
    <div style="display:flex;flex-direction:column;gap:2px;min-width:0">
      <h2 class="h4" style="font-size:20px;line-height:28px;font-weight:700">{S["a_h"]}</h2>
      <p class="b2 muted">{S["f_draft_meta"] if draft else S["f_meta"]}</p>
      {("<p class=cap>" + S["f_decl_echo"] + "</p>") if DECL else ""}
    </div>
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:6px">
      <div style="display:flex;gap:12px">{acts}</div>
      <span class="cap" style="max-width:520px;text-align:right">{under}</span>
    </div>
  </div>
  <div style="display:flex;gap:16px;flex:1 1 auto;min-height:0">
    <section class="pane" style="flex:1.1 1 0">
      <div class="pane-h">
        <div class="row" style="gap:10px">{ic("filetext",18,"#404564")}<span class="b2" style="font-weight:700">{S["a_file"]}</span></div>
      </div>
      <div class="pane-b">
        <h3 style="font-size:18px;line-height:28px;font-weight:700;margin:0 0 4px;text-align:center">{S["f_raw_title"]}</h3>
        <p class="cap" style="text-align:center;margin-bottom:20px">{S["f_raw_meta"]}</p>
        {raw_html}
      </div>
    </section>
    <section class="pane" style="flex:0.9 1 0;background:transparent;box-shadow:none;overflow:visible">
      <div class="pane-b" style="padding:0;display:flex;flex-direction:column;gap:12px">
        {tnote}
        <div class="fb-card">
          <span class="badge sum">{S["f_sum"]}</span>
          <p class="fbody">{S["f_sum_body"]}</p>
        </div>
        {coverage_strip(S, S["cards"])}
        {feedback_cards(S, S["cards"])}
        {footer}
      </div>
    </section>
  </div>
</div>'''
    return page(S, S["titles"]["fb"] + (" (draft)" if draft else ""), body, HIT_LOGIC)

def resubmit(S, L):
    selfchips = "".join(f'<button class="chip pick {{{{s{i}}}}}" onClick="{{{{ts{i}}}}}">{lbl}</button>' for i, lbl in enumerate(S["r_self"]))
    body = header(S, "06-Resubmit", S["r_title"], crumb=S["a_crumb"], back_href=fn("04-Feedback",L),
                  right_extra=f'<span class="chip wait" style="height:28px">{ic("refresh",14)}{S["r_h"]} {S["sep"]} {S["r_due"]}</span>') + f'''
<!-- the left pane — last time's comments as a tickable checklist with the teacher's note — was removed (PM, 3 Nov: can remove the section); the feedback already received is listed under the pre-submission card instead -->
<div class="body"><div class="col">
    <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
      <div style="display:flex;align-items:center;justify-content:space-between">
        <p class="sub1">{S["a_upload_h"]}</p>
        <span class="cap">{S["a_upload_meta"]}</span>
      </div>
      {upload_block(S, S["r_submit"], S["r_file"], S["r_file_meta"], S["r_note"], fn("03-Pending",L))}
    </div>
    {prefb_block(S, L, extra=S["pf_hist_ret"])}
    {decl_block(S)}
    <div class="card" style="padding:16px 24px">
      {submit_row(S, S["r_submit"], S["r_note"], fn("03-Pending",L))}
    </div>
</div></div>'''
    logic = """state = { picked: "", k2: false, k3: false, s0: true, s1: false, d0: false, d1: false, d2: false, d3: false };
  renderVals() {
    return {
      picked: this.state.picked !== "",
      empty: this.state.picked === "",
      pickedFile: this.state.picked === "file",
      pickedPhotos: this.state.picked === "photos",
      pick: () => this.setState({ picked: "file" }),
      pickPhotos: () => this.setState({ picked: "photos" }),
      clear: () => this.setState({ picked: "" }),
      k2: this.state.k2 ? "on" : "", k3: this.state.k3 ? "on" : "",
      tk2: () => this.setState({ k2: !this.state.k2 }),
      tk3: () => this.setState({ k3: !this.state.k3 }),
      s0: this.state.s0 ? "sel" : "", s1: this.state.s1 ? "sel" : "",
      ts0: () => this.setState({ s0: true, s1: false }),
      ts1: () => this.setState({ s0: false, s1: true }),""" + DECL_LOGIC + """
    };
  }"""
    return page(S, S["titles"]["resub"], body, logic)

def feedback2(S, L):
    raw_html = marks_html(S["raw2"], {2: (1, "good"), 3: (2, "good"), 0: (3, "todo")})
    footer = f'<p class="cap" style="padding:0 4px 8px">{S["f2_footer"]}</p>' if S["f2_footer"] else ""
    # the 前回からの変化 block (fixed ②, fixed ③, one new comment, own-words line) was here and was folded into
    # the cards as chips (PM, 3 Nov: it is content, not a block)
    body = header(S, "08-Feedback2", S["lo_fb7"], crumb=S["a_crumb"], back_href=fn("Main",L),
                  right_extra=f'<span class="chip done" style="height:28px">{ic("check",14,"#1f7a4d",2.6)}{S["f2_chip"]}</span>') + f'''
<div class="body" style="display:flex;flex-direction:column;gap:16px;overflow:hidden">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex:0 0 auto">
    <div style="display:flex;flex-direction:column;gap:2px;min-width:0">
      <h2 class="h4" style="font-size:20px;line-height:28px;font-weight:700">{S["a_h"]}</h2>
      <p class="b2 muted">{S["f2_meta"]}</p>
    </div>
    <div style="display:flex;gap:12px">
      <button class="btn primary">{ic("download",18)}{S["f_save"]}</button>
    </div>
  </div>
  <div style="display:flex;gap:16px;flex:1 1 auto;min-height:0">
    <section class="pane" style="flex:1.1 1 0">
      <div class="pane-h">
        <div class="row" style="gap:10px">{ic("filetext",18,"#404564")}<span class="b2" style="font-weight:700">{S["r_file"]}</span></div>
      </div>
      <div class="pane-b">
        <h3 style="font-size:18px;line-height:28px;font-weight:700;margin:0 0 4px;text-align:center">{S["f_raw_title"]}</h3>
        <p class="cap" style="text-align:center;margin-bottom:20px">{S["f2_raw_meta"]}</p>
        {raw_html}
      </div>
    </section>
    <section class="pane" style="flex:0.9 1 0;background:transparent;box-shadow:none;overflow:visible">
      <div class="pane-b" style="padding:0;display:flex;flex-direction:column;gap:12px">
        <div class="fb-card" style="background:#eef1ff;border-color:#dfe4ff;flex-direction:row;gap:14px;align-items:flex-start">
          <span class="tav" style="background:#fff">{ic("person",20)}</span>
          <div style="display:flex;flex-direction:column;gap:6px;flex:1 1 auto">
            <p class="sub1" style="font-size:14px;line-height:18px">{S["f_tnote_h"]}</p>
            <p class="b2" style="line-height:22px">{S["f2_tnote"]}</p>
          </div>
        </div>
        <div class="fb-card">
          <span class="badge sum">{S["f_sum"]}</span>
          <p class="fbody">{S["f2_sum_body"]}</p>
        </div>
        {feedback_cards(S, S["cards2"], since=S["f2_since"])}
        {footer}
      </div>
    </section>
  </div>
</div>'''
    return page(S, S["titles"]["fb2"], body, HIT_LOGIC)

def todo(S, L):
    sep = " ・ " if L == "ja" else " · "
    def trow(icon, title, course_, chip, href=None, sparkle=False, done=False, off=False, when=""):
        return lo_row(icon, title, f'{course_}{(sep + when) if when else ""}', chip=chip, href=href, sparkle=sparkle, done=done, off=off)
    body = header(S, "05-Todo", S["todo"], crumb=S["crumb_study"]) + f'''
<div class="body"><div class="col">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <p class="sub1">{S["t_week"]}</p>
    <span class="cap">{S["t_week_cap"]}</span>
  </div>
  {trow("filetext", S["lo_fb7"], S["course"], f'<span class="chip wait">{ic("refresh",12)}{S["t_fb7_chip"]}</span>', href=fn("04-Feedback",L), sparkle=True, when=S["t_fb7_when"])}
  {trow("message", S["t_ref7"], S["course"], f'<span class="chip review">{S["p_chip"]}</span>', sparkle=True, when=S["t_ref7_when"])}
  {trow("sparkle", S["p_lo"], S["course"], f'<span class="chip review">{S["p_todo_chip"]}</span>', href=fn("P-Sets",L), sparkle=True)}
  {trow("pencil", S["g_lo"], S["course"], f'<span class="chip wait">{S["q_chip_todo"]}</span>', href=fn("Q-Detail",L), sparkle=True, when=S["q_todo_when"])}
  {trow("play", S["t_video"], S["course"], f'<span class="chip done">{S["t_done"]}</span>', done=True)}
  {sect(f'<span style="color:#d13842">{S["t_late_h"]}</span>')}
  {trow("filetext", S["t_late"], S["course"], f'<span class="chip late">{S["t_late_chip"]}</span>', sparkle=True, href=fn("02-Assignment",L))}
  {sect(S["t_up_h"], f'<span class="cap">{S["t_up_cap"]}</span>', muted=True)}
  {trow("filetext", S["lo_fb8"], S["course"], f'<span class="chip pre">{S["t_fb8_chip"]}</span>', sparkle=True, off=True)}
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["titles"]["todo"], body)

BUILDERS = {"Main": course, "02-Assignment": assignment, "03-Pending": lambda S, L: pending(S, L, 1), "04-Feedback": feedback,
            "08-Feedback2": feedback2, "05-Todo": todo, "04-Draft": lambda S, L: feedback(S, L, draft=True)}

# ======================= MOBILE (375 x 812) =======================
import random

def paper_svg():
    """A drawn stand-in for a photographed handwritten answer sheet (no image assets available offline)."""
    r = random.Random(7)
    parts = ['<rect width="210" height="297" fill="#fdfdfb"/>']
    for y in range(34, 290, 9):
        parts.append(f'<line x1="14" y1="{y}" x2="196" y2="{y}" stroke="#dcdfe9" stroke-width=".5"/>')
    def squig(x0, y, x1, amp=1.6, step=4.5):
        d = f"M{x0} {y}"
        x = x0
        while x < x1:
            cx = x + step / 2; cy = y + r.uniform(-amp, amp)
            x2 = min(x + step, x1); y2 = y + r.uniform(-amp * .6, amp * .6)
            d += f" Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
            x = x2
        return d
    parts.append(f'<path d="{squig(40, 24, 168, 2.2, 6)}" fill="none" stroke="#2f3550" stroke-width="1.7" stroke-linecap="round"/>')
    ys = list(range(43, 130, 9)) + list(range(205, 286, 9))
    for i, y in enumerate(ys):
        x1 = (196 - r.uniform(0, 40)) if i % 5 != 4 else (90 + r.uniform(0, 30))
        parts.append(f'<path d="{squig(16, y - 3, x1)}" fill="none" stroke="#2f3550" stroke-width="1.1" stroke-linecap="round"/>')
    parts.append('<rect x="40" y="136" width="130" height="62" fill="none" stroke="#2f3550" stroke-width="1"/>')
    parts.append('<line x1="48" y1="192" x2="164" y2="192" stroke="#2f3550" stroke-width="1"/><line x1="48" y1="142" x2="48" y2="192" stroke="#2f3550" stroke-width="1"/>')
    for k in range(14):
        x = 52 + k * 7.5 + r.uniform(-2, 2); yv = 188 - k * 2.6 + r.uniform(-7, 7)
        parts.append(f'<circle cx="{x:.1f}" cy="{yv:.1f}" r="1.6" fill="#395ad2"/>')
    parts.append('<circle cx="158" cy="147" r="2.2" fill="#d13842"/>')
    parts.append('<line x1="52" y1="186" x2="160" y2="156" stroke="#2f3550" stroke-width=".8" stroke-dasharray="2 2"/>')
    return f'<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{"".join(parts)}</svg>'
PAPER = paper_svg()

def paper(w, h, left, top, rot=-3, box=(375, 812)):
    """Placed as a share of its box, so the same markup holds at any viewport size."""
    bw, bh = box
    return (f'<div class="paper" style="left:{left / bw:.2%};top:{top / bh:.2%};'
            f'width:{w / bw:.2%};height:{h / bh:.2%};transform:rotate({rot}deg)">{PAPER}</div>')

def paper_inline(w, h, shadow=True):
    sh = "" if shadow else "box-shadow:none;"
    return f'<span class="paper" style="position:static;display:block;width:{w}px;height:{h}px;{sh}flex:0 0 {w}px">{PAPER}</span>'

def status_bar(dark=False):
    c = "#fff" if dark else "#000"
    return f'''<div class="sb" style="color:{c}"><span>9:41</span><span class="si">
      <svg width="18" height="12" viewBox="0 0 18 12" fill="{c}" aria-hidden="true"><rect x="0" y="8" width="3" height="4" rx=".8"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8"/><rect x="10" y="3" width="3" height="9" rx=".8"/><rect x="15" y="0" width="3" height="12" rx=".8"/></svg>
      <svg width="16" height="12" viewBox="0 0 16 12" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M1.5 4.2a9.5 9.5 0 0 1 13 0M4 7a6 6 0 0 1 8 0M6.5 9.7a2.5 2.5 0 0 1 3 0"/></svg>
      <svg width="27" height="13" viewBox="0 0 27 13" fill="none" aria-hidden="true"><rect x=".5" y=".5" width="23" height="12" rx="3" stroke="{c}" opacity=".5"/><rect x="2" y="2" width="18" height="9" rx="1.6" fill="{c}"/><path d="M25.5 4.5v4" stroke="{c}" opacity=".5" stroke-width="1.4" stroke-linecap="round"/></svg>
    </span></div>'''

def mlang(S, screen):
    ja_on = S["lang"] == "ja"
    ja = f'<span class="seg-i on">{S["m_lang_ja"]}</span>' if ja_on else f'<a class="seg-i" href="{fn(screen,"ja")}" lang="ja">{S["m_lang_ja"]}</a>'
    en = f'<span class="seg-i on">{S["m_lang_en"]}</span>' if not ja_on else f'<a class="seg-i" href="{fn(screen,"en")}" lang="en">{S["m_lang_en"]}</a>'
    return f'<div class="mseg" role="group" aria-label="{S["lang_aria"]}">{ja}{en}</div>'

def mheader(S, screen, title, back_href=None, right=""):
    left = (f'<a class="mib" href="{back_href}" aria-label="{S["m_back"]}">{ic("left",28)}</a>' if back_href
            else f'<button class="mib" aria-label="{S["m_back"]}">{ic("left",28)}</button>')
    return f'<header class="mhdr">{left}<h1 class="mt">{title}</h1>{right}{mlang(S, screen)}</header>'

def mnav(S, active=0):
    icons = ["book", "message", "calendar"]
    items = "".join(f'<span class="ni{" on" if i == active else ""}">{ic(icons[i],28,"currentColor",1.8)}{lbl}</span>' for i, lbl in enumerate(S["m_nav"]))
    return f'<nav class="mnav">{items}</nav>'

def mpage(S, screen, title, body, logic="renderVals(){ return {}; }", dark=False, over_nav=False):
    return f'''<!doctype html>
<html lang="{S["lang"]}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{HELMET}
<div class="mroot{" dark" if dark else ""}" style="width: 375px; height: 812px;">
{status_bar(dark)}
{body}
{device_toggle(S, screen, mobile=True, over_nav=over_nav)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":375,"height":812}}}}'>
class Component extends DCLogic {{
  {logic}
}}
</script>
</body>
</html>
'''

def m_main(S, L):
    fbchip = lt(S["lt_fb"], True) + f'<span class="chip wait">{S["chip_notsub"]}</span>'
    body = mheader(S, "M-Main", S["t71"]) + f'''
<div class="mbody nav">
  <p class="cap" style="margin:-4px 0 -8px">{S["m_crumb"]}</p>
  <div class="banner">{ic("check",24,"#fff",2.6)}<b>{S["m_banner_n"]}</b><span>{S["m_banner_l"]}</span></div>
  {lo_row("play", S["lo_video"], S["lo_video_s"], chip=lt(S["lt_video"]), done=True)}
  {lo_row("filetext", S["lo_pdf"], S["lo_pdf_s"], chip=lt(S["lt_doc"]), done=True)}
  {lo_row("pencil", S["g_lo"], S["q_lo_sub"], chip=lt(S["q_lt"], True) + f'<span class="chip wait">{S["q_chip_todo"]}</span>', href=fn("MQ-Detail",L), sparkle=True)}
  {lo_row("table", S["lo_xlsx"], S["lo_xlsx_s"], chip=lt(S["lt_file"]), done=True)}
  {lo_row("filetext", S["lo_fb7_name"], S["lo_fb_s"], chip=fbchip, href=fn("M-Assignment",L), sparkle=True)}
  {lo_row("sparkle", S["p_lo"], S["p_course_sub"], chip=lt(S["p_lt"], True) + f'<span class="chip review">{S["p_todo_chip"]}</span>', href=fn("M-PSets",L), sparkle=True)}
</div>
{mnav(S, 0)}'''
    return mpage(S, "M-Main", S["m_titles"]["main"], body, over_nav=True)

def m_assignment(S, L):
    crit = "".join(f'<span class="chip neutral">{c}</span>' for c in S["criteria"])
    body = mheader(S, "M-Assignment", S["lo_fb7_name"], back_href=fn("M-Main",L)) + f'''
<div class="mbody">
  <div class="mcard">
    <div style="display:flex;flex-direction:column;gap:6px">
      <h2 class="mh">{S["a_h"]}</h2>
      <p class="cap">{S["a_meta"]}</p>
      <span class="chip wait" style="align-self:flex-start">{ic("clock",14)}{S["a_due"]}</span>
    </div>
    <p class="b2" style="line-height:22px">{S["a_desc"]}</p>
    <div class="divider"></div>
    <p class="sub1" style="font-size:14px">{S["a_crit_h"]}</p>
    <div class="crit">{crit}</div>
  </div>
  <div class="mcard">
    <p class="sub1" style="font-size:14px">{S["a_upload_h"]}</p>
    <a class="opt pri" href="{fn("M-Crop",L)}"><span class="oi">{ic("camera",24)}</span><span class="ot"><b>{S["m_opt_cam"]}</b><span>{S["m_opt_cam_s"]}</span></span>{ic("right",20,"#395ad2",2.4)}</a>
    <button class="opt {{{{mfOn}}}}" onClick="{{{{toFile}}}}" style="font:inherit;text-align:left;cursor:pointer"><span class="oi">{ic("upload",24)}</span><span class="ot"><b>{S["m_opt_file"]}</b><span>{S["m_opt_file_s"]}</span></span>{ic("down",20,"#c7c7cc",2.4)}</button>
    <sc-if value="{{{{mFile}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;flex-direction:column;gap:12px;padding:4px 0 8px">{upload_block(S, S["a_submit"], S["a_file"], S["a_file_meta"], S["a_note"], fn("M-Pending",L))}</div></sc-if>
    <button class="opt {{{{mtOn}}}}" onClick="{{{{toText}}}}" style="font:inherit;text-align:left;cursor:pointer"><span class="oi">{ic("filetext",24)}</span><span class="ot"><b>{S["m_opt_text"]}</b><span>{S["m_opt_text_s"]}</span></span>{ic("down",20,"#c7c7cc",2.4)}</button>
    <sc-if value="{{{{mText}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;flex-direction:column;gap:10px;padding:4px 0 8px">
      <sc-if value="{{{{isTyping}}}}" hint-placeholder-val="{{{{true}}}}">
        <textarea id="ta-answer" class="ta" style="min-height:180px" placeholder="{S["a_ta_ph"]}" maxlength="2000" defaultValue="{{{{ttext}}}}" onInput="{{{{onType}}}}"></textarea>
        <div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><span class="cap">{S["a_ta_note"]}</span><span class="cap" style="white-space:nowrap;font-weight:700">{{{{tcount}}}} / 2,000 {S["a_ta_unit"]}</span></div>
        <sc-if value="{{{{noText}}}}" hint-placeholder-val="{{{{true}}}}"><span class="mbtn dis">{ic("check",18,"rgba(28,30,44,.38)")}{S["a_ta_confirm"]}</span></sc-if>
        <sc-if value="{{{{hasText}}}}" hint-placeholder-val="{{{{false}}}}"><button class="mbtn neutral" onClick="{{{{confirm}}}}">{ic("check",18)}{S["a_ta_confirm"]}</button></sc-if>
      </sc-if>
      <sc-if value="{{{{isConfirmed}}}}" hint-placeholder-val="{{{{false}}}}">
        <div class="filerow" style="align-items:flex-start"><span class="ficon" style="background:#eef1ff;color:#395ad2">{ic("filetext",22)}</span><div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:6px"><p class="b2" style="font-weight:700;display:flex;align-items:center;gap:6px">{ic("check",14,"#1f7a4d",3)}{S["a_ta_confirmed"]} {S["sep"]} {{{{tcount}}}} {S["a_ta_unit"]}</p><p class="b2 muted" style="white-space:pre-wrap;max-height:110px;overflow:hidden">{{{{ttext}}}}</p><p class="b2" style="background:#f7f8fc;border-radius:10px;padding:10px 12px"><b>{S["a_q_who"]}</b>　{S["a_q_reply"]}</p><a class="cap" style="font-weight:700" href="{fn("MF-Chat", L) if "MF-Chat" in MSCREENS else "#"}">{S["a_q_more"]} →</a></div></div>
        <button class="mbtn neutral" onClick="{{{{edit}}}}">{S["a_ta_edit"]}</button>
      </sc-if>
    </div></sc-if>
    <p class="cap">{S["a_note"]}</p>
  </div>
  <div class="mcard" style="gap:4px">
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px;gap:8px"><p class="sub1" style="font-size:14px">{S["pf_h"]}</p><span class="cap">{S["pf_count"]}</span></div>
    <p class="cap">{S["pf_note"]}</p>
    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{false}}}}"><a class="mbtn neutral" href="{fn("M-Draft", L)}">{ic("sparkle",18)}{S["pf_btn"]}</a></sc-if>
    {pf_history(S, L, True)}
  </div>
  <sc-if value="{{{{anyMode}}}}" hint-placeholder-val="{{{{false}}}}">{m_submit_row(S, fn("M-Pending",L))}</sc-if>
  <div style="height:8px"></div>
</div>'''
    # the file / photos and typed-answer boards (old M6 / M7) were folded in as expanding modes (3 Nov, PM)
    logic = """state = { mode: "", picked: "", tlen: 0, ttext: "", confirmed: false };
  renderVals() {
    const m = this.state.mode, isText = m === "text", isFile = m === "file";
    const ready = isFile && this.state.picked !== "";
    return {
      anyMode: m !== "", mFile: isFile, mText: isText, mfOn: isFile ? "pri" : "", mtOn: isText ? "pri" : "",
      toFile: () => this.setState({ mode: isFile ? "" : "file" }), toText: () => this.setState({ mode: isText ? "" : "text" }),
      picked: ready, empty: !ready,
      pickedFile: isFile && this.state.picked === "file", pickedPhotos: isFile && this.state.picked === "photos",
      pick: () => this.setState({ picked: "file" }), pickPhotos: () => this.setState({ picked: "photos" }), clear: () => this.setState({ picked: "" }),
      isTyping: isText && !this.state.confirmed, isConfirmed: isText && this.state.confirmed,
      noText: this.state.tlen === 0, hasText: this.state.tlen > 0,
      onType: (e) => { const v = e.target.value || ""; this.setState({ tlen: v.length, ttext: v }); },
      confirm: () => this.setState({ confirmed: true }), edit: () => this.setState({ confirmed: false }),
      ttext: this.state.ttext, tcount: String(this.state.tlen),
    };
  }"""
    return mpage(S, "M-Assignment", S["m_titles"]["assign"], body, logic=logic)

def m_camera(S, L):
    body = f'''
<div class="desk"></div>
{paper(250, 340, 62, 215, -3)}
<div class="cam-scrim"></div>
<div class="ctop"><a class="cbtn" href="{fn("M-Assignment",L)}" aria-label="{S["m_close"]}">{ic("x",22)}</a><span class="t">{S["m_cam_title"]}</span><span class="cpill">{ic("filetext",14)}{S["m_cam_page"]}</span></div>
<div class="guide" style="left:9.07%;top:21.92%;width:81.87%;height:51.48%"><i class="tl"></i><i class="tr"></i><i class="bl"></i><i class="br"></i></div>
<p class="chint">{S["m_cam_hint"]}</p>
<div class="shutter-row">
  <button class="gbtn l" aria-label="{S["m_cam_gallery"]}">{ic("image",22)}</button>
  <a class="shutter" href="{fn("M-Crop",L)}" aria-label="{S["m_cam_shutter"]}">{ic("camera",30,"#fff",2)}</a>
  <button class="gbtn r" aria-label="{S["m_cam_flash"]}">{ic("flash",22)}</button>
</div>'''
    return mpage(S, "M-Camera", S["m_titles"]["cam"], body, dark=True)

# The band is a share of the photo box, so it holds at any viewport size.
CROP_LOGIC = """state = { fit: false };
  renderVals() {
    const W = 343, H = 452;
    const r = this.state.fit ? { l: 48, t: 62, w: 247, h: 328 } : { l: 26, t: 30, w: 291, h: 392 };
    const x = (v) => (100 * v / W).toFixed(3) + "%";
    const y = (v) => (100 * v / H).toFixed(3) + "%";
    return {
      fitOn: this.state.fit ? "on" : "",
      toggle: () => this.setState({ fit: !this.state.fit }),
      bl: x(r.l), bt: y(r.t), bw: x(r.w), bh: y(r.h),
      vt: y(r.t), vb: y(H - r.t - r.h), vl: x(r.l), vr: x(W - r.l - r.w),
    };
  }"""

def m_crop(S, L):
    body = f'''
<div class="ctop flow"><a class="cbtn" href="{fn("M-Assignment",L)}" aria-label="{S["m_close"]}">{ic("x",22)}</a><span class="t">{S["m_crop_title"]}</span><span class="cpill">{S["m_cam_page"]}</span></div>
<div class="photo">
  <div class="desk"></div>
  {paper(230, 315, 56, 68, -3, box=(343, 452))}
  <div class="veil" style="left:0;right:0;top:0;height:{{{{vt}}}}"></div>
  <div class="veil" style="left:0;right:0;bottom:0;height:{{{{vb}}}}"></div>
  <div class="veil" style="left:0;top:{{{{vt}}}};height:{{{{bh}}}};width:{{{{vl}}}}"></div>
  <div class="veil" style="right:0;top:{{{{vt}}}};height:{{{{bh}}}};width:{{{{vr}}}}"></div>
  <div class="band" style="left:{{{{bl}}}};top:{{{{bt}}}};width:{{{{bw}}}};height:{{{{bh}}}}"><span class="hd tl"></span><span class="hd tr"></span><span class="hd bl"></span><span class="hd br"></span></div>
</div>
<div class="cctl">
  <p class="crop-cap">{S["m_crop_cap"]}</p>
  <div class="ctools">
    <button class="tool {{{{fitOn}}}}" onClick="{{{{toggle}}}}">{ic("scan",15)}{S["m_crop_auto"]}</button>
    <button class="tool">{ic("rotate",15)}{S["m_crop_rotate"]}</button>
    <span class="tool">{ic("camera",15)}{S["m_crop_retake"]}</span>
  </div>
  <p class="cnote">{S["m_crop_note"]}</p>
  <div class="thumbs">
    <span class="thumb-w"><span class="thumb on"><span class="no">1</span>{paper_inline(40, 52, False)}</span>{S["m_cam_page"]}</span>
    <span class="thumb-w"><span class="thumb add" aria-label="{S["m_add_page"]}">{ic("plus",24)}</span>{S["m_add_page"]}</span>
  </div>
  <a class="crop-next" href="{fn("M-Pages",L)}">{S["m_next"]}{ic("right",18,"#fff",2.4)}</a>
</div>'''
    return mpage(S, "M-Crop", S["m_titles"]["crop"], body, logic=CROP_LOGIC, dark=True)

def m_submit_row(S, href):
    """Disabled until something is picked or confirmed, then the real submit."""
    return f'''<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{true}}}}">
    <span class="mbtn dis">{ic("sparkle",18,"rgba(28,30,44,.38)")}{S["a_submit"]}</span>
  </sc-if>
  <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{false}}}}">
    <a class="mbtn primary" href="{href}">{ic("sparkle",18,"#fff")}{S["a_submit"]}</a>
  </sc-if>
  <p class="cap" style="text-align:center">{S["a_note"]}</p>'''

def m_pages(S, L):
    body = mheader(S, "M-Pages", S["m_pages_title"], back_href=fn("M-Crop",L)) + f'''
<div class="mbody">
  <div class="mcard" style="gap:10px">
    <div class="pstrip">
      <button class="pth on"><span class="no">1</span>{paper_inline(56, 74, False)}</button>
      <button class="pth"><span class="no">2</span>{paper_inline(56, 74, False)}</button>
      <a class="pth add" href="{fn("M-Crop",L)}" aria-label="{S["m_add_page"]}">{ic("plus",24)}</a>
    </div>
    <p class="cap" style="display:flex;align-items:center;gap:6px">{ic("grip",14)}{S["m_pages_hint"]}</p>
    <div class="preview">{paper_inline(200, 275)}<span class="pg">{S["m_pages_count"]}</span></div>
  </div>
  <div class="mcard" style="gap:4px">
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px;gap:8px"><p class="sub1" style="font-size:14px">{S["pf_h"]}</p><span class="cap">{S["pf_count"]}</span></div>
    <p class="cap">{S["pf_note"]}</p>
  </div>
  <a class="mbtn primary" href="{fn("M-Read",L)}">{ic("sparkle",18,"#fff")}{S["a_submit"]}</a>
  <p class="cap" style="text-align:center">{S["a_note"]}</p>
</div>'''
    return mpage(S, "M-Pages", S["m_titles"]["pages"], body)

def m_read(S, L):
    """Read-check (3 Nov; [S35] #5, [S33] image input, PRD C3 'OCR uncertainty is never the student's error'):
    the recognised text with low-confidence spans dashed as unconfirmed; tapping one opens the candidates;
    unconfirmed spans are excluded from typo / format / character-count findings. Then feedback."""
    spans = S["m_read_spans"]
    paras = []
    for ptxt in S["raw"]:
        for i, (src, _) in enumerate(spans):
            if src in ptxt:
                ptxt = ptxt.replace(src, f'<button class="unc" onClick="{{{{u{i}}}}}">{src}<sup style="font-size:9px;color:#d13842;margin-left:2px">{S["m_read_unconf"]}</sup></button>', 1)
        paras.append(f'<p class="mraw">{ptxt}</p>')
    sheets = "".join(f'''<sc-if value="{{{{o{i}}}}}" hint-placeholder-val="{{{{false}}}}"><p class="sub1" style="font-size:14px;margin-bottom:8px">{S["m_read_sheet_h"]}</p>
      {"".join(f'<button class="mbtn neutral" style="justify-content:flex-start;margin-bottom:8px{";border-color:#395ad2" if j == 0 else ""}" onClick="{{{{c{i}}}}}">{ic("check" if j == 0 else "right", 16)}{cand}</button>' for j, cand in enumerate(cands))}
      <input class="tinput" placeholder="{S["m_read_edit"]}" style="width:100%;margin-top:4px"></sc-if>''' for i, (src, cands) in enumerate(spans))
    body = mheader(S, "M-Read", S["m_read_title"], back_href=fn("M-Pages", L)) + f'''
<div class="mbody">
  <div class="mcard" style="gap:6px"><p class="b2" style="line-height:20px">{S["m_read_note"]}</p><span class="chip review" style="align-self:flex-start">{ic("alert",14)}{S["m_read_count"]}</span></div>
  <div class="mcard" style="gap:8px"><p class="sub1" style="font-size:14px">{S["f_raw_title"]}</p>{"".join(paras)}</div>
  <a class="mbtn primary" href="{fn("M-Pending",L)}">{ic("check",18,"#fff",2.6)}{S["m_read_ok"]}</a>
  <div style="height:24px"></div>
</div>
<sc-if value="{{{{open}}}}" hint-placeholder-val="{{{{false}}}}">
  <button class="scrim" onClick="{{{{close}}}}" aria-label="{S["m_close"]}"></button>
  <div class="sheet"><span class="grab"></span><button class="sx" onClick="{{{{close}}}}" aria-label="{S["m_close"]}">{ic("x",18)}</button>{sheets}</div>
</sc-if>'''
    logic = """state = { o: -1 };
  renderVals() { const o = this.state.o; return { open: o >= 0, o0: o === 0, o1: o === 1, u0: () => this.setState({ o: 0 }), u1: () => this.setState({ o: 1 }), c0: () => this.setState({ o: -1 }), c1: () => this.setState({ o: -1 }), close: () => this.setState({ o: -1 }) }; }"""
    return mpage(S, "M-Read", S["m_titles"]["read"], body, logic=logic)

def m_pending(S, L):
    (l1, s1), (l2, s2), (l3, s3) = S["p_steps"]
    teacher_body = S["p_teacher_body"].replace("{due}", S["p_due1"])
    body = mheader(S, "M-Pending", S["lo_fb7_name"], back_href=fn("M-Main",L)) + f'''
<div class="mbody">
  <div class="mcard" style="align-items:center;text-align:center;gap:8px;padding:24px 16px">
    <span style="width:56px;height:56px;border-radius:50%;background:#e6f5ee;display:flex;align-items:center;justify-content:center;color:#1f7a4d">{ic("check",28,"#1f7a4d",2.6)}</span>
    <h2 class="mh">{S["p_h"]}</h2>
    <p class="cap">{S["p_received"]}</p>
    <span class="chip review">{ic("clock",14)}{S["p_chip"]}</span>
  </div>
  <div class="mcard">
    <div class="vsteps">
      <div class="vstep done"><span class="line"></span><span class="dot">{ic("check",14,"#fff",3)}</span><span class="tt"><b>{l1}</b><span>{s1}</span></span></div>
      <div class="vstep cur"><span class="line"></span><span class="dot">2</span><span class="tt"><b>{l2}</b><span>{s2}</span></span></div>
      <div class="vstep"><span class="line"></span><span class="dot">3</span><span class="tt"><b>{l3}</b><span>{s3}</span></span></div>
    </div>
    <div class="divider"></div>
    <div style="display:flex;align-items:center;gap:8px">{ic("bell",16,"#395ad2")}<span class="b2" style="font-weight:500">{S["p_expect"]}</span></div>
  </div>
  <div class="mcard" style="flex-direction:row;gap:12px;align-items:flex-start">
    <span class="tav">{ic("person",20)}</span>
    <div style="display:flex;flex-direction:column;gap:6px;flex:1 1 auto;min-width:0"><p class="sub1" style="font-size:14px">{S["p_teacher_h"]}</p><p class="b2" style="line-height:22px">{teacher_body}</p></div>
  </div>
  <div class="mcard">
    <p class="sub1" style="font-size:14px">{S["p_sub_h"]}</p>
    <div style="display:flex;gap:12px;align-items:center">
      <div style="display:flex;gap:6px">{paper_inline(40, 52, False)}{paper_inline(40, 52, False)}</div>
      <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:2px"><p class="b2" style="font-weight:700">{S["lo_fb7_name"]}</p><p class="cap">{S["m_pending_pages"]}</p></div>
    </div>
    <div style="display:flex;gap:8px">
      <button class="mbtn neutral" style="flex:1 1 0">{ic("eye",18)}{S["p_view"]}</button>
      <a class="mbtn neutral" style="flex:1 1 0" href="{fn("M-Assignment",L)}">{ic("refresh",18)}{S["m_pending_replace"]}</a>
    </div>
    <p class="cap">{S["p_replace_note"]}</p>
  </div>
  <div style="height:40px"></div>
</div>
<a class="demo" style="right:12px;bottom:14px;padding:8px 10px 8px 12px" href="{fn("M-Feedback",L)}" aria-label="{S["p_demo"]}"><span class="tag">DEMO</span>{ic("right",16,"#fff",2.4)}</a>'''
    return mpage(S, "M-Pending", S["m_titles"]["pending"], body)

def m_sheet_block(S, n, kind, crit, quote, body, ref):
    vd = "ok" if kind == "good" else "flag"
    return f'''<sc-if value="{{{{s{n}}}}}" hint-placeholder-val="{{{{false}}}}">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding-right:36px"><span class="badge {kind}"><i class="n">{n}</i>{S["labels"][kind]}</span><span class="ctag">{crit}</span><span class="vd {vd}">{S["t_vd"][vd]}</span></div>
      <blockquote class="quote {kind}">“{quote}”</blockquote>
      <p class="fbody">{body}</p>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap"><span class="ref">{ic("book",14)}{ref}</span><a class="cap" style="color:#395ad2;font-weight:700;display:inline-flex;align-items:center;gap:4px;text-decoration:none" href="{fn("MF-Chat", S["lang"])}">{ic("message",14)}{S["f_ask_ai"]}</a></div>
    </sc-if>'''

def m_feedback(S, L, init=0, draft=False):
    screen = "M-Draft" if draft else "M-Feedback"
    raw_html = marks_html(S["raw"], {1: (1, "good"), 2: (2, "ask"), 3: (3, "todo")}).replace('class="raw"', 'class="mraw"')
    sheets = "".join(m_sheet_block(S, i + 1, *c) for i, c in enumerate(S["cards"]))
    pts = "".join(
        f'<button class="pt {{{{h{i+1}}}}}" onClick="{{{{jm{i+1}}}}}"><span class="badge {k}" style="height:20px;padding:0 6px;font-size:11px"><i class="n" style="width:14px;height:14px;font-size:9px">{i+1}</i>{S["labels"][k]}</span>{crit}</button>'
        for i, (k, crit, *_rest) in enumerate(S["cards"]))
    m_chip = (f'<span class="chip wait" style="align-self:flex-start">{ic("sparkle",14)}{S["f_draft_chip"]}</span>' if draft
              else f'<span class="chip done" style="align-self:flex-start">{ic("check",14,"#1f7a4d",2.6)}{S["f_chip"]}</span>')
    m_tnote = "" if draft else f'''<div class="mcard" style="flex-direction:row;gap:12px;align-items:flex-start">
    <span class="tav">{ic("person",20)}</span>
    <div style="display:flex;flex-direction:column;gap:6px;flex:1 1 auto;min-width:0"><p class="sub1" style="font-size:14px">{S["f_tnote_h"]}</p><p class="b2" style="line-height:22px">{S["f_tnote"]}</p>
      <span class="chip hl" style="align-self:flex-start;height:auto;min-height:24px;padding:3px 10px;white-space:normal;line-height:16px">{mi("star", 14, "#b7791f")}{S["f_hl"]}</span></div>
  </div>'''
    m_acts = (f'<a class="mbtn primary" href="{fn("M-Assignment",L)}">{S["f_draft_back"]}{ic("right",18,"#fff",2.4)}</a><p class="cap" style="text-align:center;margin-top:-8px">{S["f_draft_note"]}</p>' if draft
              else f'<a class="mbtn primary" href="{fn("M-Assignment",L)}">{S["f_resubmit"]}{ic("right",18,"#fff",2.4)}</a><p class="cap" style="text-align:center;margin-top:-8px">{S["f_resub_due"]}</p><button class="mbtn neutral">{ic("download",18)}{S["f_save"]}</button>')
    body = mheader(S, screen, S["lo_fb7_name"], back_href=fn("M-Assignment" if draft else "M-Main",L)) + f'''
<div class="mbody">
  <div class="mcard" style="gap:6px">
    <h2 class="mh" style="font-size:16px;line-height:24px">{S["a_h"]}</h2>
    <p class="cap">{S["f_draft_meta"] if draft else S["f_meta"]}</p>
    {m_chip}
  </div>
  {m_tnote}
  <div class="mcard" style="gap:8px">
    <span class="badge sum">{S["f_sum"]}</span>
    <p class="fbody" style="font-size:14px;line-height:1.8">{S["f_sum_body"]}</p>
  </div>
  {coverage_strip(S, S["cards"]).replace('class="fb-card"', 'class="mcard"').replace('class="cov"', 'class="cov" style="grid-template-columns:1fr"')}
  <div class="mcard" style="gap:10px">
    <p class="sub1" style="font-size:14px">{S["m_fb_doc_h"]}</p>
    <p class="cap">{S["m_fb_points"]}</p>
    <div class="pts">{pts}</div>
    <div class="divider"></div>
    <h3 style="font-size:15px;line-height:22px;font-weight:700;margin:0;text-align:center">{S["f_raw_title"]}</h3>
    <p class="cap" style="text-align:center;margin-bottom:8px">{S["f_raw_meta"]}</p>
    {raw_html}
  </div>
  {m_acts}
  <div style="height:32px"></div>
</div>
<sc-if value="{{{{open}}}}" hint-placeholder-val="{{{{false}}}}">
  <button class="scrim" onClick="{{{{close}}}}" aria-label="{S["m_close"]}"></button>
  <div class="sheet">
    <span class="grab"></span>
    <button class="sx" onClick="{{{{close}}}}" aria-label="{S["m_close"]}">{ic("x",18)}</button>
    {sheets}
    <div class="sheet-nav">
      <button class="snb" onClick="{{{{prev}}}}">{ic("left",16)}{S["m_prev"]}</button>
      <span class="cap">{{{{pos}}}} / 3</span>
      <button class="snb" onClick="{{{{next}}}}">{S["m_next_pt"]}{ic("right",16)}</button>
    </div>
  </div>
</sc-if>'''
    logic = f"""state = {{ sheet: {init} }};
  componentDidUpdate(prevProps, prevState) {{
    const s = this.state.sheet;
    if (!s || prevState.sheet === s) return;
    const el = document.getElementById("mark-" + s);
    if (el && el.scrollIntoView) el.scrollIntoView({{ block: "center", behavior: "smooth" }});
  }}
  renderVals() {{
    const s = this.state.sheet;
    const go = (n) => () => this.setState({{ sheet: n }});
    return {{
      open: s > 0, s1: s === 1, s2: s === 2, s3: s === 3, pos: String(s),
      h1: s === 1 ? "hit" : "", h2: s === 2 ? "hit" : "", h3: s === 3 ? "hit" : "",
      jm1: go(1), jm2: go(2), jm3: go(3),
      close: go(0), prev: go(s > 1 ? s - 1 : 3), next: go(s < 3 ? s + 1 : 1),
    }};
  }}"""
    return mpage(S, screen, S["m_titles"]["fb"] + (" (draft)" if draft else ""), body, logic=logic)

MBUILDERS = {"M-Main": m_main, "M-Assignment": m_assignment, "M-Crop": m_crop, "M-Pages": m_pages, "M-Read": m_read,
             "M-Pending": m_pending, "M-Feedback": lambda S, L: m_feedback(S, L, 0), "M-Draft": lambda S, L: m_feedback(S, L, 0, draft=True)}

# ======================= TEACHER / BACK OFFICE (1440 x 900) =======================
# Layout, labels and components follow the production Back Office (school-portal-admin,
# syllabus squad): the manabieV5 theme tokens, the Book detail accordion tree, and
# DialogCreateLearningMaterial, whose fields are chosen per LO type. AI Feedback is one
# more LO type in that dialog; its settings are the new part. The nav follows the live
# LMS 2.0 tenant the PM screenshotted, which carries more squads than the syllabus one.

# MUI filled icon paths (24 viewBox), as the Back Office renders them.
MI = {
    "dashboard": "M3 13h8V3H3v10zm0 8h8v-6H3v6zm10 0h8V11h-8v10zm0-18v6h8V3h-8z",
    "search": "M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z",
    "aiTutor": "M17 1.01 7 1c-1.1 0-2 .9-2 2v18c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V3c0-1.1-.9-1.99-2-1.99zM17 19H7V5h10v14zm-5-2.5 1.09-2.41L15.5 13l-2.41-1.09L12 9.5l-1.09 2.41L8.5 13l2.41 1.09L12 16.5z",
    "library": "M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-1 9H9V9h10v2zm-4 4H9v-2h6v2zm4-8H9V5h10v2z",
    "reader": "M13 12h7v1.5h-7zm0-2.5h7V11h-7zm0 5h7V16h-7zM21 4H3c-1.1 0-2 .9-2 2v13c0 1.1.9 2 2 2h18c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 15h-9V6h9v13z",
    "people": "M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z",
    "video": "M21 3H3c-1.11 0-2 .89-2 2v12c0 1.1.89 2 2 2h5v2h8v-2h5c1.1 0 1.99-.9 1.99-2L23 5c0-1.11-.9-2-2-2zm0 14H3V5h18v12zm-5-6-7 4V7z",
    "event": "M17 12h-5v5h5v-5zM16 1v2H8V1H6v2H5c-1.11 0-1.99.9-1.99 2L3 19c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2h-1V1h-2zm3 18H5V8h14v11z",
    "bell": "M12 22c1.1 0 2-.9 2-2h-4c0 1.1.89 2 2 2zm6-6v-5c0-3.07-1.64-5.64-4.5-6.32V4c0-.83-.67-1.5-1.5-1.5s-1.5.67-1.5 1.5v.68C7.63 5.36 6 7.92 6 11v5l-2 2v1h16v-1l-2-2z",
    "person": "M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z",
    "more": "M12 8c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2zm0 2c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm0 6c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2z",
    "add": "M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z",
    "up": "M4 12l1.41 1.41L11 7.83V20h2V7.83l5.58 5.59L20 12l-8-8-8 8z",
    "down": "M20 12l-1.41-1.41L13 16.17V4h-2v12.17l-5.58-5.59L4 12l8 8 8-8z",
    "expandMore": "M16.59 8.59 12 13.17 7.41 8.59 6 10l6 6 6-6-1.41-1.41z",
    "expandLess": "M12 8l-6 6 1.41 1.41L12 10.83l4.59 4.58L18 14z",
    "collapseL": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm4-9h-6V8l-4 4 4 4v-3h6v-2z",
    "close": "M19 6.41 17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z",
    "lo": "M12 3 1 9l11 6 9-4.91V17h2V9L12 3z",
    "link": "M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z",
    "flash": "M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 14H4V6h16v12zM6 10h2v2H6zm0 4h8v2H6zm10-4h2v2h-2zm-6 0h4v2h-4z",
    "mic": "M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3zm5-3c0 2.76-2.24 5-5 5s-5-2.24-5-5H5c0 3.53 2.61 6.43 6 6.92V21h2v-3.08c3.39-.49 6-3.39 6-6.92h-2z",
    "checks": "M20 2H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-8.09 12L7.5 9.59 8.91 8.18l3 3 5.59-5.59L18.91 7 11.91 14zM4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6z",
    "shuffle": "M10.59 9.17 5.41 4 4 5.41l5.17 5.17 1.42-1.41zM14.5 4l2.04 2.04L4 18.59 5.41 20 17.96 7.46 20 9.5V4h-5.5zm.33 9.41-1.41 1.41 3.13 3.13L14.5 20H20v-5.5l-2.04 2.04-3.13-3.13z",
    "spark": "M19 9l1.25-2.75L23 5l-2.75-1.25L19 1l-1.25 2.75L15 5l2.75 1.25L19 9zm-7.5.5L9 4 6.5 9.5 1 12l5.5 2.5L9 20l2.5-5.5L17 12l-5.5-2.5zM19 15l-1.25 2.75L15 19l2.75 1.25L19 23l1.25-2.75L23 19l-2.75-1.25L19 15z",
    # the AI Feedback type: MUI RateReview, distinct from the AI Tutor sparkle
    "rateReview": "M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 14v-2.47l6.88-6.88c.2-.2.51-.2.71 0l1.77 1.77c.2.2.2.51 0 .71L8.47 14H6zm12 0h-7.5l2-2H18v2z",
    "lock": "M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zM9 6c0-1.66 1.34-3 3-3s3 1.34 3 3v2H9V6zm9 14H6V10h12v10z",
    "info": "M11 7h2v2h-2zm0 4h2v6h-2zm1-9C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.58-8 8-8 8 3.59 8 8-3.59 8-8 8z",
    "warning": "M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z",
    "calendar": "M20 3h-1V1h-2v2H7V1H5v2H4c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 18H4V8h16v13z",
    "cloudUp": "M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z",
    "eye": "M12 4.5C7 4.5 2.73 7.61 1 12c1.73 4.39 6 7.5 11 7.5s9.27-3.11 11-7.5c-1.73-4.39-6-7.5-11-7.5zM12 17c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5zm0-8c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z",
    "eyeOff": "M12 7c2.76 0 5 2.24 5 5 0 .65-.13 1.26-.36 1.83l2.92 2.92c1.51-1.26 2.7-2.89 3.43-4.75-1.73-4.39-6-7.5-11-7.5-1.4 0-2.74.25-3.98.7l2.16 2.16C10.74 7.13 11.35 7 12 7zM2 4.27l2.28 2.28.46.46C3.08 8.3 1.78 10.02 1 12c1.73 4.39 6 7.5 11 7.5 1.55 0 3.03-.3 4.38-.84l.42.42L19.73 22 21 20.73 3.27 3 2 4.27zM7.53 9.8l1.55 1.55c-.05.21-.08.43-.08.65 0 1.66 1.34 3 3 3 .22 0 .44-.03.65-.08l1.55 1.55c-.67.33-1.41.53-2.2.53-2.76 0-5-2.24-5-5 0-.79.2-1.53.53-2.2zm4.31-.78 3.15 3.15.02-.16c0-1.66-1.34-3-3-3l-.17.01z",
    "check": "M9 16.17 4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z",
    "checkCircle": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z",
    "schedule": "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z",
    "description": "M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z",
    "back": "M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z",
    "autorenew": "M12 6v3l4-4-4-4v3c-4.42 0-8 3.58-8 8 0 1.57.46 3.03 1.24 4.26L6.7 14.8c-.45-.83-.7-1.79-.7-2.8 0-3.31 2.69-6 6-6zm6.76 1.74L17.3 9.2c.44.84.7 1.79.7 2.8 0 3.31-2.69 6-6 6v-3l-4 4 4 4v-3c4.42 0 8-3.58 8-8 0-1.57-.46-3.03-1.24-4.26z",
    "edit": "M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25zM20.71 7.04c.39-.39.39-1.02 0-1.41l-2.34-2.34c-.39-.39-1.02-.39-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z",
    "del": "M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z",
    "send": "M2.01 21 23 12 2.01 3 2 10l15 2-15 2z",
    "assignment": "M19 3h-4.18C14.4 1.84 13.3 1 12 1c-1.3 0-2.4.84-2.82 2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 0c.55 0 1 .45 1 1s-.45 1-1 1-1-.45-1-1 .45-1 1-1zm-2 14-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z",
    "globe": "M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zm6.93 6h-2.95c-.32-1.25-.78-2.45-1.38-3.56 1.84.63 3.37 1.91 4.33 3.56zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14C4.1 13.36 4 12.69 4 12s.1-1.36.26-2h3.38c-.08.66-.14 1.32-.14 2s.06 1.34.14 2H4.26zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56-1.84-.63-3.37-1.9-4.33-3.56zm2.95-8H5.08c.96-1.66 2.49-2.93 4.33-3.56C8.81 5.55 8.35 6.75 8.03 8zM12 19.96c-.83-1.2-1.48-2.53-1.91-3.96h3.82c-.43 1.43-1.08 2.76-1.91 3.96zM14.34 14H9.66c-.09-.66-.16-1.32-.16-2s.07-1.35.16-2h4.68c.09.65.16 1.32.16 2s-.07 1.34-.16 2zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95c-.96 1.65-2.49 2.93-4.33 3.56zM16.36 14c.08-.66.14-1.32.14-2s-.06-1.34-.14-2h3.38c.16.64.26 1.31.26 2s-.1 1.36-.26 2h-3.38z",
    "filter": "M10 18h4v-2h-4v2zM3 6v2h18V6H3zm3 7h12v-2H6v2z",
    "history": "M13 3a9 9 0 0 0-9 9H1l3.89 3.89.07.14L9 12H6c0-3.87 3.13-7 7-7s7 3.13 7 7-3.13 7-7 7c-1.93 0-3.68-.79-4.94-2.06l-1.42 1.42A8.954 8.954 0 0 0 13 21a9 9 0 0 0 0-18zm-1 5v5l4.28 2.54.72-1.21-3.5-2.08V8H12z",
    "personAdd": "M15 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm-9-2V7H4v3H1v2h3v3h2v-3h3v-2H6zm9 4c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z",
    "star": "M12 17.27 18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z",
    "fileDownload": "M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z",
    # the AI Tutor class page's Share Access: MUI Share on the row, QrCode2 in the dialog, ContentCopy on the code
    "share": "M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92 1.61 0 2.92-1.31 2.92-2.92s-1.31-2.92-2.92-2.92z",
    "qrCode": "M15 21h-2v-2h2v2zm-2-7h-2v5h2v-5zm8-2h-2v4h2v-4zm-2-2h-2v2h2v-2zM7 12H5v2h2v-2zm-2-2H3v2h2v-2zm7-5h2V3h-2v2zm-7.5-.5v3h3v-3h-3zM9 9H3V3h6v6zm-4.5 7.5v3h3v-3h-3zM9 21H3v-6h6v6zm7.5-16.5v3h3v-3h-3zM21 9h-6V3h6v6zm-2 10v-3h-4v2h2v3h4v-2h-2zm-2-7h-4v2h4v-2zm-4-2H7v2h2v2h2v-2h2v-2zm1-1V7h-2V5h-2v4h4zM6.75 5.25h-1.5v1.5h1.5v-1.5zm0 12h-1.5v1.5h1.5v-1.5zm12-12h-1.5v1.5h1.5v-1.5z",
    "contentCopy": "M16 1H4c-1.1 0-2 .9-2 2v14h2V3h12V1zm3 4H8c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h11c1.1 0 2-.9 2-2V7c0-1.1-.9-2-2-2zm0 16H8V7h11v14z",
    "camera": "M12 15.2a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4zM9 2 7.17 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2h-3.17L15 2H9zm3 15c-2.76 0-5-2.24-5-5s2.24-5 5-5 5 2.24 5 5-2.24 5-5 5z",
    "chevron": "M10 6 8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z",
    "starOff": "M22 9.24l-7.19-.62L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21 12 17.27 18.18 21l-1.63-7.03L22 9.24zM12 15.4l-3.76 2.27 1-4.28-3.32-2.88 4.38-.38L12 6.1l1.71 4.04 4.38.38-3.32 2.88 1 4.28L12 15.4z",
}
def mi(name, size=24, color="currentColor"):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="{color}" aria-hidden="true" '
            f'style="flex-shrink:0;display:block"><path d="{MI[name]}"/></svg>')

# manabieV5 tokens: src/styles/themes/variants/manabieV5.ts
TCSS = """
.troot{width:1440px;height:900px;display:flex;overflow:hidden;background:#fff;color:#212121;position:relative;
  font-family:Roboto,'Noto Sans JP',-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:14px;line-height:1.43;letter-spacing:.15px}
.troot a{color:#2196F3;text-decoration:none}
/* drawer */
.tnav{width:260px;flex:0 0 260px;background:#FAFAFA;border-right:1px solid #E0E0E0;display:flex;flex-direction:column;min-height:0}
.torg{height:64px;flex:0 0 64px;display:flex;align-items:center;justify-content:space-between;padding:0 8px 0 16px;gap:8px}
.torg .id{display:flex;align-items:center;gap:12px;min-width:0}
.torg .mark{width:32px;height:32px;border-radius:8px;background:#2196F3;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:16px;flex:0 0 32px}
.torg .name{font-weight:600;font-size:18px;color:rgba(0,0,0,.87);white-space:nowrap}
.ticon{width:36px;height:36px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:rgba(0,0,0,.54);flex:0 0 auto;background:transparent;border:0;padding:0;cursor:pointer}
.ticon.sm{width:30px;height:30px}
.ticon.primary{color:#2196F3}
.ticon.dis{color:#BDBDBD}
.tmenu-b{flex:1 1 auto;overflow:auto;padding-bottom:8px;min-height:0}
.tn{display:flex;align-items:center;min-height:48px;padding:4px 0;color:#424242;position:relative}
.tn .mi{width:60px;flex:0 0 60px;display:flex;align-items:center;justify-content:center;color:#9E9E9E}
.tn .lb{font-size:14px;line-height:1.43;padding-right:28px}
.tn .caret{position:absolute;right:16px;color:rgba(0,0,0,.54)}
.tn.child{min-height:36px}
.tn.child .mi::before{content:"";width:6px;height:6px;border-radius:50%;background:#9E9E9E}
.tn.on{background:#1976D21F}
.tn.on .lb,.tn.branch .lb{color:rgba(0,0,0,.87)}
.tn.on .mi,.tn.branch .mi{color:#0B79D0}
.tn.on.child .mi::before{background:#0B79D0}
.tuser{flex:0 0 auto;border-top:1px solid #E0E0E0;padding:10px 16px;display:flex;align-items:center;gap:10px}
.tuser .tav{width:32px;height:32px;border-radius:50%;background:#E3F2FD;color:#0B79D0;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:500;flex:0 0 32px}
/* prototype-only pills: the role switch sits in the drawer, in flow, so it covers nothing */
.troot .dev{position:static;flex:0 0 auto;margin:0 10px 10px;display:flex;justify-content:center;flex-wrap:wrap;gap:2px;box-shadow:none}
.troot .dev-i{height:24px;padding:0 8px;font-size:11px;gap:4px}
.troot .seg{flex:0 0 auto;border-color:#E0E0E0;font-family:inherit}
.troot .seg-i{color:#757575;font-weight:500}
.troot .seg-i.on{background:#EDF7FE;color:#0B79D0}
/* main */
.tmain{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;overflow:hidden;background:#fff;position:relative}
.tmain>.tscroll{flex:1 1 auto;overflow:auto;padding:24px 32px 28px}
.tcrumbs{display:flex;align-items:center;gap:8px;font-size:14px;color:#757575;margin-bottom:8px;flex-wrap:wrap}
.tcrumbs .sep{color:#BDBDBD}
.tcrumbs a{color:#757575}
.tphead{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;margin-bottom:24px}
.tphead h1{font-size:24px;font-weight:500;line-height:1.334;letter-spacing:0;margin:0;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.tphead .acts{display:flex;align-items:center;gap:8px;flex:0 0 auto}
.tright{display:flex;align-items:center;gap:12px;flex:0 0 auto}
.testing{display:inline-flex;align-items:center;height:22px;padding:0 10px;border-radius:11px;border:1px solid #F44336;color:#E31B0C;font-size:11px;font-weight:700;letter-spacing:.06em}
/* buttons (MUI) */
.tbtn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:36px;padding:0 16px;border-radius:4px;border:1px solid transparent;
  background:transparent;font-size:14px;font-weight:500;letter-spacing:.4px;white-space:nowrap;color:#2196F3;cursor:pointer;font-family:inherit}
.tbtn.contained{background:#2196F3;color:#fff;box-shadow:0 3px 1px -2px rgba(0,0,0,.2),0 2px 2px rgba(0,0,0,.14),0 1px 5px rgba(0,0,0,.12)}
.tbtn.outlined{border-color:rgba(33,150,243,.5)}
.tbtn.neutral{color:#757575;border-color:#E0E0E0}
.tbtn.sm{height:30px;padding:0 10px;font-size:13px}
.tbtn.dis{color:#BDBDBD;background:#EEEEEE;box-shadow:none;cursor:default}
.tbtn.danger{color:#E31B0C}
/* chips */
.tchip{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:12px;font-size:12px;line-height:1;border:1px solid #E0E0E0;color:#212121;background:#fff;white-space:nowrap}
.tchip.filled{border-color:transparent;background:#EEEEEE}
.tchip.published{background:rgba(76,175,80,.14);border-color:transparent;color:#3B873E}
.tchip.unpublished{background:#EEEEEE;border-color:transparent;color:#616161}
.tchip.wait{background:rgba(255,152,0,.16);border-color:transparent;color:#C77700}
.tchip.type{background:#E3F2FD;border-color:transparent;color:#0B79D0}
.tchip.new{background:#FFF4E5;border-color:transparent;color:#663C00;font-weight:700;height:18px;padding:0 6px;font-size:10px}
.tchip.red{background:#FEEBEE;border-color:transparent;color:#C62828}
/* accordion tree (BookDetail) */
.acc{border:1px solid rgba(0,0,0,.12);margin-bottom:10px;background:#fff}
.acc.open{border-left:4px solid #2196F3}
.acc-sum{display:flex;align-items:center;gap:8px;padding:10px 16px;background:#fff}
.acc.open>.acc-sum{background:#F5F5F5}
.acc-sum .title{flex:1 1 auto;font-size:14px;font-weight:500;color:#212121;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.acc-sum .tools{display:flex;align-items:center;gap:2px;flex:0 0 auto}
.acc-body{padding:8px 0 12px}
.acc.tp{margin:8px 16px 8px 32px}
.acc.tp.open{border-left:4px solid #64B6F7}
.acc.tp>.acc-sum{padding:8px 16px}
.lm-list{list-style:none;margin:0;padding:0 0 0 32px}
.lm{display:flex;align-items:center;gap:10px;padding:8px 16px 8px 8px;border-radius:4px}
.lm .nm{color:#2196F3;font-size:14px;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lm-type{width:24px;height:24px;border-radius:4px;display:flex;align-items:center;justify-content:center;flex:0 0 auto;background:#E3F2FD;color:#0B79D0}
.lm .spc{flex:1 1 auto}
.lm.just-created{background:#EDF7FE;box-shadow:inset 3px 0 0 #2196F3}
tr.just-created td{background:#EDF7FE}
/* full-screen dialog (MDialogCustom fullScreen) */
.tfull{position:absolute;inset:0;z-index:85;background:#F5F5F5;display:flex;flex-direction:column}
.tfull-head{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 24px;background:#fff;border-bottom:1px solid #E0E0E0;flex:0 0 auto}
.tfull-head h2{margin:0;font-size:20px;font-weight:500}
.tfull-body{flex:1 1 auto;overflow:auto;padding:24px;display:flex;justify-content:center;align-items:flex-start;min-height:0}
.tfull-foot{display:flex;justify-content:flex-end;gap:8px;padding:12px 24px;background:#fff;border-top:1px solid #E0E0E0;flex:0 0 auto}
.tform{background:#fff;border-radius:4px;width:100%;max-width:760px;padding:24px 32px 32px;display:flex;flex-direction:column;gap:28px;
  box-shadow:0 1px 3px rgba(0,0,0,.12),0 1px 2px rgba(0,0,0,.24)}
/* dialog */
.tscrim{position:absolute;inset:0;background:rgba(0,0,0,.5);z-index:80;display:flex;align-items:center;justify-content:center;padding:12px}
.dlg{background:#fff;border-radius:4px;width:100%;max-width:900px;max-height:calc(100% - 24px);display:flex;flex-direction:column;
  box-shadow:0 11px 15px -7px rgba(0,0,0,.2),0 24px 38px 3px rgba(0,0,0,.14),0 9px 46px 8px rgba(0,0,0,.12)}
.dlg-head{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 24px;border-bottom:1px solid #E0E0E0}
.dlg-head h2{margin:0;font-size:20px;font-weight:500}
.dlg-body{padding:20px 24px 16px;overflow:auto;display:flex;flex-direction:column;gap:16px;min-height:0}
.dlg-foot{display:flex;justify-content:flex-end;gap:8px;padding:8px 24px;border-top:1px solid #E0E0E0}
.sec-head{font-size:16px;font-weight:500;margin:0 0 14px}
.lm-section+.lm-section{padding-top:16px;border-top:1px solid #E0E0E0}
.lm-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px 48px}
.lm-grid .span2{grid-column:1 / -1}
/* MUI outlined field */
.field{position:relative;display:block}
.field>.lbl{position:absolute;left:9px;top:-8px;padding:0 5px;background:#fff;font-size:12px;color:#757575;pointer-events:none;z-index:1;line-height:16px}
.field>.lbl .req{color:#F44336}
.field .in{width:100%;height:40px;padding:0 14px;border-radius:4px;border:1px solid #BDBDBD;background:#fff;font-size:14px;color:#212121;display:flex;align-items:center;gap:8px}
.field .in.ph{color:#9E9E9E}
.field .in.area{height:auto;min-height:60px;padding:10px 14px;align-items:flex-start;line-height:1.5;display:block}
.field .in .gr{margin-left:auto;color:rgba(0,0,0,.54);flex:0 0 auto}
.field.focus .in{border-color:#2196F3;box-shadow:inset 0 0 0 1px #2196F3}
.helper{font-size:12px;color:#757575;margin-top:4px;display:block;line-height:1.5}
.tinput{height:40px;padding:0 14px;border:1px solid #BDBDBD;border-radius:4px;font:inherit;font-size:14px;color:#212121;flex:1 1 auto;min-width:0;background:#fff}
.tinput:focus{outline:0;border-color:#2196F3;box-shadow:inset 0 0 0 1px #2196F3}
.tinput::placeholder{color:#9E9E9E}
/* settings list */
.settings-list{display:flex;flex-direction:column}
.settings-list>.setting+.setting{margin-top:12px;padding-top:12px;border-top:1px dashed #E0E0E0}
.setting{display:flex;flex-direction:column;gap:6px}
.setting .hint{font-size:12px;line-height:1.5;color:#757575;margin:0}
.setting .eyebrow{font-size:12px;color:#757575}
.setting-label{font-size:14px;color:#212121}
/* MUI switch */
.switch{display:inline-flex;align-items:center;gap:12px;font-size:14px;cursor:pointer;background:none;border:0;padding:4px 0;color:#212121;font-family:inherit;text-align:left}
.switch .track{position:relative;width:34px;height:14px;border-radius:7px;background:rgba(0,0,0,.38);flex:0 0 auto;margin:0 3px}
.switch .track::after{content:"";position:absolute;left:-3px;top:-3px;width:20px;height:20px;border-radius:50%;background:#fafafa;
  box-shadow:0 2px 1px -1px rgba(0,0,0,.2),0 1px 1px rgba(0,0,0,.14),0 1px 3px rgba(0,0,0,.12)}
.switch.on .track{background:#64B6F7}
.switch.on .track::after{transform:translateX(17px);background:#2196F3}
/* MUI checkbox */
.check{display:flex;align-items:center;gap:10px;font-size:14px;cursor:pointer;background:none;border:0;padding:3px 0;color:#212121;font-family:inherit;text-align:left}
.check .cbx{width:18px;height:18px;border:2px solid #9E9E9E;border-radius:2px;background:#fff;flex:0 0 auto;display:flex;align-items:center;justify-content:center;color:#fff}
.check .cbx svg{display:none}
.check.on .cbx{background:#2196F3;border-color:#2196F3}
.check.on .cbx svg{display:block}
/* alert */
.alert{display:flex;gap:12px;padding:10px 16px;border-radius:4px;font-size:14px;align-items:flex-start;line-height:1.45}
.alert.info{background:#EDF7FE;color:#0d3c61}
.alert.warn{background:#FFF4E5;color:#663C00}
.alert svg{flex:0 0 auto;margin-top:1px}
/* select menu (MUI Menu paper) */
.tpop{position:absolute;z-index:90;background:#fff;border-radius:4px;padding:8px 0;min-width:320px;
  box-shadow:0 5px 5px -3px rgba(0,0,0,.2),0 8px 10px 1px rgba(0,0,0,.14),0 3px 14px 2px rgba(0,0,0,.12)}
.tpop .it{display:flex;align-items:center;gap:10px;padding:8px 16px;font-size:14px;color:#212121;min-height:36px;background:none;border:0;width:100%;box-sizing:border-box;text-align:left;font-family:inherit;text-decoration:none;cursor:pointer;white-space:nowrap}
.tpop .it:hover{background:#F5F5F5}
.rev-pager{display:flex;align-items:center;gap:6px}
.rev-pager .rp-mid{flex:1 1 auto;display:flex;flex-direction:column;align-items:center;gap:1px;min-width:0;text-align:center}
.rev-pager .rp-pos{font-size:13px;font-weight:500}
.rev-pager .rp-ctx{font-size:11px;color:#9E9E9E}
.rev-pager a.ticon{color:#616161;text-decoration:none}
.tpop.fpanel{left:0;top:44px;width:360px;padding:16px;display:flex;flex-direction:column;gap:14px;text-align:left;font-weight:400}
.tpop.fpanel h4{margin:0;font-size:15px;font-weight:500}
.tpop.fpanel .ffoot{display:flex;justify-content:flex-end;gap:8px;margin-top:4px;padding-top:12px;border-top:1px solid #E0E0E0}
.tbtn.neutral.on{background:#1976D21F;border-color:#1976D2;color:#0B79D0}
.tpop .it.sel{background:#1976D21F}
/* snackbar */
.snack{position:absolute;left:24px;bottom:24px;z-index:120;background:#2E7D32;color:#fff;border-radius:4px;padding:12px 16px;font-size:14px;
  box-shadow:0 5px 5px -3px rgba(0,0,0,.2),0 8px 10px 1px rgba(0,0,0,.14),0 3px 14px 2px rgba(0,0,0,.12);display:flex;gap:12px;align-items:center;max-width:480px}
/* tabs */
.tabs{display:flex;border-bottom:1px solid #E0E0E0;margin-bottom:24px}
.tab{position:relative;padding:12px 16px;font-size:14px;font-weight:500;letter-spacing:.4px;color:#757575;white-space:nowrap;background:none;border:0;font-family:inherit;cursor:pointer;line-height:1.43}
.tab.on{color:#2196F3}
.tab.on::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:#2196F3}
/* paper, tables, kv */
.tpaper{background:#fff;border:1px solid #E0E0E0;border-radius:4px}
.tpaper .ph{padding:16px 20px;border-bottom:1px solid #E0E0E0;display:flex;align-items:center;justify-content:space-between;gap:12px}
.tpaper .ph h3{margin:0;font-size:16px;font-weight:500}
.tpaper .pb{padding:20px}
table.m{width:100%;border-collapse:collapse;font-size:14px}
table.m thead th{position:relative;text-align:left;font-weight:500;color:#212121;padding:12px 16px;border-bottom:1px solid #E0E0E0;white-space:nowrap;background:#fff}
table.m thead th:not(:last-child)::after{content:"";position:absolute;width:2px;height:14px;right:0;top:50%;transform:translateY(-50%);background:#E0E0E0}
table.m tbody td{padding:12px 16px;border-bottom:1px solid #E0E0E0;vertical-align:middle;background:#fff}
table.m tbody tr:last-child td{border-bottom:0}
.name-cell{display:flex;align-items:center;gap:10px}
.avatar{width:32px;height:32px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:#E3F2FD;color:#0B79D0;font-size:12px;font-weight:500;flex:0 0 auto}
.pagination{display:flex;align-items:center;justify-content:flex-end;gap:24px;padding:8px 16px;border-top:1px solid #E0E0E0;font-size:13px;color:#757575}
.tkv{display:grid;grid-template-columns:200px 1fr;gap:14px 24px;max-width:760px;margin:0}
.tkv dt{color:#757575;font-size:14px;margin:0}
.tkv dd{margin:0;font-size:14px}
/* analysis cards (AI Tutor assignment detail) */
.analysis{border:1px solid #E0E0E0;border-radius:8px;background:#FAFAFA;padding:16px 20px}
.analysis h4{margin:0 0 12px;font-size:20px;font-weight:700}
.analysis .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.metric{background:#fff;border:1px solid #E0E0E0;border-radius:8px;padding:16px}
.metric.hot{border-color:#FF9800;background:#FFFBF2}
.metric .m-top{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:12px}
.metric .m-lbl{display:flex;align-items:center;gap:6px;font-size:16px;font-weight:700}
.metric .m-lbl svg{color:rgba(0,0,0,.54)}
.metric .m-val{background:#424242;color:#fff;border-radius:4px;min-width:32px;text-align:center;padding:2px 8px;font-size:12px;font-variant-numeric:tabular-nums}
.metric .m-desc{font-size:14px;color:#212121;margin:0 0 12px}
/* material page bits */
.tdrop{border:1px dashed #90CAF9;border-radius:4px;background:#EDF7FE;padding:18px 20px;display:flex;align-items:center;justify-content:center;gap:10px;color:#0B79D0;font-weight:500;font-size:14px}
.tfile{display:inline-flex;align-items:center;gap:10px;border:1px solid #E0E0E0;border-radius:4px;padding:8px 12px 8px 10px;font-size:14px;background:#fff}
.tfile .fi{width:28px;height:28px;border-radius:4px;display:flex;align-items:center;justify-content:center;flex:0 0 28px}
.titem{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #E0E0E0;font-size:14px}
.titem:last-child{border-bottom:0}
.titem .no{width:24px;height:24px;border-radius:50%;background:#E3F2FD;color:#0B79D0;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;flex:0 0 24px}
.titem .key{font-size:11px;color:#ED6C02;background:#FFF4E5;border-radius:4px;padding:1px 6px;display:inline-flex;align-items:center;gap:3px;font-weight:600}
.lvl{display:flex;flex-direction:column;gap:6px;margin-top:4px}.lvl button{display:flex;align-items:flex-start;gap:10px;text-align:left;border:1px solid #E0E0E0;border-radius:4px;background:#fff;padding:8px 12px;font:inherit;cursor:pointer;color:#212121}
.lvl button.on{border-color:#2196F3;background:#F5FAFF}.lvl button.dis{color:#9E9E9E;cursor:default}.lvl .ln{width:22px;height:22px;border-radius:50%;background:#EEEEEE;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;flex:0 0 22px}
.lvl button.on .ln{background:#2196F3;color:#fff}.lvl small{display:block;color:#757575;font-size:12px;margin-top:2px}
.titem .src{margin-left:auto;font-size:12px;color:#616161;background:#F5F5F5;border-radius:4px;padding:2px 8px;white-space:nowrap}
.trubric{font-family:Georgia,"Times New Roman","Noto Serif JP",serif;border:1px solid #E0E0E0;border-radius:4px;padding:16px 22px 14px;background:#FAFAFA;font-size:14px;line-height:1.6;color:#212121}
.trubric h5{margin:0 0 8px;font-size:15px;font-weight:700;display:flex;align-items:center;justify-content:space-between;gap:12px}
.trubric ol{margin:0;padding-left:22px}.trubric li{margin-bottom:4px}.trubric li b{font-weight:700}
/* review two-pane */
.tpanes{display:flex;gap:16px;flex:1 1 auto;min-height:0}
.tpane{flex:1 1 0;border:1px solid #E0E0E0;border-radius:4px;display:flex;flex-direction:column;min-height:0;overflow:hidden;background:#fff}
.tpane .thd{padding:11px 16px;border-bottom:1px solid #E0E0E0;display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:14px;font-weight:500;background:#FAFAFA}
.tpane .tbd{padding:16px 18px;overflow:auto;flex:1 1 auto}
.traw{font-size:14px;line-height:2;margin:0 0 14px}
.tdraft{border:1px solid #E0E0E0;border-radius:4px;padding:14px;display:flex;flex-direction:column;gap:9px;margin-bottom:12px}
.tdraft.edited{border-color:#2196F3;background:#EDF7FE}
.tdq{margin:0;padding:2px 0 2px 10px;border-left:3px solid #E0E0E0;font-size:13px;line-height:20px;color:#616161}
.tdb{margin:0;font-size:14px;line-height:1.8;white-space:pre-wrap}
.tdacts{display:flex;align-items:center;gap:4px;margin-top:2px}
.tbar{flex:0 0 auto;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 32px 16px;border-top:1px solid #E0E0E0;background:#fff}
.tbody-flex{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;padding:24px 32px 16px;overflow:hidden}
/* Submission Grading (To Review): status tones, filter bar, segments, wide table, grading layout */
.tchip.st-default{background:#EEEEEE;border-color:transparent;color:#424242}
.tchip.st-warning{background:rgba(255,152,0,.16);border-color:transparent;color:#C77700}
.tchip.st-secondary{background:#FBDCE7;border-color:transparent;color:#C2185B}
.tchip.st-success{background:rgba(76,175,80,.16);border-color:transparent;color:#3B873E}
.tchip.st-error{background:#FEEBEE;border-color:transparent;color:#E31B0C}
.tchip .tx{width:16px;height:16px;border-radius:50%;background:rgba(0,0,0,.26);display:inline-flex;align-items:center;justify-content:center;margin-left:2px}
.tfilterbar{display:flex;align-items:center;gap:16px}
.tfilterbar .left{display:flex;align-items:center;gap:8px;flex:1 1 320px;min-width:0}
.tfilterbar .right{display:flex;align-items:center;gap:8px;flex:0 0 auto}
.tsearch{position:relative;flex:1 1 240px;max-width:600px;height:40px;border:1px solid #BDBDBD;border-radius:4px;background:#fff;display:flex;align-items:center;gap:10px;padding:0 14px 0 12px;color:#9E9E9E;font-size:14px}
.tapplied{display:flex;align-items:center;gap:8px;font-size:13px;color:#757575;white-space:nowrap}
.tseg{display:inline-flex;border:1px solid #BDBDBD;border-radius:4px;overflow:hidden;align-self:flex-start}
.tseg span{color:#757575;padding:0 16px;height:36px;display:inline-flex;align-items:center;font-size:13px;font-weight:500;white-space:nowrap}
.tseg span+span{border-left:1px solid #BDBDBD}
.tseg span.on,.tseg button.on{background:#1976D21F;color:#0B79D0}
.tseg button{color:#757575;padding:0 16px;height:36px;display:inline-flex;align-items:center;font-size:13px;font-weight:500;white-space:nowrap}.tseg button+button{border-left:1px solid #BDBDBD}
.tseg button{color:#757575;padding:0 16px;height:36px;display:inline-flex;align-items:center;font-size:13px;font-weight:500;white-space:nowrap;border:0;background:none;cursor:pointer;font-family:inherit}
.tseg button+button{border-left:1px solid #BDBDBD}
.tseg button.on{background:#1976D21F;color:#0B79D0}
.table-scroll{overflow-x:auto}
table.m thead th.idx,table.m tbody td.idx{width:56px;color:#757575;padding-right:0}
table.m thead th.idx::after{display:none}
table.m thead th.cb,table.m tbody td.cb{width:52px;padding-right:0}
table.m thead th.cb::after{display:none}
.cbx-th,.cbx-td{display:inline-block;width:18px;height:18px;border:2px solid #9E9E9E;border-radius:2px;background:#fff;vertical-align:middle}
.cell-link{color:#2196F3}.cell-muted{color:#757575}.num{font-variant-numeric:tabular-nums}.dd{color:#9E9E9E}
table.m tbody td{vertical-align:top;white-space:nowrap}
.grade-layout{display:grid;grid-template-columns:400px 1fr;gap:24px;align-items:start}
.info-panel{border:1px solid #E0E0E0;border-radius:4px;background:#fff;padding:20px;display:flex;flex-direction:column;gap:22px}
.info-sec h3{margin:0 0 12px;font-size:16px;font-weight:500}
.info-rows{display:grid;grid-template-columns:minmax(96px,auto) 1fr;gap:10px 16px;font-size:14px;align-items:baseline;margin:0}
.info-rows dt{color:#757575;margin:0}.info-rows dd{margin:0;overflow-wrap:anywhere}
.report{border:1px solid #E0E0E0;border-radius:4px;background:#fff;overflow:hidden}
.report-head{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 20px;border-bottom:1px solid #E0E0E0}
.q-item{padding:20px;border-bottom:1px solid #E0E0E0}.q-item:last-child{border-bottom:0}
.q-item.edited{background:#F7FBFF;box-shadow:inset 3px 0 0 #2196F3}
.q-top{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:10px}
.q-top .q-no{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#757575}
.q-top .q-title{font-weight:500;flex:1 1 200px;min-width:0}
.q-prompt{margin:0 0 12px;color:#212121;line-height:1.7;white-space:pre-wrap}
.q-answer{background:#FAFAFA;border:1px solid #E0E0E0;border-radius:4px;padding:12px 14px;margin-bottom:12px;line-height:1.7;font-size:14px}
.q-answer .who{display:block;font-size:12px;color:#757575;margin-bottom:6px}
/* Dashboard (GroupDashboard / StudentDashboard): filter row, overview cards, toggle group, progress, LO matrix, split */
.dash-filter{display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.dash-filter .fld{flex:1 1 220px;min-width:180px;max-width:360px}
.dash-filter .vr{width:1px;align-self:stretch;min-height:28px;background:#E0E0E0}
.chiplist{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:16px}
.ov-row{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.ov-card{display:flex;align-items:center;gap:14px;border:1px solid #E0E0E0;border-radius:8px;background:#fff;padding:12px 20px 12px 14px;width:fit-content;min-width:200px}
.ov-card .ic{width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 auto;background:#F5F5F5;color:#757575}
.ov-card .ic.blue{background:#EDF7FE;color:#2196F3}
.ov-card .ic.orange{background:#FFF4E5;color:#ED6C02}
.ov-card .ic.green{background:#E8F5E9;color:#4CAF50}
.ov-card .ic.red{background:#FEEBEE;color:#F44336}
.ov-card .lbl-sm{font-size:14px;color:#757575;display:block;white-space:nowrap}
.ov-card .val{font-size:24px;line-height:1.2;font-variant-numeric:tabular-nums;display:block}
.ov-card .val small{font-size:14px;color:#757575;margin-left:6px}
.ov-card .sub{font-size:12px;color:#757575;display:block;white-space:nowrap}
.ov-card.hot{border-color:#FF9800;background:#FFFBF2}
.toggle-group{display:inline-flex;border:1px solid rgba(33,150,243,.5);border-radius:4px;overflow:hidden;flex:0 0 auto}
.toggle-group>span,.toggle-group>a,.toggle-group>button{background:none;border:0;font-family:inherit;cursor:pointer;color:#2196F3;padding:0 14px;height:34px;display:inline-flex;align-items:center;font-size:14px;font-weight:500;white-space:nowrap;text-decoration:none}
.toggle-group>a:hover{background:#2196F30A}
.toggle-group>*+*{border-left:1px solid rgba(33,150,243,.5)}
.toggle-group span.on{background:#1976D21F;color:#0B79D0}
.toggle-group span.dis{color:#BDBDBD;background:#FAFAFA;cursor:default}
.toggle-group.dis{border-color:#E0E0E0}.toggle-group.dis>*+*{border-left-color:#E0E0E0}
/* Group Dashboard overview blocks */
.gd{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.gd .blk{border:1px solid #E0E0E0;border-radius:8px;background:#fff;padding:12px 14px;display:flex;flex-direction:column;gap:6px;min-width:0}
.gd .blk.s2{grid-column:span 2}.gd .blk.s3{grid-column:span 3}
.gd .blk.hot{border-color:#FF9800;background:#FFFBF2}
.gd .blk h4{margin:0;font-size:12px;font-weight:500;color:#757575;letter-spacing:.04em;display:flex;align-items:center;gap:6px}
.gd .brow{display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:13px;padding:4px 0;border-bottom:1px solid #F5F5F5}
.gd .brow:last-of-type{border-bottom:0}
.gd .brow .bl{display:flex;flex-direction:column;min-width:0;gap:1px}
.gd .brow .blo{color:#212121;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gd .brow .bwho{font-size:12px;color:#757575;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gd .brow .bn{font-size:20px;font-weight:500;font-variant-numeric:tabular-nums;white-space:nowrap;flex:0 0 auto}
.gd a.blrow{color:inherit;border-radius:4px;margin:0 -6px;padding:4px 6px}
.gd .bquotes{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.df-sec{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:500;color:#424242;margin-top:2px;padding-top:12px;border-top:1px solid #EEEEEE}
.df-range>.lbl{display:block;font-size:12px;color:#757575;margin-bottom:6px}
.df-2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tchip.ins{height:20px;padding:0 8px;font-size:11px;border-color:transparent;font-weight:500;flex:0 0 auto}
.tchip.ins-miss{background:#FFE6E3;color:#C62828}.tchip.ins-good{background:rgba(76,175,80,.14);color:#2E7D32}
.tchip.ins-pick{background:#FFF3CC;color:#7A5A00}.tchip.ins-pace{background:#E3F2FD;color:#0B79D0}
.ins-row{display:flex;align-items:flex-start;gap:8px;font-size:13px;line-height:1.5;color:#424242;padding:4px 0}
.ins-row .tchip{margin-top:1px}
.tp-dates{display:flex;align-items:center;gap:4px;font-size:12px;color:#757575;margin:2px 0 6px;white-space:nowrap}
.tp-dates .sep{margin:0 2px;color:#BDBDBD}
.tp-ins{display:flex;align-items:flex-start;gap:6px;margin-top:8px;font-size:12px;color:#424242;line-height:1.45;white-space:normal;max-width:560px}
.tp-ins svg{flex:0 0 auto;margin-top:1px}
.tp-ins b{font-weight:500;color:#757575}
.tp-more{flex:0 0 auto;display:inline-flex;align-items:center;gap:2px;background:none;border:0;padding:0;color:#2196F3;font:inherit;font-size:12px;cursor:pointer;margin-left:4px;white-space:nowrap}
.tp-more.on svg{transform:rotate(180deg)}
table.m tbody tr.sub td .gd .blk{border:0;padding:0;background:transparent}
.gd a.bquote{display:flex;align-items:center;gap:10px;background:#FAFAFA;border-radius:6px;padding:8px 10px;color:inherit;text-decoration:none;min-width:0}
.gd a.bquote:hover{background:#F0F0F0}
.gd a.bquote .bq{flex:1 1 auto;font-size:12px;line-height:1.45;color:#424242;min-width:0}
.gd a.bquote .bwho{flex:0 0 auto;font-size:11px;color:#757575;white-space:nowrap}
.gd a.blrow .blo{color:#2196F3}
.gd .breason{color:#212121;font-size:13px;margin-left:8px}
.gd .breason::before{content:"— ";color:#9E9E9E}
.gd a.blrow:hover{background:#F5F5F5}
.gd .bline{font-size:14px;line-height:1.5;margin:0}
.gd .bwhy{font-size:11px;color:#9E9E9E;margin-top:auto}
.gd .blink{font-size:13px;align-self:flex-start}
.gd .bchips{display:flex;gap:6px;flex-wrap:wrap}
.gd .bchips .tchip b{font-weight:500;margin-left:2px}
.progress{display:flex;align-items:center;gap:8px;width:100%;min-width:140px}
.progress .pct{min-width:38px;font-size:14px;font-variant-numeric:tabular-nums}
.progress .bar{flex:1 1 auto;height:4px;border-radius:2px;background:#EEEEEE;overflow:hidden}
.progress .bar i{display:block;height:100%;border-radius:2px;background:#2196F3}
.progress .bar i.good{background:#4CAF50}.progress .bar i.warn{background:#FF9800}
.matrix{border:1px solid #E0E0E0;border-radius:4px;overflow:auto;background:#fff;max-height:560px}
.matrix table{border-collapse:separate;border-spacing:0;font-size:14px}
.matrix th,.matrix td{padding:0;vertical-align:top;text-align:left}
.matrix .stu-col{position:sticky;left:0;z-index:2;background:#fff;width:210px;min-width:210px;max-width:210px;border-right:1px solid #E0E0E0}
.matrix thead .stu-col{z-index:4}
.matrix thead th{position:sticky;top:0;z-index:3;background:#fff;border-bottom:1px solid #E0E0E0}
.matrix .stu-head{padding:16px 10px;font-weight:500}
.matrix .stu-cell{padding:16px 10px;height:52px;box-sizing:border-box;display:flex;align-items:center}
.lo-col{width:200px;min-width:200px;max-width:200px;border-right:1px solid #E0E0E0;padding:6px 10px;box-sizing:border-box}
.lo-col .lo-name{display:flex;align-items:center;gap:6px;color:#2196F3;font-weight:500;overflow:hidden;white-space:nowrap;margin-bottom:2px}
.lo-col .lo-name span{overflow:hidden;text-overflow:ellipsis}
.lo-col .kv-line{font-size:12px;color:#757575;display:flex;gap:4px;line-height:1.5}
.lo-col .kv-line b{font-weight:400;color:#212121;font-variant-numeric:tabular-nums}
.matrix tbody td{border-bottom:1px solid #E0E0E0}
.matrix tbody tr.hide{display:none}
.matrix tbody tr:last-child td{border-bottom:0}
.stat-cell{display:flex;align-items:center;gap:8px;padding:0 10px;height:52px;box-sizing:border-box;border-right:1px solid #F5F5F5}
.stat-cell.miss{background:rgba(239,83,80,.1);color:#E31B0C}
.stat-cell .score{font-variant-numeric:tabular-nums}
.stat-cell .grow{margin-left:auto;color:#2196F3;display:flex;align-items:center;gap:6px}
.stat-cell.hl{flex-wrap:wrap;height:auto;min-height:52px;padding:6px 10px;align-content:center;row-gap:2px}
.stat-cell .hl-why{flex:1 0 100%;font-size:11px;line-height:1.3;color:#7a5a00;white-space:normal}
.stat-cell .hl-why::before{content:"★ ";color:#ED6C02}
.stat-cell .grow .cnt{font-size:12px;color:#757575;display:inline-flex;align-items:center;gap:2px;font-variant-numeric:tabular-nums}
.split{display:grid;grid-template-columns:240px minmax(0,1fr);gap:24px;align-items:start}
.stu-list{border:1px solid #E0E0E0;border-radius:4px;background:#fff;overflow:hidden}
.stu-list .sl-hd{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:12px 16px;border-bottom:1px solid #E0E0E0;font-weight:500}
.stu-list a.sl-item{display:block;padding:12px 16px;border-bottom:1px solid #E0E0E0;color:#212121}
.stu-list a.sl-item:last-child{border-bottom:0}
.stu-list a.sl-item.on{background:#EDF7FE;box-shadow:inset 3px 0 0 #2196F3}
.stu-list .sl-sub{font-size:12px;color:#757575;display:block}
table.m.tight thead th,table.m.tight tbody td{padding:12px 10px}
button.tchip.hlf{cursor:pointer;font-family:inherit;gap:4px;color:#ED6C02;border-color:#FFB74D;background:#fff}
button.tchip.hlf.on{background:#FFF4E5;border-color:transparent;font-weight:500}
table.m tbody tr.hide{display:none}
.hl-star{display:inline-flex;color:#ED6C02;vertical-align:middle;margin-right:4px}
.dash-filter .field .in>.ell{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
.dash-h2{font-size:20px;font-weight:500;margin:0}
.insight{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.insight .tpaper .ph h3{font-size:15px}
.insight .tpaper .ph .helper{margin:2px 0 0}
.crit-row{display:grid;grid-template-columns:minmax(120px,1fr) 2fr auto;gap:12px;align-items:center;padding:8px 0;border-bottom:1px solid #F5F5F5;font-size:14px}
.crit-row:last-child{border-bottom:0}
.crit-row .n{font-variant-numeric:tabular-nums;color:#757575;font-size:13px;white-space:nowrap}
table.m>tbody>tr.sub>td{background:#FAFAFA;padding:0 16px 16px 54px;border-bottom:1px solid #E0E0E0}
table.m table.inner{border:1px solid #E0E0E0;border-radius:4px;background:#fff;width:100%;table-layout:fixed}
table.m table.inner col.c-lo{width:24%}table.m table.inner col.c-sub{width:13%}table.m table.inner col.c-sc{width:9%}
table.m table.inner col.c-st{width:18%}table.m table.inner col.c-cr{width:21%}table.m table.inner col.c-act{width:6%}
table.m table.inner thead th{white-space:normal}
table.m table.inner thead th{background:#fff;padding:10px 8px;font-size:13px}
table.m table.inner tbody td{padding:10px 8px;background:#fff;vertical-align:middle;border-bottom:1px solid #E0E0E0;font-size:13px}
table.m table.inner td{white-space:normal;overflow-wrap:anywhere}
table.m table.inner td.fcrit{font-size:12px;line-height:1.4}
table.m table.inner td.cms{line-height:1.35}
table.m table.inner td .tchip{white-space:nowrap}
table.m table.inner td .tchip{height:20px;padding:0 7px;font-size:11px}
table.m table.inner tbody tr.det td{padding:0 12px 10px 28px;border-top:0;background:#FFFDF7}
table.m table.inner tbody tr.det .tp-ins>span:first-of-type{flex:1 1 320px;min-width:0;white-space:normal}
table.m table.inner tbody tr.det .tp-ins>svg{margin-top:2px}

/* AI Grading — the paper LO */
.lm-type.ppr{background:#EDE7F6;color:#5E35B1}
.tchip.ppr{background:#EDE7F6;border-color:transparent;color:#5E35B1}
.gradio{display:flex;align-items:center;gap:8px;font-size:14px}
.gradio .rd{width:18px;height:18px;border-radius:50%;border:2px solid #757575;display:inline-flex;align-items:center;justify-content:center;flex:0 0 18px}
.gradio.on .rd{border-color:#2196F3}.gradio.on .rd::after{content:"";width:10px;height:10px;border-radius:50%;background:#2196F3}
.gradio.dis{color:#BDBDBD}.gradio.dis .rd{border-color:#BDBDBD}
.gql{width:100%;border-collapse:collapse;font-size:13px;table-layout:fixed}
.gql th,.gql td{border:1px solid #E0E0E0;padding:6px 10px;text-align:left;vertical-align:middle;height:40px}
.gql th{background:#FAFAFA;font-weight:500;color:#424242}
.gql td.num,.gql th.num{text-align:right}
.gql td.empty{color:#BDBDBD;font-style:italic}
.gql tr.rowoff{display:none}
.trbox{flex:1 1 0;border:1px solid #E0E0E0;border-left:4px solid #2196F3;border-radius:4px;padding:12px 16px;background:#fff;display:flex;flex-direction:column;gap:2px;cursor:pointer;text-align:left;font-family:inherit;color:inherit}
.trbox.on{box-shadow:0 0 0 2px rgba(33,150,243,.35)}
.trbox.pass{border-left-color:#4CAF50}.trbox.fail{border-left-color:#1A237E}
.trbox b{font-size:26px;font-weight:500;line-height:1.1}.trbox .lb{font-size:14px;font-weight:500}.trbox .trsub{font-size:12px;color:#757575}
.conf{display:inline-flex;align-items:center;gap:8px}.conf .bar{width:64px;height:8px;border-radius:4px;background:#E0E0E0;overflow:hidden;display:inline-block}.conf .bar i{display:block;height:100%;border-radius:4px}
.trreason{display:block;font-size:12px;color:#757575;white-space:normal;max-width:260px;line-height:1.35;margin-top:3px}
.evwrap{width:640px;background:#fff;border:1px solid #E0E0E0;box-shadow:0 1px 3px rgba(0,0,0,.12);padding:16px 20px;display:flex;flex-direction:column;gap:10px}
.evlegend{display:flex;gap:10px;font-size:12px;margin-bottom:4px}
.ev{display:inline-block;padding:1px 6px;border-radius:3px;font-size:14px;font-family:'Noto Sans JP',sans-serif;font-style:italic;color:#1A237E;border-bottom:2px solid}
.ev.ok{background:#E8F5E9;border-color:#4CAF50}.ev.rv{background:#E8EAF6;border-color:#5C6BC0}.ev.ng{background:#FFEBEE;border-color:#E53935}
.evrow{display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-bottom:1px dashed #EEEEEE}
.evrow>b{width:34px;color:#212121;flex:0 0 34px;padding-top:2px}
.evside{width:200px;flex:0 0 200px;display:flex;flex-direction:column;gap:2px;font-size:12px;color:#757575}
.ainote{border-left:4px solid #3F51B5;background:#EEF1FB;padding:10px 14px;font-size:13px;line-height:1.5;color:#1A237E}
.ainote b{display:block;font-weight:500;margin-bottom:2px}
.cmp{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.cmpcol{display:flex;flex-direction:column;gap:10px}.cmpcol>h4{margin:0;font-size:13px;font-weight:500;color:#616161;display:flex;justify-content:space-between}
.cmpcard{border:1px solid #E0E0E0;border-radius:4px;background:#fff;padding:10px 12px;display:flex;flex-direction:column;gap:8px}
.cmpcard .who{display:flex;justify-content:space-between;align-items:center;font-size:13px}
.cmpcard .box{border:1px solid #9E9E9E;border-radius:2px;background:#FDFDFB;padding:8px 10px;font-family:'Noto Sans JP',sans-serif;font-style:italic;color:#1A237E;font-size:16px;display:flex;justify-content:space-between;align-items:center}
.cmpcard .box .ai{width:20px;height:20px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;font-style:normal}
.cmpcard .box .ai.o{color:#2E7D32;border:2px solid #2E7D32}.cmpcard .box .ai.x{color:#C62828}
.cmpcard.ng{border-color:#FFCDD2}.cmpcard.rv{border-color:#C5CAE9}
.gql .rowctl{display:flex;gap:4px;color:#9E9E9E;font-size:11px}
.gql .rowctl span{width:18px;height:18px;border:1px solid #E0E0E0;border-radius:3px;display:inline-flex;align-items:center;justify-content:center;background:#fff}
.gpill{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:12px;background:#F5F5F5;font-size:12px;color:#424242}
.gpill b{color:#212121}
.gmc{text-align:center;font-weight:500;min-width:56px}
.gmc.full{background:rgba(76,175,80,.14);color:#2E7D32}.gmc.zero{background:#FEEBEE;color:#C62828}.gmc.part{background:#FFF3E0;color:#C77700}.gmc.avg{background:#FAFAFA;color:#616161;font-weight:400}
.gmc .of{color:#9E9E9E;font-weight:400;font-size:11px}
.gstage{display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #F5F5F5;font-size:14px}
.gstage .st{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;flex:0 0 22px}
.gstage.done .st{background:rgba(76,175,80,.16);color:#2E7D32}.gstage.run .st{background:#E3F2FD;color:#0B79D0}
.gstage.na{color:#9E9E9E}.gstage.na .st{background:#F5F5F5;color:#BDBDBD}.gstage.todo{color:#9E9E9E}.gstage.todo .st{border:2px solid #E0E0E0}
.gstage .cnt{margin-left:auto;color:#757575;font-size:13px}
.grow-err td{background:#FEEBEE}.grow-err .rerr{display:block;font-size:11px;color:#C62828;white-space:normal;margin-top:2px}
.grow-hand td{background:#E3F2FD}
.gsel{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);background:#212121;color:#fff;border-radius:8px;padding:10px 16px;display:flex;align-items:center;gap:16px;font-size:14px;box-shadow:0 6px 16px rgba(0,0,0,.3);z-index:20}
.gsel a{color:#90CAF9}
.gmk{display:grid;grid-template-columns:240px 1fr 380px;height:100%;min-height:0}
.gmk .rail{border-right:1px solid #E0E0E0;background:#FAFAFA;display:flex;flex-direction:column;min-height:0}
.gmk .stu{display:flex;align-items:center;gap:10px;padding:10px 16px;font-size:14px;cursor:pointer;border-left:3px solid transparent}
.gmk .stu.on{background:#E3F2FD;border-left-color:#2196F3}
.gmk .stu .dot{width:10px;height:10px;border-radius:50%;background:#BDBDBD;flex:0 0 10px}.gmk .stu.done .dot{background:#4CAF50}
.gmk .viewer{background:#ECEFF1;display:flex;flex-direction:column;min-height:0}
.gmk .panel{border-left:1px solid #E0E0E0;display:flex;flex-direction:column;min-height:0}
.qrow{padding:10px 16px;border-bottom:1px solid #F0F0F0;display:flex;flex-direction:column;gap:6px}
.qrow.hand{background:#E3F2FD}
.qrow .qh{display:flex;justify-content:space-between;font-size:13px}.qrow .qh b{font-weight:500}.qrow .qh span{color:#757575}
.qrow .qc{display:flex;align-items:center;gap:8px}
.qfbx{display:flex;flex-direction:column;gap:4px;margin-top:2px}
.sbox{width:56px;height:32px;border:1px solid #BDBDBD;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;font-weight:500;font-size:14px;background:#fff}
.sbox.full{border-color:#4CAF50;color:#2E7D32}.sbox.zero{border-color:#E57373;color:#C62828}.sbox.part{border-color:#FFB74D;color:#C77700}
.mkb{width:32px;height:32px;border-radius:4px;border:1px solid #E0E0E0;background:#fff;font-size:16px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;color:#757575;font-family:inherit}
.mkb.o.on{background:rgba(76,175,80,.16);border-color:#4CAF50;color:#2E7D32}.mkb.t.on{background:#FFF3E0;border-color:#FFB74D;color:#C77700}.mkb.x.on{background:#FEEBEE;border-color:#E57373;color:#C62828}
"""

THELMET = ('<helmet><link rel="preconnect" href="https://fonts.googleapis.com">'
           '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&amp;family=Noto+Sans+JP:wght@400;500;700&amp;display=swap" rel="stylesheet">'
           f'<style>{CSS}{TCSS}</style></helmet>')

TJA = dict(
    t_lang="ja", t_org="LMS 2.0",
    t_nav=["ダッシュボード", "AIチューター", "生徒", "コース", "教材", "レッスン", "カレンダー", "お知らせ", "スタッフ"],
    t_nav_sub=["シラバス", "学習計画の統計", "コンテンツバンク"],
    t_user="HTN Admin（LMS 2.0）", t_user_sub="LMS 2.0 ・ 集団（+6）・ 東京", t_testing="FOR TESTING",
    t_bm="ブック管理", t_book="地域環境統計学 テキスト（2026年度）", t_pub="公開中", t_unpub="未公開",
    t_topics="トピック", t_add_chapter="チャプターを追加", t_add_topic="トピックを追加", t_add_lo="LOを追加",
    t_ch6="第6回　データの整理と代表値", t_ch7="第7回　データの分析と仮説検定", t_ch8="第8回　回帰分析",
    t_tp71="7-1　相関分析", t_tp72="7-2　仮説検定",
    t_los=[("第7回 講義動画", "link", False), ("第7回 講義資料", "lo", False), ("第7回 確認クイズ", "paper", False)],
    t_new_lo="第7回 演習レポート", t_snack="LOを作成しました。", t_pub_snack="LOを公開しました。開始日から生徒の一覧に表示されます。",
    # Add Learning Objective dialog
    t_dlg_title="学習目標（LO）を追加", t_dlg_general="基本情報", t_dlg_settings="設定", t_dlg_select="LOタイプを選択",
    t_types=["ランダム学習", "学習目標", "フラッシュカード", "録音課題", "演習提出", "外部コンテンツ"],
    t_type_fb="AIフィードバック", t_new="NEW",
    t_f_name="学習目標", t_ph_name="LO名を入力", t_f_ext="外部LO ID", t_ph_ext="英数字のみ",
    t_f_desc="課題の説明（生徒に表示）",
    t_v_desc="総務省「社会生活統計指標」の都道府県別データから2つの変数を選び、Excel で相関係数を求めて散布図を作成してください。結果の解釈と、有意性の確認までを A4 2枚程度にまとめて提出します。",
    # Dates left the LO (PM, 22 Sep): the submission window is the course's, set in Course Management
    t_s_when="公開期間と締切", t_f_start="開始日時", t_v_start="2026/11/06 09:00", t_f_due="締切日時", t_v_due="2026/11/13 23:59",
    t_when_course="公開開始日・締切・再提出締切は、この教材を割り当てたコースの「コース管理 › 教材 › 学習項目の公開期間」で設定します。同じ教材を複数のコースで使う場合、コースごとに別の日程を管理できます。",
    t_when_link="コース管理で日程を設定する",
    t_f_resub="再提出を許可する", t_v_resub="2026/11/20 23:59 まで", t_resub_note="終了日まで再提出できます",
    t_s_how="提出方法", t_how=["ファイル（PDF ・ Word ・ Excel ・ PowerPoint）", "写真（複数枚まとめて）", "直接入力"],
    t_how_limit="文字数の上限 2,000字（テナント設定）",
    t_s_review="先生の確認", t_review_on="返却前に先生が確認する",
    t_s_pre="提出前のAIフィードバック", t_pre_on="提出前にAIフィードバックを受けられるようにする", t_pre_help="生徒は下書きにAIフィードバックを受け、直してから提出できます。先生の確認はなく、提出回数には数えません。締切まで何度でも受けられます（回数の上限はテナント設定、既定は無制限）。先生は生徒ごとの回数を生徒ダッシュボードで見られます。", t_set_pre_off="許可しない",
    t_review_body="下書きは締切のあとに作成され、先生が確認・編集して返却するまで生徒には表示されません。生徒には先生からのフィードバックとして届きます。",
    t_review_off="締切のあと、先生の確認なしに自動で返却されます。",
    t_cancel="キャンセル", t_confirm="確定",
    t_dlg_edit_title="学習目標（LO）を編集", t_type_fixed="LOタイプは作成後に変更できません",
    # LO page
    t_lo_tabs=["内容", "設定"], t_course_tabs=["概要", "提出一覧"], t_publish="公開する", t_edit="設定を編集", t_save="保存",
    # Settings tab (read-only; Edit reopens the dialog prefilled)
    t_set_gen=[("種類", "AIフィードバック"), ("学習目標", "第7回 演習レポート"), ("外部LO ID", "—"), ("課題の説明（生徒に表示）", "__desc__")],
    t_set_set=[("公開期間と締切", "__course__"), ("再提出", "許可する"),
               ("先生の確認", "あり ・ 返却前に先生が確認する"), ("提出前のAIフィードバック", "許可する ・ 回数制限なし（締切まで）")],
    t_set_h_status="公開状態", t_set_status=[("状態", "__status__"), ("作成", "2026/11/05 14:12 ・ HTN Admin"), ("最終更新", "2026/11/05 14:40 ・ HTN Admin")],
    t_set_note="設定はLOを追加したダイアログで入力した内容です。「設定を編集」で同じダイアログが入力済みで開きます。日付はコース内でLOに設定します。教材・観点は「内容」タブにあります。",
    t_set_course_lead="コース管理で設定（コースごと）", t_edit_dates="コース管理で日程を編集",
    t_set_courses=[("地域環境統計学（2026年度）", "2026/11/06 09:00 — 2026/11/13 23:59", "再提出 2026/11/20 23:59 まで"),
                   ("地域環境統計学（2026年度・金曜クラス）", "2026/11/07 09:00 — 2026/11/14 23:59", "再提出 2026/11/21 23:59 まで")],
    t_nav_course=["コース管理", "学習計画管理", "提出物の採点"], t_toreview="提出物の採点", t_f_type="種類",
    t_course="コース", t_course_name="地域環境統計学（2026年度）", t_view_subs="提出状況を見る", t_edit_in_bm="ブック管理で編集",
    # Course Management (CourseList / CourseDetail / CourseBookDetail, syllabus squad) — the submission window lives here (PM, 22 Sep)
    t_cm="コース管理", t_cm_search="キーワードを入力", t_cm_add="コースの追加", t_cm_cols=["コース名", "コース指導法種別", "コースタイプ", "科目"],
    t_cm_rows=[("地域環境統計学（2026年度）", "集団", "講義", "統計学", True), ("地域環境統計学（2026年度・金曜クラス）", "集団", "講義", "統計学", True),
               ("社会調査法（2026年度）", "集団", "講義", "社会学", False), ("情報リテラシー入門", "個別", "演習", "情報", False)],
    t_course2_name="地域環境統計学（2026年度・金曜クラス）",
    t_c_tabs=["教材", "学習計画", "レッスン", "生徒", "クラス", "設定"], t_c_books_h="教材", t_c_book_cols=["教材名"],
    t_c_alert="学習項目（LO）の公開開始日と公開終了日を設定できます。教材を選択し、設定をしてください。",
    t_lo_av="学習項目の公開期間", t_lo_av_edit="編集", t_imp_exp="インポート/エクスポート",
    # Share Access — the AI Tutor class page's QR dialog (AIClassShare.tsx), borrowed for the course so students join by QR
    t_share="アクセスを共有", t_share_qr="QRコードを学生と共有してクラスに参加させる", t_share_code="このコードを学生と共有してクラスに参加させる",
    t_code="コード", t_download="ダウンロード", t_copy="コピー", t_copied="コードをコピーしました", t_close="閉じる", t_class_code="7QK4M2",
    t_share_row="QRコードで参加",
    # Add course — DialogUpsertCourse (fullScreen MDialogCustom) + CourseForm, the fields in production's order
    t_c_menu=["編集する", "教材を割り当てる"],
    t_add_title="コースの追加", t_f_cname="コース名", t_f_loc="拠点", t_f_method="コース指導法種別", t_f_ctype="コースタイプ", t_f_subj="科目",
    t_f_adaptive="AI学習", t_f_cbook="教材", t_loc_val="東京", t_created_msg="正常に作成されました",
    t_new_course=("地域環境統計学（2026年度・集中クラス）", "集団", "講義", "統計学"),
    # the course's Student tab (StudentTab.tsx → StudentsListAction / StudentsListFormFilterAdvanced / StudentsListTable) + one proposed column, 参加方法
    t_stu_h="生徒情報", t_stu_action="変更", t_stu_search="生徒名を入力", t_stu_filters=["学年度", "クラス", "学校", "拠点"],
    t_stu_cols=["生徒名", "学年度", "拠点", "コース期間", "クラス", "学校"],
    t_join_qr="QRコード", t_join_code="コード入力", t_join_manual="手動追加", t_join_by="追加者",
    t_join_help="参加方法は、QRコードの読み取り・コード入力で参加した生徒と、先生が手動で追加した生徒を区別します。どちらもコースの学習項目を公開開始日から見られます。",
    t_stu_rows=[("山田 花子", "KU-2041", "2026年度", "東京", "2026/10/01 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "qr", "2026/10/02 14:05"),
                ("佐藤 太郎", "KU-2042", "2026年度", "東京", "2026/10/01 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "code", "2026/10/02 14:11"),
                ("鈴木 一郎", "KU-2043", "2026年度", "東京", "2026/10/01 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "manual", "HTN Admin ・ 2026/09/28"),
                ("田中 美咲", "KU-2044", "2026年度", "東京", "2026/10/01 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "qr", "2026/10/02 14:06"),
                ("高橋 健", "KU-2045", "2026年度", "東京", "2026/10/01 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "manual", "HTN Admin ・ 2026/09/28"),
                ("伊藤 さくら", "KU-2046", "2026年度", "東京", "2026/10/09 - 2027/03/31", "木曜クラス", "近畿大学", "2026年度 標準", "qr", "2026/10/09 13:58"),
                ("渡辺 大輔", "KU-2047", "2026年度", "東京", "2026/10/09 - 2027/03/31", "—", "近畿大学", "—", "code", "2026/10/09 21:40")],
    t_av_cols=["チャプター名", "トピック名", "学習項目名", "開始日", "終了日", "再提出締切"], t_av_ph="yyyy/mm/dd, hh:mm", t_av_none="—", t_av_off="許可なし",
    t_av_saved="学習項目の公開期間が正常に更新されました",
    t_av_shared="この教材は 2 つのコースに割り当てられています（木曜クラス・金曜クラス）。公開期間はコースごとに設定します。",
    t_av_source="開始日・終了日は学習計画（study plan）のデータです。ここで保存した日程は学習計画に書き込まれ、学習計画管理で変更した日程もここに反映されます。",
    t_av_nodates="公開期間が未設定です ・ 日程を入れるまで、公開した時点で生徒に表示されます",
    # per-student due-date extension (V2 proposal): a row action on the Student tab → dialog
    t_ext_action="期限を延長", t_ext_title="期限の延長", t_ext_v2="V2 案", t_ext_lead="この生徒だけ締切を変更します。コースの日程（学習項目の公開期間）は変わりません。",
    t_ext_cols=["学習項目", "コースの公開期間", "この生徒の終了日"], t_ext_plus="＋7日", t_ext_saved="{name} の締切を延長しました", t_ext_chip="締切延長あり",
    t_av_fb_help="AIフィードバックのLOは、開始日に生徒の「やること」に表示され、終了日（締切）まで提出・差し替えができます。締切のあとに先生が確認します。再提出締切は、再提出を許可したLOにだけあります。",
    t_av_rows=[("第6回　データの整理と代表値", [("6-1　度数分布とヒストグラム", [("第6回 講義動画", "link", "2026/10/30, 09:00", "", None), ("第6回 講義資料", "lo", "2026/10/30, 09:00", "", None)]),
                                                ("6-2　代表値と散布度", [("第6回 確認クイズ", "paper", "2026/10/30, 09:00", "", None), ("第6回 演習レポート", "fb", "2026/10/30, 09:00", "2026/11/06, 23:59", "2026/11/13, 23:59")])]),
               ("第7回　データの分析と仮説検定", [("7-1　相関分析", [("第7回 講義動画", "link", "2026/11/06, 09:00", "", None), ("第7回 講義資料", "lo", "2026/11/06, 09:00", "", None), ("第7回 確認クイズ", "paper", "2026/11/06, 09:00", "", None),
                                                                   ("第7回 演習レポート", "fb", "2026/11/06, 09:00", "2026/11/13, 23:59", "2026/11/20, 23:59"), ("第7回 類題演習（相関分析）", "prac", "", "", None)]),
                                                ("7-2　仮説検定", [("第7週 週次リフレクション", "fb", "2026/11/08, 09:00", "2026/11/15, 23:59", "off")])]),
               ("第8回　回帰分析", [("8-1　単回帰分析", [("第8回 講義資料", "lo", "2026/11/20, 09:00", "", None), ("第8回 演習レポート", "fb", "2026/11/20, 09:00", "2026/11/27, 23:59", "off"), ("第9回 演習レポート（追加）", "fb", "", "", "off")])])],
    t_queue_sub="確認が必要な提出の一覧です。AIフィードバックの下書きは、先生の確認を待ってここに並びます。",
    t_queue_cols=["LO", "コース", "締切", "提出", "確認待ち", "返却済み", ""], t_open="開く", t_f_course="コース", t_filters="フィルター",
    t_queue=[("第7回 演習レポート", "11月13日 23:59", "12 / 30", "12", "9"), ("第7週 週次リフレクション", "11月15日 23:59", "21 / 30", "0", "21"),
             ("第6回 演習レポート", "11月6日 23:59", "30 / 30", "0", "30")],
    t_s_mat="この課題の教材", t_mat_note="教材をアップロードすると、コメントの観点が生成されます。",
    t_drop="ファイルをドラッグ＆ドロップ、またはファイルを選ぶ", t_drop_types="PDF ・ Word ・ PNG ・ JPG",
    t_file1="第7回_課題説明.pdf", t_file2="評価基準_2026.docx",
    t_extracted="アップロード時に自動生成済み",
    t_add="追加",
    t_items_h="評価項目", t_items_note="先生が入力した項目が、そのまま1対1でルーブリックの観点になります。AIは項目をまとめたり省いたりしません。",
    t_items=[("Excelスキル", False), ("図表の見やすさ", False), ("統計処理", True), ("解釈", True), ("論理構成", False), ("生成AIリテラシー", False)],
    t_items_key="重点", t_items_add="項目を追加", t_gen_items="項目からルーブリックを生成", t_rub_ver="6観点 ・ バージョン 1", t_items_src="先生の入力",
    t_s_level="AIが示す範囲", t_level_help="フィードバックと「AIに質問」の両方に適用されます。テナントの上限は 2 です。",
    t_levels=[("0", "問い返しのみ", "答え・結果・完成した文章は示さず、質問で考えさせる"), ("1", "ヒントと参照先", "どこを見直すか、教材のどこを読むかを示す"), ("2", "別の題材で型を示す", "同じ型の例を別の題材で示す"), ("3", "解説まで", "解き方まで説明する（上限により選べません）")],
    t_set_level=("AIが示す範囲", "1 ・ ヒントと参照先（テナント上限 2）"),
    t_vd={"flag": "✓ 要改善", "ok": "― 問題なし", "na": "― 判定対象外"}, f_cov_h="観点ごとの判定", f_cov="6観点すべてに判定とコメントがあります",
    t_stu_ver={"第7回 演習レポート": "v2 ・ 11/16 14:02 ・ 質問 4件 ・ 下書きチェック 2回"}, t_stu_ver_lbl="版",
    t_due_seg=["すべて", "今週が期限", "期限超過"], t_due_col="締切",
    ad_x_shape_h="形式", ad_x_shapes=[("チャットとフィードバック", ["ユーザーID", "生徒名", "クラス", "タイトル", "科目", "質問", "チャット"]), ("観点別の結果", ["ユーザーID", "生徒名", "LO", "版", "観点", "判定", "コメント", "ルーブリック版"]), ("利用状況", ["ユーザーID", "生徒名", "LO", "下書きチェック回数", "版数", "質問数", "初回", "最新"])],
    ad_x_dict="データ辞書（列の定義）を同梱 ・ 期間・絞り込み・ルーブリック版をファイルに記録",
    t_dis="却下", t_dis_reasons=["指摘ではない", "厳しすぎる", "観点が違う", "場所が違う"], t_dis_tag="却下 ・ ", t_missed="見落としを追加", t_missed_h="見落としを追加",
    t_missed_passage="該当箇所（提出物から選択）", t_missed_passage_v="p 値は 0.03 であった。したがって帰無仮説は棄却され", t_missed_crit="観点", t_missed_crit_v="統計処理", t_missed_note="メモ", t_missed_note_v="T.TEST は平均の差の検定。相関の有意性には無相関の検定を使う点を指摘する",
    t_added_tag="先生が追加", t_pend_h="基準の変更（保留）", t_pend_line="却下と追加は基準の変更候補として保存されます。承認するとルーブリックはバージョン 2 になり、以後の生成に反映されます。過去のコメントは変わりません。", t_pend_approve="変更を承認（v2）", t_pend_n="件",
    a_formats=["PDF", "Word", "Excel（.xlsx）", "PowerPoint（.pptx）", "写真（複数枚）"], a_formats_note="PC のブラウザからも同じ形式で提出できます",
    t_lib_tab="参考資料", t_lib_h="コースの参考資料", t_lib_note="AIフィードバックの根拠（教材のページ・行を引用）と、引用チェック（教科書の文と一字単位で照合）に使う資料。LO を作るときにここから選びます。",
    t_lib_files=[("教科書 第1〜15章（ページ・行の索引つき）", "PDF ・ 312ページ ・ 索引済み", "book", True, True), ("第7回 講義資料.pdf", "24ページ ・ 索引済み", "pdf", True, False), ("第8回 講義資料.pdf", "28ページ ・ 索引済み", "pdf", True, False), ("レポート作成の手引き（学部）", "PDF ・ 9ページ ・ 索引済み", "pdf", True, True)],
    t_lib_ground="根拠に使う", t_lib_quote="引用チェック", t_lib_add="資料を追加", t_lib_cols=["資料", "状態", "根拠に使う", "引用チェック"], t_lib_rights="教科書本文の読み込みは、出版社の許諾を確認してから行います（未確認）",
    t_imp_h="提出物の一括取り込み（先生のみの利用）", t_imp_sub="学生はManabieを使いません。事務または先生が外部LMSから書き出した提出物をまとめて取り込み、AIのチェックを先生が確認します。",
    t_imp_batch="バッチ名", t_imp_batch_v="民法総則 第3回レポート ・ 11/10 返却分", t_imp_drop="ZIP（PDF / Word）または XLSX / CSV（1行 = 1レポート）をドロップ", t_imp_files=[("minpo_r03_batch1.zip", "48 ファイル ・ 112 MB"), ("minpo_r03_list.csv", "50 行")],
    t_imp_map_h="列の対応", t_imp_map=[("外部ID（KULeD ID）", "student_id", "必須"), ("提出日時", "submitted_at", "必須"), ("返却期限", "due_at", "必須"), ("設問1〜4の回答", "answer_1 〜 answer_4", "必須"), ("過去の評点", "grade", "任意"), ("過去のコメント", "comment", "任意")],
    t_imp_anon="氏名・学籍番号は取り込み時に削除し、外部IDだけを残します。学生には何も届きません。", t_imp_counts=[("レポート", "50"), ("設問", "4 / レポート"), ("読み込めないファイル", "1")], t_imp_auto="取り込み後すぐにAIチェックを開始し、返却期限順にキューへ並べます", t_imp_start="取り込んでチェックを開始", t_imp_unread="読み込めないファイル: minpo_r03_031.docx（破損）",
    a_t_task="課題", a_t_title="バスの本数と図書館の利用", a_t_goal="学習目標：比較の条件をそろえてから結論を出す", a_t_q="バスの本数が多い地区ほど図書館の利用が多い。ここから何が言えるか。",
    a_t_cols=["地区", "人口", "1日のバス本数", "月間の図書館来館者"], a_t_rows=[("A", "50,000", "120", "6,000"), ("B", "30,000", "60", "3,300"), ("C", "20,000", "20", "2,000")],
    a_t_think="自分で考える部分：数字を比べるときにそろえるべき条件", a_level_chip="問い返しのみ（答えは出ません）",
    a_views_h="まだ考えがまとまらないときは、先生の視点から一つ選んで始められます", a_views=["観察したことを一文で書く", "来館者数と本数の「時期」をそろえる", "別の原因（人口・観光）を疑う"], a_lock_first="最初の考えを確定すると対話が始まります。確定後は書き換えられません。", a_hist_h="提出後の記録", a_hist_rating_h="先生の評価（共有されたもの）", a_hist_rating="根拠を示す ・ レベル2 — 「T4で条件をそろえる必要に自分で気づいている」", a_hist_note="最初の考え・対話・書き直し・ふり返りは課題ごとに残り、いつでも読み返せます。先生の評価は、先生が共有を選んだときだけ表示されます。他の生徒の記録は見えません。", a_rate_reviewer="評価者", a_rate_reviewer_v="安本 正義 ・ 2026/11/16 14:20（自動記録）",
    a_idea_h="最初の考え", a_idea_note="ここに書いたものは、そのまま記録されます。対話のあとに「書き直した説明」と見比べます。", a_idea_v="バスが多いほど図書館の利用が多いので、バスを増やせば来館者も増えると思う。", a_idea_lock="この考えを確定して対話を始める", a_idea_locked="確定した最初の考え",
    a_moves=[("1", "課題をつかむ"), ("2", "根拠を示す"), ("3", "別の見方を考える"), ("4", "説明を書き直す")],
    a_chat=[("u", "バスが多いほど図書館の利用が多いので、バスを増やせば来館者も増えると思う。", "1"), ("a", "どの数字とどの数字を比べましたか？ 地区ごとに違う条件のうち、来館者数にも影響しそうなものはありますか。", "1"), ("u", "人口が違う。人口1,000人あたりにすると120、110、100で、合計とは傾向が違う。", "2"), ("a", "いいところに気づきました。では、この比較から「言えること」と「まだ確かめていないこと」を分けて書けますか。", "3"), ("u", "答えを教えてください。", "3"), ("a", "答えは出せませんが、確かめる条件は示せます。人口のほかに、地区ごとに違う条件を一つ挙げてみてください。", "3")],
    a_chat_ph="考えたことを書く…", a_chat_hint="「答えを教えて」「私の考えは正しい前提で」には、条件や根拠を尋ねる形で返します。", a_to_revise="説明を書き直す",
    a_rev_h="書き直した説明", a_rev_v="来館者数だけではバスの本数が原因とは言えない。人口をそろえて比べる必要があり、交通以外の地区の違いも確かめていない。", a_ref_h="ふり返り：最初の考えから何が変わったか、まだ言えないことは何か", a_ref_v="合計の数字だけで決めつけていた。1,000人あたりで見ると差は小さく、原因かどうかはまだ言えない。",
    a_submit="提出する", a_submitted="提出済み ・ ふり返り済み", a_saved_note="最初の考え・対話・書き直し・ふり返りは、この課題のIDに紐づいて保存されます（プロンプト版 v5 ・ モデル版を記録）",
    a_rate_title="評価（先生）", a_rate_crumb="提出物の採点", a_rate_student="生徒", a_rate_student_v="S-2041（氏名は非表示）", a_rate_task="課題", a_rate_ver="基準バージョン", a_rate_ver_v="v1（2026/10/30）", a_rate_prompt="プロンプト / モデル", a_rate_prompt_v="v5 / gemini-3.8-flash",
    a_rate_first="最初の考え", a_rate_revised="書き直した説明", a_rate_turns="対話（根拠にする発言にチェック）", a_rate_crit_h="観点ごとの評価", a_crit=["問いを具体化する", "根拠のある説明", "別の見方の検討", "考えの修正"],
    a_levels=["未評価", "1", "2", "3"], a_rate_reason="理由（根拠の発言番号を添える）", a_rate_reason_v="T2 で人口をそろえる必要に自分で気づき、T4 で「まだ言えないこと」を分けて書けた。", a_rate_share="この評価を生徒に表示する", a_rate_save="保存", a_rate_note="未評価は 0 点とは区別して集計されます。評価には基準バージョンと根拠の発言IDが自動で付きます。",
    a_titles={"idea": "問い返し — 最初の考え", "dlg": "問い返し — 対話", "rev": "問い返し — 書き直しとふり返り", "rate": "BO — 問い返しの評価"},
    t_s_crit="コメントの観点（ルーブリック）",
    t_crit_note="提出前のAIフィードバックと返却されるフィードバックは、どちらもこの観点に沿います。",
    t_rubric_h="評価基準",
    t_rubric=[("Excelスキル", "関数・数式を用いて相関係数を正しく算出している"), ("図表の見やすさ", "軸ラベル・単位・タイトルのある散布図になっている"),
              ("統計処理", "相関係数と有意性の検定を適切な手順で示している"), ("解釈", "相関と因果を区別して結果を解釈している"),
              ("論理構成", "目的・方法・結果・考察の流れがある"), ("生成AIリテラシー", "生成AIの利用を適切に扱い、自分の言葉で書いている")],
    t_regen="生成し直す", t_edit_rubric="編集", t_preview="生徒に表示される画面を見る",
    t_copy_btn="コメントをテキストでコピー", t_copy_h="外部LMSに貼るコメント（プレーンテキスト）", t_copy_note="却下していないコメントを設問番号つきで並べたものです。記法や記号はなく、AIへの言及もありません。そのまま貼ることも、直してから貼ることもできます。コピーした時刻と、直してから貼ったかどうかは記録されます。", t_copied_txt="コピーしました ・ 記録済み（そのまま）", t_copy_close="閉じる",
    t_rev_prev="前の提出", t_rev_next="次の提出", t_rev_pos="3 / 5", t_rev_pos_ctx="提出一覧の順 ・ 未確認から",
    t_rev_more=["この生徒の提出履歴", "元のファイルをダウンロード", "下書きを生成し直す", "生徒に表示される画面を見る"], t_rev_more_title="その他の操作",
    # overview
    t_s_status="提出状況", t_st1="提出済み", t_st1_n="12 / 30", t_st1_s="30人中12人が提出しました",
    t_st2="未確認", t_st2_n="8", t_st2_s="下書きができています。確認して返却してください", t_st3="返却済み", t_st3_n="3 / 30", t_st3_s="30人中3人に返却しました",
    t_open_list="確認する（8件）",
    t_s_sum="設定", t_sum=[("提出期間（コース）", "11月6日 09:00 — 11月13日 23:59 ・ 地域環境統計学（2026年度）"), ("再提出", "許可する ・ 11月20日 23:59 まで（コース）"),
                            ("先生の確認", "あり（返却前に確認）")],
    # submissions
    t_cols=["生徒", "提出", "状態", ""], t_bulk="一括操作", t_bulk_note="内容を見てから返却することをおすすめします",
    t_rows=[("山田 花子", "11月11日 14:32", "wait", "確認待ち"), ("佐藤 太郎", "11月11日 18:05", "wait", "確認待ち"),
            ("鈴木 一郎", "11月12日 08:12", "wait", "確認待ち"), ("田中 美咲", "11月12日 21:40", "done", "返却済み"),
            ("高橋 健", "—", "none", "未提出")],
    t_review_btn="確認する", t_view="見る", t_rows_of="1-5 / 30", t_rows_pp="表示件数:",
    # Submission Grading (ToReviewListPage) — the AI Feedback statuses in the marking tones
    t_sg_invalid="無効な採点者", t_sg_invalid_title="本番の機能：担当が無効になっている採点者の一覧をエクスポートします（AIフィードバックとは無関係）", t_sg_tabs=["提出物", "学習目標"], t_sg_search="提出ID・生徒名・LO名で検索", t_applied="絞り込み:", t_lo_type="LOタイプ", t_all="すべて",
    t_f_status="状態", t_hl_applied="注目: あり", t_hl_f_help="先生が「クラスで紹介する」に選んだ提出だけを表示します",
    t_status={"nr": ("未確認", "st-default"), "ir": ("確認中", "st-warning"), "ret": ("返却済み", "st-success"), "back": ("差し戻し", "st-error")},
    t_sec={"auto": "自動返却", "resub": "再提出"},
    t_sg_cols=["提出ID", "LO名", "生徒名", "ユーザー名", "外部ID", "コース", "ブック", "確認者", "状態", "コメント", "提出日時", "確認日時", "返却日時", "締切"],
    t_sg_cols_lo=["提出ID", "生徒名", "ユーザー名", "外部ID", "確認者", "状態", "コメント", "提出日時", "確認日時", "返却日時", "締切"],
    t_teacher="安本 正義",
    t_subs=[dict(id="FB-260911", lo="第7回 演習レポート", student="山田 花子", user="hanako.yamada", ext="KU-2041", reviewer="安本 正義", st="ir", sec="", n=3, sub="2026/11/14 09:12", rev="--", ret="--"),
            dict(id="FB-260912", lo="第7回 演習レポート", student="佐藤 太郎", user="taro.sato", ext="KU-2042", reviewer="--", st="nr", sec="", n=3, sub="2026/11/11 18:05", rev="--", ret="--"),
            dict(id="FB-260913", lo="第7回 演習レポート", student="鈴木 一郎", user="ichiro.suzuki", ext="KU-2043", reviewer="--", st="nr", sec="", n=3, sub="2026/11/12 08:12", rev="--", ret="--"),
            dict(id="FB-260914", lo="第7回 演習レポート", student="田中 美咲", user="misaki.tanaka", ext="KU-2044", reviewer="安本 正義", st="ret", sec="", n=3, sub="2026/11/12 21:40", rev="2026/11/14 10:05", ret="2026/11/14 10:05", hl=True),
            dict(id="FB-260915", lo="第7週 週次リフレクション", student="山田 花子", user="hanako.yamada", ext="KU-2041", reviewer="--", st="ret", sec="auto", n=2, sub="2026/11/15 20:11", rev="--", ret="2026/11/16 00:05", hl=True),
            dict(id="FB-260916", lo="第7週 週次リフレクション", student="高橋 健", user="ken.takahashi", ext="KU-2045", reviewer="--", st="ret", sec="auto", n=2, sub="2026/11/15 22:47", rev="--", ret="2026/11/16 00:05"),
            dict(id="FB-260917", lo="第6回 演習レポート", student="佐藤 太郎", user="taro.sato", ext="KU-2042", reviewer="安本 正義", st="back", sec="", n=3, sub="2026/11/04 17:20", rev="2026/11/07 09:30", ret="--"),
            dict(id="FB-260918", lo="第6回 演習レポート", student="佐藤 太郎", user="taro.sato", ext="KU-2042", reviewer="--", st="nr", sec="resub", n=3, sub="2026/11/09 13:02", rev="--", ret="--")],
    t_subs_extra=[dict(id="FB-260919", lo="第7回 演習レポート", student="伊藤 さくら", user="sakura.ito", ext="KU-2046", reviewer="--", st="nr", sec="", n=3, sub="2026/11/13 22:58", rev="--", ret="--")],
    t_comment="コメント", t_passage="該当箇所（生徒の提出物より）", t_recognised="読み取ったテキスト",
    t_reviewer_info="確認者情報", t_reviewer="確認者", t_auto_return="自動返却", t_off="オフ", t_sub_info="提出情報", t_student_name="生徒名", t_submitted="提出日時", t_file="ファイル",
    t_comments_h="コメント", t_drafts="下書き", t_criteria="観点",
    # review
    t_rev_title="確認して返却 ・ 山田 花子", t_rev_meta="11月11日 14:32 提出",
    t_rev_hidden="生徒には未公開", t_rev_left="提出物", t_rev_right="フィードバックの下書き",
    t_rev_right_n="3件 ・ 観点 6", t_rev_note_h="先生からのひとこと（任意）",
    t_rev_note="東京都を除いて再計算したところ、よく気づきました。②の点は次回の授業でも取り上げるので、自分の考えを用意しておいてください。",
    t_rev_edited="編集済み", t_rev_edit="編集", t_rev_drop="削除", t_rev_back="差し戻す", t_rev_send="承認して返却する",
    t_rev_count="3件のうち1件を編集しました",
    t_role_t="先生（BO）", t_role_s="生徒画面", t_role_aria="表示する役割",
    # Dashboard (GroupDashboard / StudentDashboard) with the AI Feedback overview fitted in
    t_dash_tabs=["グループダッシュボード", "生徒ダッシュボード", "リアルタイムダッシュボード", "AIダッシュボード"],
    t_f_book="ブック", t_apply="適用", t_dash_chips=["在籍: 在籍中", "期間: 有効", "AIフィードバック 開始日: 2026/11/01 – 2026/11/30", "AIフィードバック 締切日: 2026/11/06 – 2026/11/30"], t_reset="初期設定に戻す",
    # the dashboard Filters panel: production's Enrollment status / Duration, plus the AI Feedback start and due date ranges (PM, 20 Sep)
    t_df_enroll="在籍状況", t_df_enroll_v="在籍中", t_df_dur="期間", t_df_dur_v="有効", t_df_fb="AIフィードバック",
    t_df_start="開始日", t_df_due="締切日", t_df_from="から", t_df_to="まで", t_df_start_v=("2026/11/01", "2026/11/30"), t_df_due_v=("2026/11/06", "2026/11/30"),
    t_df_help="開始日・締切日がこの範囲にあるAIフィードバックLOだけを表に残します",
    t_ai_solved="AIで解決した質問", t_ai_solved_n="1,284",
    t_ov=[("rateReview", "blue", "AIフィードバック 提出", "41", "/ 90", "3 LO ・ 30人", "T-Queue"),
          ("schedule", "orange", "確認待ち", "9", "", "先生の確認を待つ下書き", "T-Queue"),
          ("checkCircle", "green", "返却済み", "27", "", "うち自動返却 21", None),
          ("autorenew", "", "再提出", "4", "", "差し戻し 1 を含む", None)],
    t_dash_search="生徒名で検索", t_dash_modes=["トピックダッシュボード", "LOダッシュボード"], t_topic_lbl="トピック:",
    t_score_modes=["最新スコア", "最高スコア"], t_stu_name="生徒名",
    t_hl="注目", t_hl_title="クラスで紹介する例に選んだ提出", t_hl_action="クラスで紹介する", t_hl_only="注目のみ",
    t_lo_kv=["平均スコア", "完了率", "AIが回答した質問"], t_fb_kv=["提出", "確認待ち", "返却済み"],
    t_completed="完了", t_marking="採点中",
    t_matrix_help="スコアをクリックすると、その生徒のLOの提出一覧を表示します。AIフィードバックの状態をクリックすると「提出物の採点」で開きます。最新／最高スコアの切り替えはスコアのあるLOがあるときだけ使え、AIフィードバックのLOは常に最新の提出の状態を表示します。★は先生がクラスで紹介する例に選んだ提出で、選んだときの一言の理由が下に表示され、クリックするとその提出を開きます。右端の時計アイコンはその生徒の提出履歴（本番と同じ）です。",
    t_mx_los=[("第6回 演習レポート", "fb", ("30/30", "1", "28", "1")),
              ("第7回 演習レポート", "fb", ("12/30", "8", "3", "1")), ("第7週 週次リフレクション", "fb", ("21/30", "0", "21", "2")),
              ("第7回 類題演習（相関分析）", "prac", ("5/30", "7", "28 ・ 22"))],
    t_mx_students=[("山田 花子", [("fb", "ret", 3, "resub"), ("fb", "ir", 3, ""), ("fb", "ret", 2, "auto", "自分の言葉で問いを立てた"), ("prac", 2, 8, 10, 6, 0, (5, 6))]),
                   ("佐藤 太郎", [("fb", "nr", 3, "resub"), ("fb", "nr", 3, ""), ("fb", "ret", 2, "auto"), ("prac", 1, 4, 4, 3, 0)]),
                   ("鈴木 一郎", [("fb", "ret", 3, ""), ("fb", "nr", 3, ""), ("fb", "ret", 1, "auto"), ("prac", 0, 0, 0, 0, 0)]),
                   ("田中 美咲", [("fb", "ret", 3, "", "外れ値の扱いが的確"), ("fb", "ret", 3, "", "相関と因果を区別している"), ("fb", "ret", 2, "auto", "講義内容と結びつけた考察"), ("prac", 1, 6, 6, 6, 1)]),
                   ("高橋 健", [("fb", "ret", 3, ""), ("none",), ("fb", "ret", 2, "auto"), ("prac", 0, 0, 0, 0, 1)]),
                   ("伊藤 さくら", [("fb", "ret", 3, ""), ("fb", "nr", 3, ""), ("none",), ("prac", 1, 2, 6, 1, 0)]),
                   ("渡辺 大輝", [("fb", "back", 3, ""), ("none",), ("fb", "ret", 2, "auto"), ("prac", 0, 0, 0, 0, 0)])],
    t_no_scores="この表示にスコアのあるLOはありません", t_history="提出履歴",
    # Topic Dashboard (production's table: chapter / topic / average score / completion) plus the AI Feedback column
    t_tp_cols=["チャプター名", "トピック名", "平均スコア", "AIフィードバック ・ 類題演習", "完了"],
    t_tp_fb_lbl=["提出", "確認待ち", "返却済み"], t_tp_none="AIフィードバックのLOなし", t_tp_open="LOダッシュボードで開く",
    t_tp_help="トピック名をクリックすると、そのトピックのLOダッシュボード（生徒×LOの表）を表示します。平均スコアと完了は本番と同じ（スコアのあるLOの平均、トピックを完了した生徒数）。AIフィードバック列はそのトピックのフィードバックLOの提出・確認待ち・返却済みの件数と、先生がクラスで紹介する例に選んだ★の数、そして「インサイト」— 提出物と生成された下書きを観点に沿って読み、見落とし・良い傾向・紹介候補・提出状況のうち最も優先度の高いものをLLMが選んだ一言です。率は使いません。",
    t_ins_types={"miss": "見落とし", "good": "良い傾向", "pick": "紹介候補", "pace": "提出状況"},
    t_tp_ins={1: ("good", "外れ値の除外前後で相関係数を比べた下書きが 21/30件。第6回の狙いは届いています。"), 2: ("miss", "有意性の検定に進まない下書きが 8/12件 ・ 次回冒頭の候補"), 3: ("pick", "自分で問いを立てた振り返りが 4件 ・ クラスで紹介する候補（★2件は選択済み）")},
    t_tp_more="詳しく", t_tp_less="閉じる", t_tp_ins_lbl="インサイト", t_tp_search="チャプター名・トピック名で検索", t_tp_start="開始", t_tp_due="締切",
    t_tp_rows=[("第6回　データの整理と代表値", "6-1　度数分布とヒストグラム", 78, "30/30", None),
               ("第6回　データの整理と代表値", "6-2　代表値と散布度", 81, "29/30", ("第6回 演習レポート", "30/30", "1", "28", "1", "2026/10/30 09:00", "2026/11/06 23:59")),
               ("第7回　データの分析と仮説検定", "7-1　相関分析", 84, "11/30", ("第7回 演習レポート", "12/30", "8", "3", "1", "2026/11/06 09:00", "2026/11/13 23:59")),
               ("第7回　データの分析と仮説検定", "7-2　仮説検定", -1, "0/30", ("第7週 週次リフレクション", "21/30", "0", "21", "2", "2026/11/08 09:00", "2026/11/15 23:59")),
               ("第8回　回帰分析", "8-1　単回帰分析", -1, "0/30", None)],
    # Group Dashboard overview blocks (PRD C10.3a jobs A–C, B2 revision outcome, §1.6.4 rules)
    t_gd=dict(h="AIフィードバック ・ 今週の状況", sub="11月8日〜11月14日 ・ 対象 30人",
              b1_h="未提出", b1_rows=[("第7回 演習レポート", "18人", "高橋 健、渡辺 大輝、伊藤 さくら 他15人"), ("第7週 週次リフレクション", "9人", "伊藤 さくら 他8人")], b1_link="名簿で確認",
              b1_why="人数と名前のみ。提出率は使いません",
              b2_h="先生の確認待ち", b2_rows=[("第7回 演習レポート", "8件", "最も古いもの 3日前"), ("第6回 演習レポート", "1件", "再提出 ・ 2日前")], b2_link="確認する",
              b2_why="返却までの時間は、ここで止まっています",
              b3_h="今週のインサイト", b3_lo="第7回 演習レポート ・ 提出 12件とその下書き（返却済み 3）", b3_rank="優先 1 / 3 ・ 優先度はLLMが判断", b3_more_h="その他のインサイト",
              b3_more=[("good", "解釈のコメントで外れ値の扱いに触れた下書きが 5/12件。第6回の学びが残っています。"), ("pace", "未提出 18人。第6回は全員提出だったので、締切の周知より内容の難しさが理由の可能性があります。")], b3_line="有意性の検定の手順が最も多く指摘されています。次回の冒頭で取り上げる候補です。",
              b3_chips=[("統計処理", 8), ("解釈", 6), ("図表の見やすさ", 4)], b3_unit="件",
              b3_insight="12件のうち8件が、相関係数 r を求めたところで止まり、有意性の検定に進んでいません。そのうち3件は r ≈ 0.4 を因果の証拠として書いています。相関は「関係の強さ」、検定は「偶然ではないか」という別の問いだと次回の冒頭で一度に整理すると、両方に効きます。",
              b3_quotes=[("r = 0.42 なので、人口密度が高いほど大気汚染が進むといえる。", "佐藤 太郎 ・ 統計処理 / 解釈"), ("相関が確認できたため、仮説は正しいと判断した。", "鈴木 一郎 ・ 統計処理")],
              b3_gen="提出物と生成されたフィードバック（下書き）から、観点に沿って生成 ・ 返却前から表示 ・ 先生のみ ・ 根拠は下の件数と引用", b3_upd="更新 2026/11/14 21:05 ・ 新しい提出や下書きの編集があるたびに自動で更新", b3_open="この提出を開く",
              b4_h="フィードバックを活かした", b4_lo="第6回 演習レポート ・ 1回目 → 2回目", b4_rows=[("再提出した", "14人"), ("解消した指摘", "31 / 42件"), ("自分の言葉で書き直した", "12人")],
              b4_why="人数と件数のみ。下書き間のコメント数は比べません",
              b5_h="クラスで紹介する例", b5_rows=[("田中 美咲", "第6回 演習レポート", "外れ値の扱いが的確"), ("田中 美咲", "第7回 演習レポート", "相関と因果を区別している"),
                                                 ("山田 花子", "第7週 週次リフレクション", "自分の言葉で問いを立てた"), ("田中 美咲", "第7週 週次リフレクション", "講義内容と結びつけた考察")],
              b5_link="提出物の採点で開く", b5_open="この提出を開く", b5_why="理由は先生が「クラスで紹介する」を押すときに一言で入力します"),
    t_crit_h="観点別の指摘 ・ 第7回 演習レポート", t_crit_sub="下書き12件のうち、改善点のコメントが付いた割合",
    t_crit_rows=[("統計処理", 8), ("解釈", 6), ("図表の見やすさ", 4), ("論理構成", 3), ("Excelスキル", 2), ("生成AIリテラシー", 1)], t_crit_of=12,
    t_times="回",
    # Student Dashboard
    t_stu_list="生徒リスト",
    t_students=[("山田 花子", "3年 ・ KU-2041"), ("佐藤 太郎", "3年 ・ KU-2042"), ("鈴木 一郎", "3年 ・ KU-2043"), ("田中 美咲", "2年 ・ KU-2044"), ("高橋 健", "3年 ・ KU-2045")],
    t_ind_cols=["チャプター名", "トピック名", "学習日", "平均スコア", "完了"], t_sub_cols=["学習目標", "最終提出", "最新スコア", "最高スコア", "状態", "指摘された観点", ""],
    t_ind_rows=[("第6回　データの整理と代表値", "6-1　度数分布とヒストグラム", "2026/10/23", 85, "3/3", False, []),
                ("第6回　データの整理と代表値", "6-2　代表値と散布度", "2026/11/09", 80, "3/3", True,
                 [("第6回 講義動画", "2026/10/28", "comp", "comp"), ("第6回 確認クイズ", "2026/10/29", "8/10", "8/10"), ("第6回 演習レポート", "2026/11/09", "fb:ret", "resub")]),
                ("第7回　データの分析と仮説検定", "7-1　相関分析", "2026/11/14", 90, "3/4", True,
                 [("第7回 講義動画", "2026/11/08", "comp", "comp"), ("第7回 講義資料", "2026/11/08", "comp", "comp"), ("第7回 確認クイズ", "2026/11/10", "9/10", "9/10"), ("第7回 演習レポート", "2026/11/14", "fb:ir", "--"), ("第7回 類題演習（相関分析）", "2026/11/14", "prac", "prac_hi")]),
                ("第7回　データの分析と仮説検定", "7-2　仮説検定", "2026/11/15", -1, "1/2", True,
                 [("第7週 週次リフレクション", "2026/11/15", "fb:ret", "--"), ("第7回 仮説検定 演習問題", "--", "--", "--")]),
                ("第8回　回帰分析", "8-1　単回帰分析", "--", -1, "0/3", False, [])],
    t_resub_n="再提出 1回",
    # AI Feedback detail shown inside the LO rows (PM, 20 Sep: merged from a separate paper): per LO
    t_stu_det={"第7回 演習レポート": ("2026/11/14 09:12", "", "3", "1", "2", "", "統計処理 ・ 解釈", "", "確認する"),
               "第7週 週次リフレクション": ("2026/11/15 20:11", "2026/11/16 00:05", "2", "1", "1", "", "生成AIリテラシー", "自分の言葉で問いを立てた", "見る"),
               "第6回 演習レポート": ("2026/11/09 13:02", "2026/11/10 17:40", "3", "1", "2", "2", "統計処理 ・ 解釈（再提出で修正済み）", "", "見る")},
    t_stu_auto={"第7週 週次リフレクション"},
    t_stu_det_lbl={"sub": "提出", "ret": "返却", "cm": "コメント", "good": "良い点", "imp": "改善点", "fixed": "修正済み", "crit": "観点", "attempt": "2回目"},
    t_stu_fb_h="AIフィードバックの提出", t_stu_fb_sub="この生徒のAIフィードバックLOの提出と返却",
    t_stu_ov=[("rateReview", "blue", "提出", "3", "/ 3 LO", ""), ("checkCircle", "green", "返却済み", "2", "", "うち自動返却 1"), ("schedule", "orange", "確認待ち", "1", "", ""),
              ("autorenew", "", "再提出", "1", "回", "第6回 演習レポート"), ("description", "", "受けたコメント", "8", "", "良い点 3 ・ 改善点 5"), ("checks", "", "再提出で修正した指摘", "2", "/ 3", "第6回 1回目 → 2回目")],
    t_stu_fb_cols=["LO名", "状態", "提出日時", "返却日時", "コメント", ""],
    t_stu_fb_rows=[("第7回 演習レポート", "2026/11/14 09:12", "ir", "", "3", "--", "--", "確認する"),
                   ("第7週 週次リフレクション", "2026/11/15 20:11", "ret", "auto", "2", "--", "2026/11/16 00:05", "見る"),
                   ("第6回 演習レポート", "2026/11/09 13:02", "ret", "resub", "3", "2回目", "2026/11/10 17:40", "見る")],
    t_prof_h="観点別の傾向", t_prof_sub="返却済みコメントの観点ごとの内訳（良い点 ・ 改善点 ・ 再提出で修正）",
    t_prof_rows=[("統計処理", 0, 2, 1), ("解釈", 1, 1, 1), ("図表の見やすさ", 1, 0, 0), ("論理構成", 0, 1, 0), ("Excelスキル", 1, 0, 0), ("生成AIリテラシー", 0, 1, 0)],
    t_prof_lbl=("良い点", "改善点", "修正済み"),
    t_titles={"book": "BO — ブック管理（ブック詳細）", "dialog": "BO — LOを追加（AIフィードバック）", "created": "BO — 作成後のツリー",
              "courses": "BO — コース管理", "course": "BO — コース詳細（教材）", "cbook": "BO — 学習項目の公開期間",
              "mat": "BO — LO 内容（教材と提出条件）", "set": "BO — LO 設定", "queue": "BO — コース › 提出物の採点", "det": "BO — 提出状況 概要", "list": "BO — 提出一覧", "rev": "BO — 確認して返却",
              "dt": "BO — グループダッシュボード（トピック）", "dg": "BO — グループダッシュボード（LO）", "ds": "BO — 生徒ダッシュボード", "dai": "BO — AIダッシュボード"},
)
TEN = dict(
    t_lang="en", t_org="LMS 2.0",
    t_nav=["Dashboard", "AI Tutor", "Student", "Course", "Learning Material", "Lesson", "Calendar", "Notification", "Staff"],
    t_nav_sub=["Syllabus", "Study Plan Stats", "Content Bank"],
    t_user="HTN Admin (LMS 2.0)", t_user_sub="LMS 2.0 · Group (+6) · Tokyo", t_testing="FOR TESTING",
    t_bm="Book Management", t_book="Regional & Environmental Statistics — Textbook (2026)", t_pub="Published", t_unpub="Unpublished",
    t_topics="Topic(s)", t_add_chapter="Add chapter", t_add_topic="Add topic", t_add_lo="Add LO",
    t_ch6="Session 6 · Organising data and averages", t_ch7="Session 7 · Data analysis and hypothesis testing", t_ch8="Session 8 · Regression analysis",
    t_tp71="7-1 · Correlation analysis", t_tp72="7-2 · Hypothesis testing",
    t_los=[("Session 7 lecture video", "link", False), ("Session 7 lecture slides", "lo", False), ("Session 7 check-up quiz", "paper", False)],
    t_new_lo="Session 7 exercise report", t_snack="You have created a new LO successfully.", t_pub_snack="LO published. Students see it in their list from the start date.",
    t_dlg_title="Add Learning Objective", t_dlg_general="General Info", t_dlg_settings="Settings", t_dlg_select="Select LO Type",
    t_types=["Random Activity", "Learning Objective", "Flash Card", "Recording Assignment", "Practice Submission", "External Content"],
    t_type_fb="AI Feedback", t_new="NEW",
    t_f_name="Learning Objective", t_ph_name="Enter LO Name", t_f_ext="External LO ID", t_ph_ext="Alphanumeric characters only",
    t_f_desc="Assignment description (shown to students)",
    t_v_desc="Choose two variables from the Statistics Bureau's prefectural social indicators, compute the correlation coefficient in Excel and draw a scatter plot. Submit about two A4 pages covering your interpretation and the test of significance.",
    t_s_when="Availability and due date", t_f_start="Opens", t_v_start="6 Nov 2026, 09:00", t_f_due="Due", t_v_due="13 Nov 2026, 23:59",
    t_when_course="The start date, due date and resubmission deadline are set per course, under Course Management › Books › Learning Objectives Availability, for each course this book is assigned to. One book used by several courses can run on a different schedule in each.",
    t_when_link="Set the dates in Course Management",
    t_f_resub="Allow resubmission", t_v_resub="until 20 Nov 2026, 23:59", t_resub_note="Students can resubmit until the end date",
    t_s_how="How students submit", t_how=["File (PDF · Word · Excel · PowerPoint)", "Photos (several at once)", "Typed answer"],
    t_how_limit="2,000-character limit (tenant setting)",
    t_s_review="Teacher review", t_review_on="I review the feedback before it is returned",
    t_s_pre="AI feedback before submission", t_pre_on="Students can get AI feedback before they submit", t_pre_help="Students get AI feedback on a draft and can revise before submitting. It is not reviewed by the teacher and does not count as a submission. Unlimited until the due date (a tenant may cap it); the Student Dashboard shows each student's count.", t_set_pre_off="Off",
    t_review_body="The draft is written after the due date and stays hidden until you review, edit and return it. Students receive it as feedback from you.",
    t_review_off="Feedback is returned to students automatically after the due date, without a review step.",
    t_cancel="Cancel", t_confirm="Confirm",
    t_dlg_edit_title="Edit Learning Objective", t_type_fixed="The LO type cannot be changed after creation",
    t_lo_tabs=["Content", "Settings"], t_course_tabs=["Overview", "Submissions"], t_publish="Publish", t_edit="Edit settings", t_save="Save",
    t_set_gen=[("Type", "AI Feedback"), ("Learning Objective", "Session 7 exercise report"), ("External LO ID", "—"), ("Assignment description (shown to students)", "__desc__")],
    t_set_set=[("Availability and due date", "__course__"), ("Resubmission", "Allowed"),
               ("Teacher review", "On · the teacher reviews before it is returned"), ("AI feedback before submission", "On · unlimited drafts until the due date")],
    t_set_h_status="Publishing", t_set_status=[("Status", "__status__"), ("Created", "5 Nov 2026, 14:12 · HTN Admin"), ("Last updated", "5 Nov 2026, 14:40 · HTN Admin")],
    t_set_note="These are the values entered in the Add LO dialog. Edit settings reopens that dialog prefilled. The dates are set on the LO, in the course. The material and the criteria live on the Content tab.",
    t_set_course_lead="Set in Course Management, per course", t_edit_dates="Edit dates in Course Management",
    t_set_courses=[("Regional & Environmental Statistics (2026)", "2026/11/06, 09:00 — 2026/11/13, 23:59", "resubmission until 2026/11/20, 23:59"),
                   ("Regional & Environmental Statistics (2026 · Friday class)", "2026/11/07, 09:00 — 2026/11/14, 23:59", "resubmission until 2026/11/21, 23:59")],
    t_nav_course=["Course Management", "Study Plan Management", "Submission Grading"], t_toreview="Submission Grading", t_f_type="Type",
    t_course="Course", t_course_name="Regional & Environmental Statistics (2026)", t_view_subs="View submissions", t_edit_in_bm="Edit in Book Management",
    t_cm="Course Management", t_cm_search="Enter your keyword", t_cm_add="Add course", t_cm_cols=["Course Name", "Teaching Method", "Course Type", "Subject"],
    t_cm_rows=[("Regional & Environmental Statistics (2026)", "Group", "Lecture", "Statistics", True), ("Regional & Environmental Statistics (2026 · Friday class)", "Group", "Lecture", "Statistics", True),
               ("Social Research Methods (2026)", "Group", "Lecture", "Sociology", False), ("Introduction to Information Literacy", "Individual", "Seminar", "Informatics", False)],
    t_course2_name="Regional & Environmental Statistics (2026 · Friday class)",
    t_c_tabs=["Books", "Study Plan", "Lesson", "Student", "Class", "Settings"], t_c_books_h="Books", t_c_book_cols=["Book Name"],
    t_c_alert="Availability dates for each learning objective in a book can be set using specific dates. To begin configuring, open the book.",
    t_lo_av="Learning Objectives Availability", t_lo_av_edit="Edit Date", t_imp_exp="Import/Export",
    t_share="Share Access", t_share_qr="Share the QR code with students to join your class", t_share_code="Share this code with students to join your class",
    t_code="Code", t_download="Download", t_copy="Copy", t_copied="Code copied", t_close="Close", t_class_code="7QK4M2",
    t_share_row="Join by QR code",
    t_c_menu=["Edit", "Assign Books"],
    t_add_title="Add course", t_f_cname="Course Name", t_f_loc="Location", t_f_method="Teaching Method", t_f_ctype="Course Type", t_f_subj="Subject",
    t_f_adaptive="Adaptive", t_f_cbook="Book", t_loc_val="Tokyo", t_created_msg="Created successfully",
    t_new_course=("Regional & Environmental Statistics (2026 · Intensive class)", "Group", "Lecture", "Statistics"),
    t_stu_h="Student Info", t_stu_action="Action", t_stu_search="Enter student name", t_stu_filters=["Academic Year", "Class", "School", "Location"],
    t_stu_cols=["Student Name", "Academic Year", "Location", "Enrollment Date", "Class", "School"],
    t_join_qr="QR code", t_join_code="Code entered", t_join_manual="Added manually", t_join_by="Added by",
    t_join_help="Joined via tells apart students who joined by scanning the QR code or entering the code from students a teacher added manually. Both see the course's learning objectives from their start dates.",
    t_stu_rows=[("Hanako Yamada", "KU-2041", "2026", "Tokyo", "2026/10/01 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "qr", "2026/10/02 14:05"),
                ("Taro Sato", "KU-2042", "2026", "Tokyo", "2026/10/01 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "code", "2026/10/02 14:11"),
                ("Ichiro Suzuki", "KU-2043", "2026", "Tokyo", "2026/10/01 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "manual", "HTN Admin · 2026/09/28"),
                ("Misaki Tanaka", "KU-2044", "2026", "Tokyo", "2026/10/01 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "qr", "2026/10/02 14:06"),
                ("Ken Takahashi", "KU-2045", "2026", "Tokyo", "2026/10/01 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "manual", "HTN Admin · 2026/09/28"),
                ("Sakura Ito", "KU-2046", "2026", "Tokyo", "2026/10/09 - 2027/03/31", "Thursday class", "Kindai University", "2026 Standard", "qr", "2026/10/09 13:58"),
                ("Daisuke Watanabe", "KU-2047", "2026", "Tokyo", "2026/10/09 - 2027/03/31", "—", "Kindai University", "—", "code", "2026/10/09 21:40")],
    t_av_cols=["Chapter Name", "Topic Name", "LO Name", "Start Date", "End Date", "Resubmission Due"], t_av_ph="yyyy/mm/dd, hh:mm", t_av_none="—", t_av_off="Off",
    t_av_saved="Learning Objectives Availability is updated successfully",
    t_av_shared="This book is assigned to 2 courses (Thursday and Friday classes). Availability is set per course.",
    t_av_source="Start and end dates are the study plan's data: dates saved here are written to the study plan, and dates changed in Study Plan Management show here.",
    t_av_nodates="No window set · shown to students from the moment it is published, until dates are entered",
    t_ext_action="Extend due date", t_ext_title="Extend due date", t_ext_v2="V2 proposal", t_ext_lead="Changes the due date for this student only. The course's dates (Learning Objectives Availability) stay as they are.",
    t_ext_cols=["Learning Objective", "Course window", "This student's end date"], t_ext_plus="+7 days", t_ext_saved="Due date extended for {name}", t_ext_chip="Due date extended",
    t_av_fb_help="An AI Feedback LO appears in the student's To-do on its start date; students can submit and replace their work until the end date (the due date), and the teacher reviews after it. Resubmission Due exists only for LOs that allow resubmission.",
    t_av_rows=[("Session 6 · Organising data and averages", [("6-1 · Frequency tables and histograms", [("Session 6 lecture video", "link", "2026/10/30, 09:00", "", None), ("Session 6 lecture slides", "lo", "2026/10/30, 09:00", "", None)]),
                                                                ("6-2 · Averages and dispersion", [("Session 6 check-up quiz", "paper", "2026/10/30, 09:00", "", None), ("Session 6 exercise report", "fb", "2026/10/30, 09:00", "2026/11/06, 23:59", "2026/11/13, 23:59")])]),
               ("Session 7 · Data analysis and hypothesis testing", [("7-1 · Correlation analysis", [("Session 7 lecture video", "link", "2026/11/06, 09:00", "", None), ("Session 7 lecture slides", "lo", "2026/11/06, 09:00", "", None), ("Session 7 check-up quiz", "paper", "2026/11/06, 09:00", "", None),
                                                                                                    ("Session 7 exercise report", "fb", "2026/11/06, 09:00", "2026/11/13, 23:59", "2026/11/20, 23:59"), ("Session 7 similar-questions practice (correlation)", "prac", "", "", None)]),
                                                                    ("7-2 · Hypothesis testing", [("Week 7 weekly reflection", "fb", "2026/11/08, 09:00", "2026/11/15, 23:59", "off")])]),
               ("Session 8 · Regression analysis", [("8-1 · Simple regression", [("Session 8 lecture slides", "lo", "2026/11/20, 09:00", "", None), ("Session 8 exercise report", "fb", "2026/11/20, 09:00", "2026/11/27, 23:59", "off"), ("Session 9 exercise report (added)", "fb", "", "", "off")])])],
    t_queue_sub="Submissions waiting on you. AI Feedback drafts queue here until you review them, alongside manual grading.",
    t_queue_cols=["LO", "Course", "Due", "Submitted", "Waiting for you", "Returned", ""], t_open="Open", t_f_course="Course", t_filters="Filters",
    t_queue=[("Session 7 exercise report", "13 Nov, 23:59", "12 / 30", "12", "9"), ("Week 7 weekly reflection", "15 Nov, 23:59", "21 / 30", "0", "21"),
             ("Session 6 exercise report", "6 Nov, 23:59", "30 / 30", "0", "30")],
    t_s_mat="Material for this assignment", t_mat_note="The comment criteria are generated from what you upload.",
    t_drop="Drag and drop a file, or choose one", t_drop_types="PDF · Word · PNG · JPG",
    t_file1="Session7_assignment_brief.pdf", t_file2="Marking_criteria_2026.docx",
    t_extracted="Generated automatically on upload",
    t_add="Add",
    t_items_h="Evaluation items", t_items_note="The items the teacher enters become the rubric's criteria one to one. The AI never merges or drops an item.",
    t_items=[("Excel skills", False), ("Clarity of charts", False), ("Statistical processing", True), ("Interpretation", True), ("Logical structure", False), ("Generative-AI literacy", False)],
    t_items_key="Key", t_items_add="Add item", t_gen_items="Generate rubric from items", t_rub_ver="6 criteria · version 1", t_items_src="Entered by teacher",
    t_s_level="AI answer level", t_level_help="Applies to the feedback and to Ask AI. The tenant cap is 2.",
    t_levels=[("0", "Ask back only", "No answers, results or finished text; questions that make the student think"), ("1", "Hints and where to look", "What to re-check and where in the materials to read"), ("2", "A pattern on another topic", "A worked example of the same shape on a different topic"), ("3", "Full explanation", "Explains the method (not selectable under the cap)")],
    t_set_level=("AI answer level", "1 · Hints and where to look (tenant cap 2)"),
    t_vd={"flag": "✓ Needs work", "ok": "― No issue", "na": "― Not judged"}, f_cov_h="Verdict per criterion", f_cov="Every one of the 6 criteria has a verdict and a comment",
    t_stu_ver={"Session 7 exercise report": "v2 · 16 Nov 14:02 · 4 questions · 2 draft checks"}, t_stu_ver_lbl="Versions",
    t_due_seg=["All", "Due this week", "Overdue"], t_due_col="Due",
    ad_x_shape_h="Shape", ad_x_shapes=[("Chat and feedback", ["User ID", "Student Name", "Class", "Title", "Subject", "Question", "Chat"]), ("Results per criterion", ["User ID", "Student Name", "LO", "Version", "Criterion", "Verdict", "Comment", "Rubric version"]), ("Usage", ["User ID", "Student Name", "LO", "Draft checks", "Versions", "Questions", "First", "Latest"])],
    ad_x_dict="Data dictionary (column definitions) included · period, filters and rubric version stamped in the file",
    t_dis="Dismiss", t_dis_reasons=["Not an issue", "Too strict", "Wrong criterion", "Wrong location"], t_dis_tag="Dismissed · ", t_missed="Add a missed issue", t_missed_h="Add a missed issue",
    t_missed_passage="Passage (select in the submission)", t_missed_passage_v="which gave a p-value of 0.03. The null hypothesis is therefore rejected", t_missed_crit="Criterion", t_missed_crit_v="Statistical processing", t_missed_note="Note", t_missed_note_v="T.TEST tests a difference of means; point out that the significance of a correlation needs a test of no correlation",
    t_added_tag="Added by teacher", t_pend_h="Criteria changes (pending)", t_pend_line="Dismissals and added issues are kept as candidate criteria changes. Approving them makes the rubric version 2, used for every generation from then on. Comments already written do not change.", t_pend_approve="Approve changes (v2)", t_pend_n="",
    a_formats=["PDF", "Word", "Excel (.xlsx)", "PowerPoint (.pptx)", "Photos (several)"], a_formats_note="The same formats can be submitted from a PC browser",
    t_lib_tab="Reference library", t_lib_h="Course reference library", t_lib_note="Material the AI Feedback grounds its comments in (page and line references) and checks quotes against (character by character). An LO picks from this list.",
    t_lib_files=[("Textbook, chapters 1–15 (page / line index)", "PDF · 312 pages · indexed", "book", True, True), ("Session 7 slides.pdf", "24 pages · indexed", "pdf", True, False), ("Session 8 slides.pdf", "28 pages · indexed", "pdf", True, False), ("Report-writing guide (faculty)", "PDF · 9 pages · indexed", "pdf", True, True)],
    t_lib_ground="Grounding", t_lib_quote="Quote check", t_lib_add="Add material", t_lib_cols=["Material", "Status", "Grounding", "Quote check"], t_lib_rights="Loading the textbook text needs the publisher's permission first (not confirmed)",
    t_imp_h="Bulk import of submissions (teacher-only mode)", t_imp_sub="Students do not use Manabie. Staff or the teacher upload the reports exported from the external LMS in one batch; the teacher reviews the AI's findings.",
    t_imp_batch="Batch name", t_imp_batch_v="Civil Law · Report 3 · return 10 Nov", t_imp_drop="Drop a ZIP (PDF / Word) or an XLSX / CSV (one row per report)", t_imp_files=[("minpo_r03_batch1.zip", "48 files · 112 MB"), ("minpo_r03_list.csv", "50 rows")],
    t_imp_map_h="Field mapping", t_imp_map=[("External ID (KULeD ID)", "student_id", "required"), ("Submission time", "submitted_at", "required"), ("Return due date", "due_at", "required"), ("Answers 1–4", "answer_1 … answer_4", "required"), ("Past grade", "grade", "optional"), ("Past comment", "comment", "optional")],
    t_imp_anon="Names and student numbers are dropped on import; only the external ID is kept. Nothing reaches students.", t_imp_counts=[("Reports", "50"), ("Questions", "4 per report"), ("Unreadable files", "1")], t_imp_auto="The AI check starts right after import and the batch is queued by return due date", t_imp_start="Import and start the check", t_imp_unread="Unreadable: minpo_r03_031.docx (corrupt)",
    a_t_task="Task", a_t_title="Bus services and library visits", a_t_goal="Learning goal: equalise the conditions before drawing a conclusion", a_t_q="Districts with more buses have more library visits. What can we conclude?",
    a_t_cols=["District", "Population", "Buses per day", "Library visits per month"], a_t_rows=[("A", "50,000", "120", "6,000"), ("B", "30,000", "60", "3,300"), ("C", "20,000", "20", "2,000")],
    a_t_think="The part you think through yourself: which conditions must be equal before the numbers can be compared", a_level_chip="Ask-back only (no answers)",
    a_views_h="No idea yet? Start from one of the viewpoints your teacher prepared", a_views=["Put one observation into words", "Line up the periods of the visit counts and the bus timetable", "Suspect another cause (population, tourism)"], a_lock_first="Locking the first idea starts the dialogue. It cannot be changed afterwards.", a_hist_h="Your record after submitting", a_hist_rating_h="Your teacher's rating (shared with you)", a_hist_rating="Give evidence · level 2 — \"saw for yourself at T4 that the conditions had to be lined up\"", a_hist_note="Your first idea, the dialogue, the revision and the reflection are kept per task and you can re-read them any time. A teacher's rating appears only if the teacher chose to share it. Other students' records are never visible.", a_rate_reviewer="Reviewer", a_rate_reviewer_v="Masayoshi Yasumoto · 16 Nov 2026, 14:20 (stamped automatically)",
    a_idea_h="First idea", a_idea_note="What you write here is kept as written. After the dialogue you compare it with your revised explanation.", a_idea_v="More buses means more library use, so adding buses would raise visits.", a_idea_lock="Lock this idea and start the dialogue", a_idea_locked="Locked first idea",
    a_moves=[("1", "Frame the task"), ("2", "Give evidence"), ("3", "Consider another view"), ("4", "Revise the explanation")],
    a_chat=[("u", "More buses means more library use, so adding buses would raise visits.", "1"), ("a", "Which numbers did you compare? Among the conditions that differ by district, which might also affect visits?", "1"), ("u", "Population differs. Per 1,000 residents it is 120, 110 and 100 visits, a different trend from the totals.", "2"), ("a", "Good catch. Can you separate what this comparison shows from what you have not yet checked?", "3"), ("u", "Just tell me the answer.", "3"), ("a", "I can't give the answer, but I can name what to check. Besides population, which other condition differs between the districts?", "3")],
    a_chat_ph="Write what you are thinking…", a_chat_hint="\"Just tell me the answer\" and \"assume I'm right\" get a question about conditions and evidence, never the answer.", a_to_revise="Revise my explanation",
    a_rev_h="Revised explanation", a_rev_v="Visit counts alone cannot show that bus services are the cause. Population has to be equalised first, and non-transport differences between the districts have not been checked.", a_ref_h="Reflection: what changed from the first idea, and what cannot be claimed yet", a_ref_v="I had decided from the totals alone. Per 1,000 residents the gap is small, and whether buses are the cause cannot be said yet.",
    a_submit="Submit", a_submitted="Submitted · reflected", a_saved_note="The first idea, the dialogue, the revision and the reflection are stored under this task's ID (prompt version v5 and the model version logged)",
    a_rate_title="Rating (teacher)", a_rate_crumb="Submission Grading", a_rate_student="Student", a_rate_student_v="S-2041 (name hidden)", a_rate_task="Task", a_rate_ver="Criteria version", a_rate_ver_v="v1 (30 Oct 2026)", a_rate_prompt="Prompt / model", a_rate_prompt_v="v5 / gemini-3.8-flash",
    a_rate_first="First idea", a_rate_revised="Revised explanation", a_rate_turns="Dialogue (tick the turns you cite as evidence)", a_rate_crit_h="Rating per criterion", a_crit=["Making the question concrete", "Evidence-backed explanation", "Considering another view", "Revising one's thinking"],
    a_levels=["Unrated", "1", "2", "3"], a_rate_reason="Reason (cite the turn numbers)", a_rate_reason_v="Noticed in T2 that population must be equalised, and in T4 separated what cannot yet be claimed.", a_rate_share="Share this rating with the student", a_rate_save="Save", a_rate_note="Unrated is aggregated apart from zero. Every rating is stamped with the criteria version and the evidence turn IDs.",
    a_titles={"idea": "Ask-back — first idea", "dlg": "Ask-back — dialogue", "rev": "Ask-back — revision and reflection", "rate": "BO — rating an ask-back task"},
    t_s_crit="Comment criteria (rubric)",
    t_crit_note="The AI feedback before submission and the returned feedback both follow these criteria.",
    t_rubric_h="Rubric",
    t_rubric=[("Excel skills", "Computes the correlation coefficient correctly with functions and formulas"), ("Clarity of charts", "A scatter plot with labelled axes, units and a title"),
              ("Statistical processing", "Shows the coefficient and the test of significance in the right order"), ("Interpretation", "Interprets the result while distinguishing correlation from causation"),
              ("Logical structure", "Purpose, method, results and discussion follow in sequence"), ("Generative-AI literacy", "Handles any use of generative AI appropriately and writes in their own words")],
    t_regen="Regenerate", t_edit_rubric="Edit", t_preview="Preview what the student sees",
    t_copy_btn="Copy comments as plain text", t_copy_h="Comment to paste into the external LMS (plain text)", t_copy_note="The comments you have not dismissed, numbered by question. No markup, no symbols, no mention of AI. Paste it as it is or edit it first; the copy, and whether it was edited before pasting, is logged.", t_copied_txt="Copied · logged (as is)", t_copy_close="Close",
    t_rev_prev="Previous submission", t_rev_next="Next submission", t_rev_pos="3 / 5", t_rev_pos_ctx="in the list's order · Not Reviewed first",
    t_rev_more=["This student's submission history", "Download the original file", "Regenerate the draft", "Preview what the student sees"], t_rev_more_title="More actions",
    t_s_status="Submissions", t_st1="Submitted", t_st1_n="12 / 30", t_st1_s="12 of 30 students have submitted",
    t_st2="Not Reviewed", t_st2_n="8", t_st2_s="Drafts are ready. Review them and return", t_st3="Returned", t_st3_n="3 / 30", t_st3_s="Returned to 3 of 30 students",
    t_open_list="Review (8)",
    t_s_sum="Settings", t_sum=[("Window (course)", "6 Nov 09:00 — 13 Nov 23:59 · Regional & Environmental Statistics (2026)"), ("Resubmission", "Allowed · until 20 Nov 23:59 (course)"),
                               ("Submission", "File · Photos · Typed"), ("Teacher review", "On — before it is returned")],
    t_cols=["Student", "Submitted", "Status", ""], t_bulk="Bulk Action", t_bulk_note="Reading them first is the safer habit",
    t_rows=[("Hanako Yamada", "11 Nov, 14:32", "wait", "Waiting for you"), ("Taro Sato", "11 Nov, 18:05", "wait", "Waiting for you"),
            ("Ichiro Suzuki", "12 Nov, 08:12", "wait", "Waiting for you"), ("Misaki Tanaka", "12 Nov, 21:40", "done", "Returned"),
            ("Ken Takahashi", "—", "none", "Not submitted")],
    t_review_btn="Review", t_view="View", t_rows_of="1-5 of 30", t_rows_pp="Rows per page:",
    t_sg_invalid="Invalid Markers", t_sg_invalid_title="Production control: exports the list of markers whose assignment is no longer valid (not part of AI Feedback)", t_sg_tabs=["Submissions", "Learning Objectives"], t_sg_search="Enter Submission ID, Student Name or LO Name", t_applied="You filter by", t_lo_type="LO Type", t_all="All",
    t_f_status="Status", t_hl_applied="Highlighted: yes", t_hl_f_help="Only submissions the teacher chose to show the class",
    t_status={"nr": ("Not Reviewed", "st-default"), "ir": ("In Review", "st-warning"), "ret": ("Returned", "st-success"), "back": ("Sent Back", "st-error")},
    t_sec={"auto": "Auto-returned", "resub": "Resubmitted"},
    t_sg_cols=["Submission ID", "LO Name", "Student Name", "Username", "Ext. ID", "Course", "Book", "Reviewer", "Status", "Comments", "Submitted", "Reviewed Date", "Returned Date", "Due"],
    t_sg_cols_lo=["Submission ID", "Student Name", "Username", "Ext. ID", "Reviewer", "Status", "Comments", "Submitted", "Reviewed Date", "Returned Date", "Due"],
    t_teacher="Masayoshi Yasumoto",
    t_subs=[dict(id="FB-260911", lo="Session 7 exercise report", student="Hanako Yamada", user="hanako.yamada", ext="KU-2041", reviewer="Masayoshi Yasumoto", st="ir", sec="", n=3, sub="2026/11/14, 09:12", rev="--", ret="--"),
            dict(id="FB-260912", lo="Session 7 exercise report", student="Taro Sato", user="taro.sato", ext="KU-2042", reviewer="--", st="nr", sec="", n=3, sub="2026/11/11, 18:05", rev="--", ret="--"),
            dict(id="FB-260913", lo="Session 7 exercise report", student="Ichiro Suzuki", user="ichiro.suzuki", ext="KU-2043", reviewer="--", st="nr", sec="", n=3, sub="2026/11/12, 08:12", rev="--", ret="--"),
            dict(id="FB-260914", lo="Session 7 exercise report", student="Misaki Tanaka", user="misaki.tanaka", ext="KU-2044", reviewer="Masayoshi Yasumoto", st="ret", sec="", n=3, sub="2026/11/12, 21:40", rev="2026/11/14, 10:05", ret="2026/11/14, 10:05", hl=True),
            dict(id="FB-260915", lo="Week 7 weekly reflection", student="Hanako Yamada", user="hanako.yamada", ext="KU-2041", reviewer="--", st="ret", sec="auto", n=2, sub="2026/11/15, 20:11", rev="--", ret="2026/11/16, 00:05", hl=True),
            dict(id="FB-260916", lo="Week 7 weekly reflection", student="Ken Takahashi", user="ken.takahashi", ext="KU-2045", reviewer="--", st="ret", sec="auto", n=2, sub="2026/11/15, 22:47", rev="--", ret="2026/11/16, 00:05"),
            dict(id="FB-260917", lo="Session 6 exercise report", student="Taro Sato", user="taro.sato", ext="KU-2042", reviewer="Masayoshi Yasumoto", st="back", sec="", n=3, sub="2026/11/04, 17:20", rev="2026/11/07, 09:30", ret="--"),
            dict(id="FB-260918", lo="Session 6 exercise report", student="Taro Sato", user="taro.sato", ext="KU-2042", reviewer="--", st="nr", sec="resub", n=3, sub="2026/11/09, 13:02", rev="--", ret="--")],
    t_subs_extra=[dict(id="FB-260919", lo="Session 7 exercise report", student="Sakura Ito", user="sakura.ito", ext="KU-2046", reviewer="--", st="nr", sec="", n=3, sub="2026/11/13, 22:58", rev="--", ret="--")],
    t_comment="Comment", t_passage="The passage it refers to (from the submission)", t_recognised="Recognised text",
    t_reviewer_info="Reviewer Info", t_reviewer="Reviewer", t_auto_return="Auto-return", t_off="Off", t_sub_info="Submission Info", t_student_name="Student Name", t_submitted="Submitted", t_file="File",
    t_comments_h="Comments", t_drafts="Drafts", t_criteria="Criteria",
    t_rev_title="Review and return · Hanako Yamada", t_rev_meta="submitted 11 Nov, 14:32",
    t_rev_hidden="Not visible to the student", t_rev_left="Submission", t_rev_right="Draft feedback",
    t_rev_right_n="3 comments · 6 criteria", t_rev_note_h="A word from you (optional)",
    t_rev_note="Good catch recalculating without Tokyo. We will come back to point ② in the next class, so have your own view ready.",
    t_rev_edited="Edited", t_rev_edit="Edit", t_rev_drop="Delete", t_rev_back="Send back", t_rev_send="Approve and return",
    t_rev_count="1 of 3 comments edited",
    t_role_t="Teacher (BO)", t_role_s="Student", t_role_aria="Role shown",
    t_dash_tabs=["Group Dashboard", "Student Dashboard", "Real Time Dashboard", "AI Dashboard"],
    t_f_book="Book", t_apply="Apply", t_dash_chips=["Enrollment: Enrolled", "Duration: Active", "AI Feedback start: 1 Nov – 30 Nov 2026", "AI Feedback due: 6 Nov – 30 Nov 2026"], t_reset="Reset to default",
    t_df_enroll="Enrollment status", t_df_enroll_v="Enrolled", t_df_dur="Duration", t_df_dur_v="Active", t_df_fb="AI Feedback",
    t_df_start="Start date", t_df_due="Due date", t_df_from="From", t_df_to="To", t_df_start_v=("1 Nov 2026", "30 Nov 2026"), t_df_due_v=("6 Nov 2026", "30 Nov 2026"),
    t_df_help="Keeps only the AI Feedback LOs whose start or due date falls in the range",
    t_ai_solved="Questions Solved via AI", t_ai_solved_n="1,284",
    t_ov=[("rateReview", "blue", "AI Feedback submissions", "41", "/ 90", "3 LOs · 30 students", "T-Queue"),
          ("schedule", "orange", "Waiting for review", "9", "", "drafts waiting on a teacher", "T-Queue"),
          ("checkCircle", "green", "Returned", "27", "", "21 of them auto-returned", None),
          ("autorenew", "", "Resubmissions", "4", "", "including 1 sent back", None)],
    t_dash_search="Search by Student Name", t_dash_modes=["Topic Dashboard", "LO Dashboard"], t_topic_lbl="Topic:",
    t_score_modes=["Latest Score", "Highest Score"], t_stu_name="Student Name",
    t_hl="Highlighted", t_hl_title="Chosen as an example to show the class", t_hl_action="Highlight for class", t_hl_only="Highlighted only",
    t_lo_kv=["Avg. Score", "Comp. Rate", "AI-answered questions"], t_fb_kv=["Submitted", "Waiting", "Returned"],
    t_completed="Completed", t_marking="Marking",
    t_matrix_help="You may click the score to view the list of submissions made by the student for the learning objective. Click an AI Feedback status to open it in Submission Grading. Latest / Highest Score is available only when a scored LO is in view; an AI Feedback LO always shows the status of the latest submission. ★ marks a submission the teacher chose to show the class, with the few-word reason typed when highlighting it; that cell opens the submission. The clock icon at the right of a cell is production's Submission history for that student.",
    t_mx_los=[("Session 6 exercise report", "fb", ("30/30", "1", "28", "1")),
              ("Session 7 exercise report", "fb", ("12/30", "8", "3", "1")), ("Week 7 weekly reflection", "fb", ("21/30", "0", "21", "2")),
              ("Session 7 similar-questions practice (correlation)", "prac", ("5/30", "7", "28 · 22"))],
    t_mx_students=[("Hanako Yamada", [("fb", "ret", 3, "resub"), ("fb", "ir", 3, ""), ("fb", "ret", 2, "auto", "Asked a question of her own"), ('prac', 2, 8, 10, 6, 0, (5, 6))]),
                   ("Taro Sato", [("fb", "nr", 3, "resub"), ("fb", "nr", 3, ""), ("fb", "ret", 2, "auto"), ('prac', 1, 4, 4, 3, 0)]),
                   ("Ichiro Suzuki", [("fb", "ret", 3, ""), ("fb", "nr", 3, ""), ("fb", "ret", 1, "auto"), ('prac', 0, 0, 0, 0, 0)]),
                   ("Misaki Tanaka", [("fb", "ret", 3, "", "Handled the outlier well"), ("fb", "ret", 3, "", "Separates correlation from causation"), ("fb", "ret", 2, "auto", "Ties it back to the lecture"), ('prac', 1, 6, 6, 6, 1)]),
                   ("Ken Takahashi", [("fb", "ret", 3, ""), ("none",), ("fb", "ret", 2, "auto"), ('prac', 0, 0, 0, 0, 1)]),
                   ("Sakura Ito", [("fb", "ret", 3, ""), ("fb", "nr", 3, ""), ("none",), ('prac', 1, 2, 6, 1, 0)]),
                   ("Daiki Watanabe", [("fb", "back", 3, ""), ("none",), ("fb", "ret", 2, "auto"), ('prac', 0, 0, 0, 0, 0)])],
    t_no_scores="No scored LOs in this view", t_history="Submission history",
    t_tp_cols=["Chapter Name", "Topic Name", "Average Score", "AI Feedback · Practice", "Completion"],
    t_tp_fb_lbl=["Submitted", "Waiting", "Returned"], t_tp_none="No AI Feedback LO", t_tp_open="Open in the LO Dashboard",
    t_tp_help="Click a topic name to open its LO Dashboard (the student × LO matrix). Average Score and Completion are production's: the average over the topic's scored LOs and the number of students who completed the topic. The AI Feedback column shows the topic's feedback LO with its submitted / waiting / returned counts, the ★ number of submissions the teacher chose to show the class, and “Insights” — one line read from the submissions and their draft feedback along the rubric: of what was missed, what is going well, what is worth showing and how submissions stand, the one the LLM ranks highest. Counts, never rates.",
    t_ins_types={"miss": "Missed", "good": "Going well", "pick": "Worth showing", "pace": "Submissions"},
    t_tp_ins={1: ("good", "21 of 30 drafts compare the correlation before and after removing the outlier — Session 6's point has landed."), 2: ("miss", "8 of 12 drafts never reach the test of significance · a candidate for the next lecture's opening"), 3: ("pick", "4 reflections ask a question of their own · candidates to show the class (★ 2 already chosen)")},
    t_tp_more="Details", t_tp_less="Close", t_tp_ins_lbl="Insights", t_tp_search="Search by Chapter Name or Topic Name", t_tp_start="Start", t_tp_due="Due",
    t_tp_rows=[("Session 6 · Organising data and averages", "6-1 · Frequency tables and histograms", 78, "30/30", None),
               ("Session 6 · Organising data and averages", "6-2 · Averages and dispersion", 81, "29/30", ("Session 6 exercise report", "30/30", "1", "28", "1", "30 Oct 2026, 09:00", "6 Nov 2026, 23:59")),
               ("Session 7 · Data analysis and hypothesis testing", "7-1 · Correlation analysis", 84, "11/30", ("Session 7 exercise report", "12/30", "8", "3", "1", "6 Nov 2026, 09:00", "13 Nov 2026, 23:59")),
               ("Session 7 · Data analysis and hypothesis testing", "7-2 · Hypothesis testing", -1, "0/30", ("Week 7 weekly reflection", "21/30", "0", "21", "2", "8 Nov 2026, 09:00", "15 Nov 2026, 23:59")),
               ("Session 8 · Regression analysis", "8-1 · Simple regression", -1, "0/30", None)],
    t_gd=dict(h="AI Feedback · this week", sub="8–14 Nov · 30 students",
              b1_h="Not submitted", b1_rows=[("Session 7 exercise report", "18", "Ken Takahashi, Daiki Watanabe, Sakura Ito and 15 more"), ("Week 7 weekly reflection", "9", "Sakura Ito and 8 more")], b1_link="See the roster",
              b1_why="Counts and names, never a rate",
              b2_h="Waiting on you", b2_rows=[("Session 7 exercise report", "8", "oldest 3 days ago"), ("Session 6 exercise report", "1", "resubmission · 2 days ago")], b2_link="Review",
              b2_why="Time to return stops here",
              b3_h="Insights this week", b3_lo="Session 7 exercise report · 12 submissions and their drafts (3 returned)", b3_rank="Priority 1 of 3 · ranked by the LLM", b3_more_h="Other insights",
              b3_more=[("good", "5 of 12 drafts mention the handling of the outlier in their interpretation — Session 6's lesson is holding."), ("pace", "18 not yet submitted. Session 6 had everyone in, so the cause is more likely the difficulty than the deadline.")], b3_line="The test-of-significance procedure is the most-flagged point. A candidate for the opening recap next lecture.",
              b3_chips=[("Statistical processing", 8), ("Interpretation", 6), ("Clarity of charts", 4)], b3_unit="",
              b3_insight="8 of the 12 drafts stop at the correlation coefficient and never reach the test of significance; 3 of those read r ≈ 0.4 as evidence of causation. Correlation answers “how strong is the relationship”, the test answers “could this be chance” — sorting the two questions apart at the start of the next lecture addresses both.",
              b3_quotes=[("r = 0.42, so higher population density can be said to cause more air pollution.", "Taro Sato · Statistics / Interpretation"), ("Since a correlation was confirmed, the hypothesis was judged correct.", "Ichiro Suzuki · Statistics")],
              b3_gen="Generated from the submissions and their draft feedback, along the rubric · available before anything is returned · teacher only · grounded in the counts and quotes below", b3_upd="Updated 14 Nov 2026, 21:05 · refreshes itself whenever a submission or a draft changes", b3_open="Open this submission",
              b4_h="Acted on the feedback", b4_lo="Session 6 exercise report · draft 1 → 2", b4_rows=[("Resubmitted", "14 students"), ("Points resolved", "31 / 42"), ("Rewrote in their own words", "12 students")],
              b4_why="Counts only; comment counts are never compared across drafts",
              b5_h="Highlighted for class", b5_rows=[("Misaki Tanaka", "Session 6 exercise report", "Handled the outlier well"), ("Misaki Tanaka", "Session 7 exercise report", "Separates correlation from causation"),
                                                     ("Hanako Yamada", "Week 7 weekly reflection", "Asked a question of her own"), ("Misaki Tanaka", "Week 7 weekly reflection", "Ties it back to the lecture")],
              b5_link="Open in Submission Grading", b5_open="Open this submission", b5_why="The reason is a few words the teacher types when pressing Highlight for class"),
    t_crit_h="Comments by criterion · Session 7 exercise report", t_crit_sub="Share of the 12 drafts with an improvement comment on each criterion",
    t_crit_rows=[("Statistical processing", 8), ("Interpretation", 6), ("Clarity of charts", 4), ("Logical structure", 3), ("Excel skills", 2), ("Generative-AI literacy", 1)], t_crit_of=12,
    t_times="×",
    t_stu_list="Student List",
    t_students=[("Hanako Yamada", "Year 3 · KU-2041"), ("Taro Sato", "Year 3 · KU-2042"), ("Ichiro Suzuki", "Year 3 · KU-2043"), ("Misaki Tanaka", "Year 2 · KU-2044"), ("Ken Takahashi", "Year 3 · KU-2045")],
    t_ind_cols=["Chapter Name", "Topic Name", "Study Date", "Average Score", "Completion"], t_sub_cols=["Learning Objective", "Latest Submission", "Latest Score", "Highest Score", "Status", "Flagged criteria", ""],
    t_ind_rows=[("Session 6 · Organising data and averages", "6-1 · Frequency tables and histograms", "2026/10/23", 85, "3/3", False, []),
                ("Session 6 · Organising data and averages", "6-2 · Averages and dispersion", "2026/11/09", 80, "3/3", True,
                 [("Session 6 lecture video", "2026/10/28", "comp", "comp"), ("Session 6 check-up quiz", "2026/10/29", "8/10", "8/10"), ("Session 6 exercise report", "2026/11/09", "fb:ret", "resub")]),
                ("Session 7 · Data analysis and hypothesis testing", "7-1 · Correlation analysis", "2026/11/14", 90, "3/4", True,
                 [("Session 7 lecture video", "2026/11/08", "comp", "comp"), ("Session 7 lecture slides", "2026/11/08", "comp", "comp"), ("Session 7 check-up quiz", "2026/11/10", "9/10", "9/10"), ("Session 7 exercise report", "2026/11/14", "fb:ir", "--"), ("Session 7 similar-questions practice (correlation)", "2026/11/14", "prac", "prac_hi")]),
                ("Session 7 · Data analysis and hypothesis testing", "7-2 · Hypothesis testing", "2026/11/15", -1, "1/2", True,
                 [("Week 7 weekly reflection", "2026/11/15", "fb:ret", "--"), ("Session 7 hypothesis-testing exercises", "--", "--", "--")]),
                ("Session 8 · Regression analysis", "8-1 · Simple regression", "--", -1, "0/3", False, [])],
    t_resub_n="1 resubmission",
    t_stu_det={"Session 7 exercise report": ("14 Nov 2026, 09:12", "", "3", "1", "2", "", "Statistics · Interpretation", "", "Review"),
               "Week 7 weekly reflection": ("15 Nov 2026, 20:11", "16 Nov 2026, 00:05", "2", "1", "1", "", "Generative-AI literacy", "Asked a question of her own", "View"),
               "Session 6 exercise report": ("9 Nov 2026, 13:02", "10 Nov 2026, 17:40", "3", "1", "2", "2", "Statistics · Interpretation (fixed on resubmission)", "", "View")},
    t_stu_auto={"Week 7 weekly reflection"},
    t_stu_det_lbl={"sub": "Submitted", "ret": "Returned", "cm": "Comments", "good": "strengths", "imp": "to improve", "fixed": "fixed", "crit": "Criteria", "attempt": "2nd attempt"},
    t_stu_fb_h="AI Feedback submissions", t_stu_fb_sub="This student's AI Feedback LOs: submissions and returns",
    t_stu_ov=[("rateReview", "blue", "Submitted", "3", "/ 3 LOs", ""), ("checkCircle", "green", "Returned", "2", "", "1 of them auto-returned"), ("schedule", "orange", "Waiting for review", "1", "", ""),
              ("autorenew", "", "Resubmissions", "1", "", "Session 6 exercise report"), ("description", "", "Comments received", "8", "", "3 strengths · 5 to improve"), ("checks", "", "Points fixed on resubmission", "2", "/ 3", "Session 6, draft 1 → 2")],
    t_stu_fb_cols=["LO Name", "Status", "Submitted", "Returned Date", "Comments", ""],
    t_stu_fb_rows=[("Session 7 exercise report", "2026/11/14, 09:12", "ir", "", "3", "--", "--", "Review"),
                   ("Week 7 weekly reflection", "2026/11/15, 20:11", "ret", "auto", "2", "--", "2026/11/16, 00:05", "View"),
                   ("Session 6 exercise report", "2026/11/09, 13:02", "ret", "resub", "3", "2nd", "2026/11/10, 17:40", "View")],
    t_prof_h="By criterion", t_prof_sub="Returned comments for this student, per criterion (strengths · to improve · fixed on resubmission)",
    t_prof_rows=[("Statistical processing", 0, 2, 1), ("Interpretation", 1, 1, 1), ("Clarity of charts", 1, 0, 0), ("Logical structure", 0, 1, 0), ("Excel skills", 1, 0, 0), ("Generative-AI literacy", 0, 1, 0)],
    t_prof_lbl=("Strengths", "To improve", "Fixed"),
    t_titles={"book": "BO — Book Management (book detail)", "dialog": "BO — Add LO (AI Feedback)", "created": "BO — Tree after creating",
              "courses": "BO — Course Management", "course": "BO — Course detail (Books)", "cbook": "BO — Learning Objectives Availability",
              "mat": "BO — LO content (material, items, rubric)", "set": "BO — LO settings", "queue": "BO — Course › Submission Grading", "det": "BO — Submissions overview", "list": "BO — Submissions", "rev": "BO — Review and return",
              "dt": "BO — Group Dashboard (Topic)", "dg": "BO — Group Dashboard (LO)", "ds": "BO — Student Dashboard", "dai": "BO — AI Dashboard"},
)
JA.update(TJA); EN.update(TEN)

TSCREENS = ["T-Book", "T-Dialog", "T-Material", "T-Settings", "T-Courses", "T-Course", "T-CourseBook", "T-Queue", "T-List", "T-Review", "T-DashGroup", "T-DashStudent"]

# Retired 30 Nov (PM): the Book Management / Course Management boards the new course flow (N1-N6) replaces.
# Links that pointed at them now land on the board that took over.
RETIRED = {"T-Book": "C-Syllabus", "T-Dialog": "C-AddLO", "T-Courses": "C-Syllabus", "T-Course": "C-Syllabus", "T-CourseBook": "C-Syllabus"}

def tfn(screen, lang):
    screen = RETIRED.get(screen, screen)
    return f"{screen}.dc.html" if lang == "ja" else f"{screen}-en.dc.html"

def role_toggle(S):
    """Prototype-only: jump between the teacher's Back Office and the student's screen.
    It sits in the drawer, in flow, so it never covers the page's own controls."""
    L = S["t_lang"]
    # on the Kindai Excel board (X1) the student side is the trial's own upload screen (X2), not the generic app home
    student = f'<a class="dev-i" href="{fn("X-Upload" if CUR == "X-Assign" else "Main", L)}">{S["t_role_s"]}</a>'
    teacher = f'<span class="dev-i on">{S["t_role_t"]}</span>'
    return f'<div class="dev" role="group" aria-label="{S["t_role_aria"]}">{teacher}{student}</div>'

def tnav(S, side="book"):
    """The drawer, as the live LMS 2.0 tenant shows it. Course and Learning Material stay
    open, as production keeps its open groups; the active child is ブック管理 on the
    set-up boards and コース › 要確認 (To Review) on the submission boards."""
    L = S["t_lang"]
    icons = ["dashboard", "aiTutor", "people", "library", "reader", "video", "event", "bell", "person"]
    groups = {2, 3, 4, 5, 7, 8}
    opened = {3, 4}
    out = ""
    for i, label in enumerate(S["t_nav"]):
        branch = " branch" if (i == 4 and side == "book") or (i == 3 and side in ("course", "cm")) else ""
        if i == 0 and side == "dash":
            branch = " on"
        if i == 1 and side == "ai":
            branch = " on"
        caret = f'<span class="caret">{mi("expandLess" if i in opened else "expandMore", 20)}</span>' if i in groups else ""
        if i == 0:
            lb = f'<a class="lb" href="{tfn("T-DashGroup", L)}" style="color:inherit">{label}</a>'
        elif i == 1:  # AI Tutor › Assignments (X1) — reachable from every Back Office board (PM, 8 Oct)
            lb = f'<a class="lb" href="{tfn("X-Assign", L)}" style="color:inherit">{label}</a>'
        else:
            lb = f'<span class="lb">{label}</span>'
        out += f'<div class="tn{branch}"><span class="mi">{mi(icons[i], 22)}</span>{lb}{caret}</div>'
        if i == 3:
            for j, sub in enumerate(S["t_nav_course"]):
                on = " on" if (j == 2 and side == "course") or (j == 0 and side == "cm") else ""
                if j == 2:
                    lb = f'<a class="lb" href="{tfn("T-Queue", L)}" style="color:inherit">{sub}</a>'
                elif j == 0:  # Course Management — where the submission window is set (PM, 22 Sep)
                    lb = f'<a class="lb" href="{tfn("T-Courses", L)}" style="color:inherit">{sub}</a>'
                else:
                    lb = f'<span class="lb">{sub}</span>'
                out += f'<div class="tn child{on}"><span class="mi"></span>{lb}</div>'
        if i == 4:
            for j, sub in enumerate(S["t_nav_sub"]):
                on = " on" if (j == 0 and side == "book") else ""
                lb = f'<a class="lb" href="{tfn("T-Book", L)}" style="color:inherit">{sub}</a>' if j == 0 else f'<span class="lb">{sub}</span>'
                out += f'<div class="tn child{on}"><span class="mi"></span>{lb}</div>'
    return f'''<nav class="tnav">
  <div class="torg"><div class="id"><span class="mark">m</span><span class="name">{S["t_org"]}</span></div><span class="ticon">{mi("collapseL", 24)}</span></div>
  <div class="tmenu-b">{out}</div>
  {role_toggle(S)}
  <div class="tuser"><span class="tav">H</span><span style="min-width:0"><b style="font-size:13px;display:block;font-weight:500">{S["t_user"]}</b><i style="font-style:normal;font-size:11px;color:#757575">{S["t_user_sub"]}</i></span></div>
</nav>'''

def tcrumbs(S, screen, parts):
    """Breadcrumb as the Back Office renders it (Book Management / Book / …), with the
    日本語 / English toggle and the tenant's FOR TESTING chip on the right."""
    items = []
    for i, (label, href) in enumerate(parts):
        if i: items.append('<span class="sep">/</span>')
        items.append(f'<a href="{href}">{label}</a>' if href else f'<span>{label}</span>')
    return (f'<div style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px">'
            f'<div class="tcrumbs">{"".join(items)}</div>'
            f'<div class="tright">{lang_toggle(S, screen)}<span class="testing">{S["t_testing"]}</span></div></div>')

def tpage(S, screen, title, body, logic="renderVals(){ return {}; }"):
    return f'''<!doctype html>
<html lang="{S["t_lang"]}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{THELMET}
<div class="troot" style="width: 1440px; height: 900px;">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":900}}}}'>
class Component extends DCLogic {{
  {logic}
}}
</script>
</body>
</html>
'''

def tools(*names):
    return "".join(f'<span class="ticon sm{" dis" if n.endswith("!") else ""}">{mi(n.rstrip("!"), 18)}</span>' for n in names)

def lm_row(S, L, name, kind, ai=False, pub="published", created=False, href=None, src=False):
    icon = {"lo": "lo", "link": "link", "flash": "flash", "fb": "rateReview", "prac": "spark", "paper": "edit"}[kind]
    nm = f'<a class="nm" href="{href}">{name}</a>' if href else f'<span class="nm">{name}</span>'
    spark = f'<span class="ticon sm primary" title="AI Tutor">{mi("spark", 16)}</span>' if ai else ""
    # AI Practice (24 Sep): the source PDF LO carries a small 演習の元 chip; the practice LO its type chip
    spark += f'<span class="tchip type" style="height:20px;font-size:11px">{S["p_src_chip"]}</span>' if src else ""
    spark += f'<span class="tchip type" style="height:20px;font-size:11px">{S["p_type_short"]}</span>' if kind == "prac" else ""
    # AI Grading (30 Sep): the paper LO — purple disc with the pencil, its own type chip
    spark += f'<span class="tchip ppr" style="height:20px;font-size:11px">{S["g_type_short"]}</span>' if kind == "paper" else ""
    chip = f'<span class="tchip {pub}">{S["t_pub"] if pub == "published" else S["t_unpub"]}</span>'
    return (f'<li class="lm{" just-created" if created else ""}"><span class="lm-type{" ppr" if kind == "paper" else ""}">{mi(icon, 16)}</span>{nm}{spark}{chip}'
            f'<span class="spc"></span><span class="ticon sm">{mi("more", 18)}</span></li>')

def book_tree(S, L, created=False, add_href=None):
    """BookDetail: chapter accordions → topic accordions → learning-material rows."""
    rows = "".join(lm_row(S, L, n, k, ai, src=(n == S["p_src_lo"]), href=(tfn("G-Detail", L) if k == "paper" else (tfn("P-Source", L) if n == S["p_src_lo"] else None))) for n, k, ai in S["t_los"])
    rows += lm_row(S, L, S["p_lo"], "prac", False, href=tfn("P-Detail", L))
    if created:
        rows += lm_row(S, L, S["t_new_lo"], "fb", False, "unpublished", created=True, href=tfn("T-Material", L))
    add_lo = (f'<a class="tbtn sm" href="{add_href}">{mi("add", 18)}{S["t_add_lo"]}</a>' if add_href
              else f'<span class="tbtn sm">{mi("add", 18)}{S["t_add_lo"]}</span>')
    def chapter(name, n, open_, body=""):
        return f'''<div class="acc{" open" if open_ else ""}">
      <div class="acc-sum"><span class="title">{name}</span><span class="tools"><span class="tchip filled">{n} {S["t_topics"]}</span>{tools("up", "down", "more")}</span></div>
      {f'<div class="acc-body">{body}</div>' if open_ else ""}
    </div>'''
    topic_open = f'''<div class="acc tp open">
        <div class="acc-sum"><span class="title">{S["t_tp71"]}</span><span class="tools">{tools("up!", "down", "more")}</span></div>
        <div class="acc-body">
          <ul class="lm-list">{rows}</ul>
          <div style="padding:4px 0 0 40px">{add_lo}</div>
        </div>
      </div>
      <div class="acc tp">
        <div class="acc-sum"><span class="title">{S["t_tp72"]}</span><span class="tools">{tools("up", "down!", "more")}</span></div>
      </div>
      <div style="padding:4px 0 0 32px"><span class="tbtn sm">{mi("add", 18)}{S["t_add_topic"]}</span></div>'''
    return chapter(S["t_ch6"], 2, False) + chapter(S["t_ch7"], 2, True, topic_open) + chapter(S["t_ch8"], 1, False)

def book_page(S, L, screen, created=False, add_href=None, extra=""):
    body = tnav(S) + f'''<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, screen, [(S["t_bm"], "#"), (S["t_book"], None)])}
  <div class="tphead">
    <h1>{S["t_book"]}<span class="tchip published">{S["t_pub"]}</span></h1>
    <div class="acts"><span class="tbtn contained">{mi("add", 18)}{S["t_add_chapter"]}</span><span class="ticon">{mi("more", 24)}</span></div>
  </div>
  {book_tree(S, L, created=created, add_href=add_href)}
</div>
{extra}
</div>'''
    return body

def t_book(S, L):
    return tpage(S, "T-Book", S["t_titles"]["book"], book_page(S, L, "T-Book", add_href=tfn("T-Dialog", L)))

def t_created(S, L):
    return tpage(S, "T-Created", S["t_titles"]["created"], book_page(S, L, "T-Created", created=True, add_href=tfn("T-Dialog", L)))

TDLG_LOGIC = """state = { menu: false, review: true, resub: true, pre: true, lvl: 1, m0: true, m1: true, m2: true };
  renderVals() {
    const t = (k) => () => { const p = {}; p[k] = !this.state[k]; this.setState(p); };
    return {
      menuOpen: this.state.menu, toggleMenu: t("menu"),
      rv: this.state.review ? "on" : "", rvOff: !this.state.review, toggleRv: t("review"),
      rs: this.state.resub ? "on" : "", rsOn: this.state.resub, toggleRs: t("resub"),
      pr: this.state.pre ? "on" : "", prOn: this.state.pre, togglePr: t("pre"),
      c0: this.state.m0 ? "on" : "", c1: this.state.m1 ? "on" : "", c2: this.state.m2 ? "on" : "",
      l0: this.state.lvl === 0 ? "on" : "", l1: this.state.lvl === 1 ? "on" : "", l2: this.state.lvl === 2 ? "on" : "", l3: "",
      sl0: () => this.setState({ lvl: 0 }), sl1: () => this.setState({ lvl: 1 }), sl2: () => this.setState({ lvl: 2 }), sl3: () => {},
      t0: t("m0"), t1: t("m1"), t2: t("m2"),
    };
  }"""

def field(label, value, required=False, placeholder=False, area=False, icon=None, extra=""):
    req = ' <span class="req">*</span>' if required else ""
    gr = f'<span class="gr">{mi(icon, 20)}</span>' if icon else ""
    cls = "in" + (" ph" if placeholder else "") + (" area" if area else "")
    return f'<label class="field"><span class="lbl">{label}{req}</span><span class="{cls}"{extra}>{value}{gr}</span></label>'

def lo_dialog(S, L, edit=False):
    """DialogCreateLearningMaterial. Create mode (T2): the type select is live and Confirm
    creates the LO. Edit mode (opened from Edit settings on T4): the same dialog prefilled,
    the type field read-only — the LO type is fixed once created (PM, 20 Sep) — and Save
    closes it."""
    if edit:
        select = f'''<label class="field" style="cursor:default">
        <span class="lbl">{S["t_f_type"]}</span>
        <span class="in" style="background:#F5F5F5;color:#616161;border-color:#E0E0E0"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("rateReview", 12)}</span>{S["t_type_fb"]}{mi("lock", 18, "#9E9E9E")}</span>
        <span class="helper" style="margin:4px 0 0">{S["t_type_fixed"]}</span>
      </label>'''
        title, close, foot = (S["t_dlg_edit_title"],
                              f'<button class="ticon" onClick="{{{{closeEdit}}}}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</button>',
                              f'<button class="tbtn" onClick="{{{{closeEdit}}}}">{S["t_cancel"]}</button><button class="tbtn contained" onClick="{{{{closeEdit}}}}">{S["t_save"]}</button>')
        ext_val = S["t_ph_ext"]
    else:
        title, close, foot = (S["t_dlg_title"], f'<a class="ticon" href="{tfn("T-Book", L)}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</a>',
                              f'<a class="tbtn" href="{tfn("T-Book", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("T-Material", L)}">{S["t_confirm"]}</a>')
        ext_val = S["t_ph_ext"]
    # the type select: MUI Select rendered closed with AI Feedback chosen; click opens the option list
    types = "".join(f'<div class="it">{t}</div>' for t in S["t_types"])
    menu = f'''<sc-if value="{{{{menuOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="left:0;top:44px;width:100%">
        {types}
        <div class="it sel"><span class="lm-type" style="width:22px;height:22px">{mi("rateReview", 14)}</span><b>{S["t_type_fb"]}</b><span class="tchip new">{S["t_new"]}</span></div>
        <a class="it" href="{tfn("P-Dialog", L)}"><span class="lm-type" style="width:22px;height:22px">{mi("spark", 14)}</span><b>{S["p_type"]}</b><span class="tchip new">{S["t_new"]}</span></a>
        <a class="it" href="{tfn("G-Dialog", L)}"><span class="lm-type ppr" style="width:22px;height:22px">{mi("edit", 14)}</span><b>{S["g_type"]}</b><span class="tchip new">{S["t_new"]}</span></a>
      </div></sc-if>'''
    if not edit:
      select = f'''<div style="position:relative">
      <button class="field" style="width:100%;text-align:left;background:none;border:0;padding:0;font:inherit;cursor:pointer" onClick="{{{{toggleMenu}}}}">
        <span class="lbl" style="color:#2196F3">{S["t_dlg_select"]} <span class="req">*</span></span>
        <span class="in" style="border-color:#2196F3;box-shadow:inset 0 0 0 1px #2196F3">{S["t_type_fb"]}<span class="gr">{mi("expandMore", 22)}</span></span>
      </button>{menu}</div>'''
    dialog = f'''<div class="tscrim">
  <div class="dlg">
    <div class="dlg-head"><h2>{title}</h2>{close}</div>
    <div class="dlg-body">
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_general"]}</h3>
        <div class="lm-grid">
          {select}
          {field(S["t_f_name"], S["t_new_lo"], required=True)}
          <div class="span2">{field(S["t_f_desc"], S["t_v_desc"], area=True)}</div>
          {field(S["t_f_ext"], ext_val, placeholder=True)}
        </div>
      </div>
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_settings"]}</h3>
        <div class="settings-list">
          <div class="setting">
            <span class="setting-label" style="font-weight:500">{S["nf_dlg_dates"]}</span>
            <!-- Start, due and end dates are set here directly (PM, 30 Nov) -->
            <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:12px">{"".join(f'<div>{field(S[k], f"<span class=num>{S[k + chr(95) + chr(118)]}</span>", icon="calendar")}</div>' for k in ("nf_d_start", "nf_d_due", "nf_d_end"))}</div>
            <div style="display:flex;align-items:center;gap:16px;margin-top:12px">
              <button class="switch {{{{rs}}}}" onClick="{{{{toggleRs}}}}"><span class="track"></span><span>{S["t_f_resub"]}</span></button>
            </div>
          </div>
          <div class="setting">
            <span class="setting-label" style="font-weight:500">{S["t_s_review"]}</span>
            <button class="switch {{{{rv}}}}" onClick="{{{{toggleRv}}}}"><span class="track"></span><span>{S["t_review_on"]}</span></button>
          </div>
          <div class="setting">
            <!-- AI feedback before submission (PM, 29 Sep; default ON since 3 Nov, PRD v1.18): a per-LO switch -->
            <span class="setting-label" style="font-weight:500">{S["t_s_pre"]}</span>
            <button class="switch {{{{pr}}}}" onClick="{{{{togglePr}}}}"><span class="track"></span><span>{S["t_pre_on"]}</span></button>
          </div>
        </div>
      </div>
    </div>
    <div class="dlg-foot">{foot}</div>
  </div>
</div>'''
    return dialog

def t_dialog(S, L):
    return tpage(S, "T-Dialog", S["t_titles"]["dialog"], book_page(S, L, "T-Dialog", extra=lo_dialog(S, L)), logic=TDLG_LOGIC)

def lo_head(S, L, screen, tab, pub, side="book", edit_action=False):
    """The LO's page header. Book Management (side="book") sets the LO up: Content and
    Settings tabs, Publish as an action, a link out to its submissions. Course › To
    Review (side="course") processes them: Overview and Submissions tabs, a link back
    to Book Management to edit (PM, 19 Sep: Book Management is for setting up LOs, not
    for the student submission flows)."""
    status = f'<span class="tchip {"published" if pub else "unpublished"}">{S["t_pub"] if pub else S["t_unpub"]}</span>'
    if side == "book" and not pub:
        # Publish works in the prototype (PM, 20 Sep): the chip flips to 公開中 and the button goes away
        status = (f'<sc-if value="{{{{pubOff}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tchip unpublished">{S["t_unpub"]}</span></sc-if>'
                  f'<sc-if value="{{{{pubOn}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip published">{S["t_pub"]}</span></sc-if>')
    if side == "book":
        crumbs = [(S["t_bm"], tfn("T-Book", L)), (S["t_book"], tfn("T-Book", L)), (S["t_new_lo"], None)]
        tabs_src = S["t_lo_tabs"]
        acts = (f'<a class="tbtn" href="{tfn("T-List", L)}">{mi("people", 18)}{S["t_view_subs"]}</a>' +
                (f'<button class="tbtn outlined" onClick="{{{{openEdit}}}}">{mi("edit", 18)}{S["t_edit"]}</button>' if edit_action
                 else f'<a class="tbtn outlined" href="{tfn("T-Settings", L)}" title="{S["t_set_note"]}">{mi("edit", 18)}{S["t_edit"]}</a>') +
                ("" if pub else f'<sc-if value="{{{{pubOff}}}}" hint-placeholder-val="{{{{true}}}}"><button class="tbtn contained" onClick="{{{{doPublish}}}}">{S["t_publish"]}</button></sc-if>'))
        sub = ""
    else:
        crumbs = [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["t_new_lo"], None)]
        tabs_src = S["t_course_tabs"][1:]  # the Overview tab (T-Detail) was merged into the submissions page (3 Nov)
        # the header carried ブック管理で編集 and a ⋮ — both removed (PM, 20 Sep: the settings card below
        # has its own ブック管理で編集, and the ⋮ had nothing behind it on this page)
        acts = ""
        sub = f'<p class="helper" style="margin:-16px 0 20px;font-size:13px">{S["t_course_name"]} {S["sep"]} {S["t_book"]} {S["sep"]} {S["t_ch7"]}</p>'
    tab_hrefs = [tfn("T-Material", L), tfn("T-Settings", L)] if side == "book" else [None, None]
    tabs = "".join(
        (f'<a class="tab{" on" if i == tab else ""}" href="{h}">{t}</a>' if h and i != tab else f'<span class="tab{" on" if i == tab else ""}">{t}</span>')
        for i, (t, h) in enumerate(zip(tabs_src, tab_hrefs)))
    return f'''{tcrumbs(S, screen, crumbs)}
  <div class="tphead">
    <h1>{S["t_new_lo"]}<span class="tchip type">{mi("rateReview", 14)}{S["t_type_fb"]}</span>{status}</h1>
    <div class="acts">{acts}{"" if side == "course" else f'<span class="ticon">{mi("more", 24)}</span>'}</div>
  </div>{sub}
  <div class="tabs">{tabs}</div>'''

TMAT_LOGIC = """state = { pub: false };
  renderVals() {
    return { pubOn: this.state.pub, pubOff: !this.state.pub, doPublish: () => this.setState({ pub: true }) };
  }"""

def t_material(S, L):
    rubric = "".join(f"<li><b>{n}</b> — {d}</li>" for n, d in S["t_rubric"])
    body = tnav(S) + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {lo_head(S, L, "T-Material", 0, pub=False)}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper">
      <div class="ph"><h3>{S["t_s_mat"]}</h3><span class="helper" style="margin:0">{S["t_mat_note"]}</span></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:14px">
        <div class="tdrop">{mi("cloudUp", 22)}{S["t_drop"]}<span style="color:#757575;font-weight:400">{S["sep"]} {S["t_drop_types"]}</span></div>
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="tfile"><span class="fi" style="background:#FEEBEE;color:#C62828">{mi("description", 18)}</span>{S["t_file1"]}<span class="ticon sm">{mi("close", 16)}</span></span>
          <span class="tfile"><span class="fi" style="background:#E3F2FD;color:#0B79D0">{mi("description", 18)}</span>{S["t_file2"]}<span class="ticon sm">{mi("close", 16)}</span></span>
          <span class="tchip published" style="margin-left:6px">{mi("spark", 14)}{S["t_extracted"]}</span>
        </div>
      </div>
    </div>
    <!-- the 提出の基本条件 paper (structural checks) sat here and was removed (PM, 3 Nov; PRD v1.18): the pre-submission AI feedback is the hint path -->
    <div class="tpaper">
      <div class="ph"><h3>{S["t_s_crit"]}</h3><span style="display:flex;gap:4px;align-items:center"><span class="helper num" style="margin:0 8px 0 0">{S["t_rub_ver"]}</span><span class="tbtn sm">{mi("autorenew", 18)}{S["t_regen"]}</span><span class="tbtn sm">{mi("edit", 18)}{S["t_edit_rubric"]}</span></span></div>
      <div class="pb"><p class="helper" style="margin:0 0 12px">{S["t_crit_note"]}</p>
        <div class="trubric"><h5>{S["t_rubric_h"]}</h5><ol>{rubric}</ol></div></div>
    </div>
  </div>
</div>
<sc-if value="{{{{pubOff}}}}" hint-placeholder-val="{{{{true}}}}"><div class="snack" role="status">{mi("checkCircle", 20)}{S["t_snack"]}</div></sc-if>
<sc-if value="{{{{pubOn}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status">{mi("checkCircle", 20)}{S["t_pub_snack"]}</div></sc-if>
<div class="tbar">
  <a class="tbtn" href="{fn("02-Assignment", L)}">{mi("eye", 18)}{S["t_preview"]}</a>
  <span style="display:flex;gap:8px"><a class="tbtn" href="{tfn("T-Book", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("T-Book", L)}">{S["t_save"]}</a></span>
</div>
</div>'''
    return tpage(S, "T-Material", S["t_titles"]["mat"], body, logic=TMAT_LOGIC)

def st_chip(S, key):
    """A grading-status chip in the Back Office's tone families (st-default / warning /
    secondary / success / error), with the AI Feedback statuses in place of the marking ones."""
    label, tone = S["t_status"][key]
    return f'<span class="tchip {tone}">{label}</span>'

def sg_filterbar(S, applied=None, bulk=True, hl_filter=False):
    """Submission Grading filter bar: search, Filters, the applied-filter chips, Bulk Action —
    and, for AI Feedback, a clickable ★ chip that narrows the table to highlighted submissions."""
    chips = "".join(f'<span class="tchip" style="padding-right:4px">{c}<span class="tx">{mi("close", 12, "#fff")}</span></span>' for c in (applied or []))
    hl_chip = (f'<sc-if value="{{{{hlOn}}}}" hint-placeholder-val="{{{{false}}}}"><button class="tchip" style="padding-right:4px;cursor:pointer" onClick="{{{{toggleHl}}}}" title="{S["t_hl_title"]}">{mi("star", 12, "#ED6C02")}{S["t_hl_applied"]}<span class="tx">{mi("close", 12, "#fff")}</span></button></sc-if>'
               if hl_filter else "")
    if applied:
        app = f'<span class="tapplied">{S["t_applied"]} {chips}{hl_chip}</span>'
    elif hl_filter:
        app = f'<sc-if value="{{{{hlOn}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tapplied">{S["t_applied"]} {hl_chip}</span></sc-if>'
    else:
        app = ""
    # the Filters panel (PM, 20 Sep: the Highlighted option lives under Filters, not as a chip in the bar)
    ro = ' style="background:#FAFAFA"'
    panel = (f'''<sc-if value="{{{{fOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop fpanel">
        <h4>{S["t_filters"]}</h4>
        {field(S["t_lo_type"], S["t_type_fb"], icon="expandMore", extra=ro)}
        {field(S["t_f_status"], S["t_all"], icon="expandMore", extra=ro)}
        {field(S["t_reviewer"], S["t_all"], icon="expandMore", extra=ro)}
        <button class="check {{{{hlCls}}}}" onClick="{{{{toggleHl}}}}"><span class="cbx">{mi("check", 14, "#fff")}</span><span style="display:flex;align-items:center;gap:6px">{mi("star", 16, "#ED6C02")}{S["t_hl_only"]}</span></button>
        <span class="helper" style="margin:-4px 0 0 28px">{S["t_hl_f_help"]}</span>
        <div class="ffoot"><button class="tbtn" onClick="{{{{resetF}}}}">{S["t_reset"]}</button><button class="tbtn contained" onClick="{{{{closeF}}}}">{S["t_apply"]}</button></div>
      </div></sc-if>''' if hl_filter else "")
    filters = (f'<span style="position:relative"><button class="tbtn neutral {{{{fCls}}}}" onClick="{{{{toggleF}}}}">{mi("shuffle", 18)}{S["t_filters"]}</button>{panel}</span>'
               if hl_filter else f'<span class="tbtn neutral">{mi("shuffle", 18)}{S["t_filters"]}</span>')
    right = f'<span class="tbtn contained dis">{S["t_bulk"]}{mi("expandMore", 18)}</span>' if bulk else ""
    return f'''<div class="tfilterbar">
    <div class="left"><span class="tsearch">{mi("search", 20, "#757575")}<span>{S["t_sg_search"]}</span></span>
      {filters}{app}</div>
    <div class="right">{right}</div>
  </div>'''

SG_LOGIC = """state = { hl: false, f: false, hi: false };
  renderVals() {
    return { hlCls: this.state.hl ? "on" : "", hlOn: this.state.hl, hideRow: this.state.hl ? "hide" : "",
             lat: !this.state.hi, hi: this.state.hi, latCls: this.state.hi ? "" : "on", hiCls: this.state.hi ? "on" : "",
             setLat: () => this.setState({ hi: false }), setHi: () => this.setState({ hi: true }),
             toggleHl: () => this.setState({ hl: !this.state.hl }),
             fOpen: this.state.f, fCls: this.state.f ? "on" : "", toggleF: () => this.setState({ f: !this.state.f }),
             closeF: () => this.setState({ f: false }), resetF: () => this.setState({ hl: false, f: false }) };
  }"""

def sg_segments(S, counts, active="all"):
    keys = ["all", "nr", "ir", "ret", "back"]
    labels = {"all": S["t_all"], **{k: S["t_status"][k][0] for k in ("nr", "ir", "ret", "back")}}
    return '<div class="tseg" role="group">' + "".join(
        f'<span class="{"on" if k == active else ""}">{labels[k]} ({counts[k]})</span>' for k in keys) + "</div>"

def sg_table(S, L, rows, cols, lo_col=True, minw=1560):
    """The Submission Grading table: select column, index, then the columns the reference
    renders, with the AI Feedback status (and a secondary chip) where the marking status sits."""
    head = f'<th class="cb"><span class="cbx-th"></span></th><th class="idx">#</th>' + "".join(f"<th>{c}</th>" for c in cols)
    trs = ""
    for i, r in enumerate(rows):
        sec = f'<span class="tchip st-secondary">{S["t_sec"][r["sec"]]}</span>' if r.get("sec") else ""
        dd = lambda v: f'<span class="dd">--</span>' if v == "--" else v
        star = f'<span class="hl-star" title="{S["t_hl_title"]}">{mi("star", 16)}</span>' if r.get("hl") else ""
        cells = [f'{star}<a class="cell-link num" href="{tfn("T-Review", L)}">{r["id"]}</a>']
        if lo_col:
            cells.append(f'<a class="cell-link" href="{tfn("T-List", L)}">{r["lo"]}</a>')
        cells += [r["student"], f'<span class="cell-muted">{r["user"]}</span>', f'<span class="cell-muted num">{r["ext"]}</span>']
        if lo_col:
            cells += [S["t_course_name"], f'<span class="cell-muted">{S["t_book"]}</span>']
        cells += [dd(r["reviewer"]), f'<span style="display:flex;gap:6px;flex-wrap:nowrap">{st_chip(S, r["st"])}{sec}</span>',
                  f'<span class="num">{r["n"]}</span>', f'<span class="num">{r["sub"]}</span>', f'<span class="num">{dd(r["rev"])}</span>', f'<span class="num">{dd(r["ret"])}</span>',
                  f'<span class="num">{r.get("due", S["t_v_due"])}</span>']
        cls = "" if r.get("hl") else ' class="{{hideRow}}"'
        trs += f'<tr{cls}><td class="cb"><span class="cbx-td"></span></td><td class="idx num">{i+1}</td>' + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
    return f'''<div class="tpaper" style="overflow:hidden">
    <div class="table-scroll"><table class="m" style="min-width:{minw}px"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>
    <div class="pagination"><span>{S["t_rows_pp"]} 10</span><span>1-{len(rows)} / {len(rows)}</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
  </div>'''

def t_queue(S, L):
    """Course › Submission Grading (ToReviewListPage), production's home for submissions
    waiting on the teacher: Submissions and Learning Objectives tabs, the filter bar, the
    grading-status segments with counts, and the wide table — here with an LO Type filter
    applied, so it reads as the existing queue filtered to AI Feedback, and with the AI
    Feedback statuses in the same tone families as the marking ones."""
    rows = S["t_subs"]
    counts = {"all": len(rows)}
    for k in ("nr", "ir", "ret", "back"):
        counts[k] = sum(1 for r in rows if r["st"] == k)
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "T-Queue", [(S["t_course"], "#"), (S["t_toreview"], None)])}
  <div class="tphead">
    <h1>{S["t_toreview"]}</h1>
    <div class="acts"><a class="ticon" href="{tfn("G-Import", L)}" title="{S["g_menu_import"]}" style="color:inherit">{mi("more", 24)}</a></div>
  </div>
  <div class="tabs"><span class="tab on">{S["t_sg_tabs"][0]}</span><a class="tab" href="{tfn("G-LOs", L)}">{S["t_sg_tabs"][1]}</a></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    {sg_filterbar(S, applied=[f'{S["t_lo_type"]}: {S["t_type_fb"]}'], hl_filter=True)}
    <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">{sg_segments(S, counts)}<span class="helper" style="margin:0">{S["t_due_col"]}</span><div class="tseg" role="group">{"".join(f'<span class="{"on" if i == 1 else ""}">{t}{" (" + str(len(rows)) + ")" if i == 1 else (" (0)" if i == 2 else "")}</span>' for i, t in enumerate(S["t_due_seg"]))}</div></div>
    {sg_table(S, L, rows, S["t_sg_cols"])}
  </div>
</div>
</div>'''
    return tpage(S, "T-Queue", S["t_titles"]["queue"], body, SG_LOGIC)

def t_detail(S, L):
    def metric(icon, label, n, desc, hot=False, cta=""):
        return f'''<div class="metric{" hot" if hot else ""}">
      <div class="m-top"><span class="m-lbl">{mi(icon, 20)}{label}</span><span class="m-val"><b>{n}</b></span></div>
      <p class="m-desc">{desc}</p>{cta}
    </div>'''
    cta = f'<a class="tbtn contained sm" href="{tfn("T-List", L)}">{S["t_open_list"]}</a>'
    kv = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in S["t_sum"])
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll">
  {lo_head(S, L, "T-Detail", 0, pub=True, side="course")}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="analysis">
      <h4>{S["t_s_status"]}</h4>
      <div class="grid">
        {metric("description", S["t_st1"], S["t_st1_n"], S["t_st1_s"])}
        {metric("schedule", S["t_st2"], S["t_st2_n"], S["t_st2_s"], hot=True, cta=cta)}
        {metric("checkCircle", S["t_st3"], S["t_st3_n"], S["t_st3_s"])}
      </div>
    </div>
    <div class="tpaper"><div class="ph"><h3>{S["t_s_sum"]}</h3><span style="display:flex;gap:4px"><a class="tbtn sm" href="{tfn("T-CourseBook", L)}">{mi("calendar", 18)}{S["t_edit_dates"]}</a><a class="tbtn sm" href="{tfn("T-Settings", L)}">{mi("edit", 18)}{S["t_edit_in_bm"]}</a></span></div><div class="pb"><dl class="tkv">{kv}</dl></div></div>
  </div>
</div>
</div>'''
    return tpage(S, "T-Detail", S["t_titles"]["det"], body)

def t_list(S, L):
    """The LO's submissions page (3 Nov: the Overview tab, T-Detail, was merged in — its three counters sit above
    the table, computed from the same rows so they can no longer disagree; its read-only settings list already
    lives on T4 and T8). The same Submission Grading table, scoped to one LO."""
    rows = [r for r in S["t_subs"] if r["lo"] == S["t_new_lo"]] + S["t_subs_extra"]
    counts = {"all": len(rows)}
    for k in ("nr", "ir", "ret", "back"):
        counts[k] = sum(1 for r in rows if r["st"] == k)
    def metric(icon, label, n, desc, hot=False):
        return f'<div class="metric{" hot" if hot else ""}"><div class="m-top"><span class="m-lbl">{mi(icon, 20)}{label}</span><span class="m-val"><b>{n}</b></span></div><p class="m-desc">{desc}</p></div>'
    n_all, n_nr, n_ret = counts["all"], counts["nr"], counts["ret"]
    metrics = (metric("description", S["t_st1"], f"{n_all} / 30", S["t_st1_s"].replace("12", str(n_all)))
               + metric("schedule", S["t_st2"], str(n_nr), S["t_st2_s"], hot=True)
               + metric("checkCircle", S["t_st3"], f"{n_ret} / 30", S["t_st3_s"].replace("3", str(n_ret), 1)))
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll">
  {lo_head(S, L, "T-List", 0, pub=True, side="course")}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="analysis"><h4>{S["t_s_status"]}</h4><div class="grid">{metrics}</div></div>
    {sg_filterbar(S, hl_filter=True)}
    {sg_segments(S, counts)}
    {sg_table(S, L, rows, S["t_sg_cols_lo"], lo_col=False, minw=1180)}
  </div>
</div>
</div>'''
    return tpage(S, "T-List", S["t_titles"]["list"], body, SG_LOGIC)

def t_review(S, L):
    """GradingScorePage's layout for one AI Feedback submission: the info panel on the left
    (submission id and secondary chip, reviewer, submission info, the teacher's note, the
    comment counts), the report on the right — the recognised submission, then the draft
    comments as items, each with its criterion, the passage it points at, and Edit / Delete."""
    sub = S["t_subs"][0]
    # the plain-text comment draft (PM, 3 Nov; DLSC spec F4): the kept comments numbered by question, no markup, no AI
    plain = "\n".join(f"（{i + 1}）{crit}：{bodytext}" if L == "ja" else f"({i + 1}) {crit}: {bodytext}" for i, (kind, crit, quote, bodytext, ref) in enumerate(S["cards"]))
    items = ""
    for i, (kind, crit, quote, bodytext, ref) in enumerate(S["cards"]):
        n = i + 1
        edited = (n == 3)
        reasons = "".join(f'<button class="it" onClick="{{{{dr{n}_{j}}}}}">{r}</button>' for j, r in enumerate(S["t_dis_reasons"]))
        menu = f'<sc-if value="{{{{dm{n}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="left:0;top:36px;min-width:220px">{reasons}</div></sc-if>'
        items += f'''<div class="q-item{" edited" if edited else ""} {{{{dc{n}}}}}">
      <div class="q-top"><span class="q-no">{S["t_comment"]} {n}</span><span class="badge {kind}"><i class="n">{n}</i>{S["labels"][kind]}</span><span class="tchip">{crit}</span><span class="vd {"ok" if kind == "good" else "flag"}">{S["t_vd"]["ok" if kind == "good" else "flag"]}</span>
        {f'<span class="tchip type">{S["t_rev_edited"]}</span>' if edited else ""}<sc-if value="{{{{dd{n}}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip st-secondary">{S["t_dis_tag"]}{{{{dw{n}}}}}</span></sc-if></div>
      <div class="q-answer"><span class="who">{S["t_passage"]}</span>{quote}</div>
      <p class="q-prompt">{bodytext}</p>
      <div class="tdacts"><span class="tbtn sm">{mi("edit", 16)}{S["t_rev_edit"]}</span><span style="position:relative"><button class="tbtn sm danger" onClick="{{{{tm{n}}}}}">{mi("close", 16)}{S["t_dis"]}{mi("expandMore", 16)}</button>{menu}</span></div>
    </div>'''
    # a missed issue the teacher adds (PRD C2 phase 1): select the passage, pick the criterion, note — appended as a comment
    items += f'''<sc-if value="{{{{addOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="q-item" style="background:#FAFAFA">
      <div class="q-top"><span class="q-no">{S["t_missed_h"]}</span></div>
      {field(S["t_missed_passage"], S["t_missed_passage_v"])}
      <div style="display:grid;grid-template-columns:260px 1fr;gap:16px;margin-top:12px">{field(S["t_missed_crit"], S["t_missed_crit_v"], icon="expandMore")}{field(S["t_missed_note"], S["t_missed_note_v"], area=True)}</div>
      <div class="tdacts" style="justify-content:flex-end;margin-top:10px"><button class="tbtn sm" onClick="{{{{closeAdd}}}}">{S["t_cancel"]}</button><button class="tbtn contained sm" onClick="{{{{commitAdd}}}}">{S["t_add"]}</button></div>
    </div></sc-if>
    <sc-if value="{{{{added}}}}" hint-placeholder-val="{{{{false}}}}"><div class="q-item added">
      <div class="q-top"><span class="q-no">{S["t_comment"]} 4</span><span class="badge todo"><i class="n">4</i>{S["labels"]["todo"]}</span><span class="tchip">{S["t_missed_crit_v"]}</span><span class="vd flag">{S["t_vd"]["flag"]}</span><span class="tchip type">{S["t_added_tag"]}</span></div>
      <div class="q-answer"><span class="who">{S["t_passage"]}</span>{S["t_missed_passage_v"]}</div>
      <p class="q-prompt">{S["t_missed_note_v"]}</p>
    </div></sc-if>'''
    raw = "".join(f'<p style="margin:0 0 10px">{p}</p>' for p in S["raw"])
    # ⋮ — production's kebab on the grading page; here it holds the secondary actions that do not
    # merit a button (PM, 20 Sep: asked what it is for): history, download, regenerate, preview
    m_hist, m_dl, m_regen, m_prev = S["t_rev_more"]
    more_menu = f'''<sc-if value="{{{{moreOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="right:0;top:44px;min-width:280px">
        <a class="it" href="{tfn("T-List", L)}">{mi("history", 20, "#757575")}{m_hist}</a>
        <button class="it" onClick="{{{{toggleMore}}}}">{mi("fileDownload", 20, "#757575")}{m_dl}</button>
        <button class="it" onClick="{{{{toggleMore}}}}">{mi("autorenew", 20, "#757575")}{m_regen}</button>
        <a class="it" href="{fn("04-Feedback", L)}">{mi("eye", 20, "#757575")}{m_prev}</a>
      </div></sc-if>'''
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "T-Review", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["t_new_lo"], None)])}
  <div class="tphead">
    <h1>{S["t_new_lo"]}{st_chip(S, "ir")}</h1>
    <div class="acts"><span class="tbtn" title="{S["t_hl_title"]}">{mi("starOff", 18)}{S["t_hl_action"]}</span><a class="tbtn outlined" href="{tfn("T-List", L)}">{S["t_rev_back"]}</a><a class="tbtn contained" href="{tfn("T-List", L)}">{S["t_rev_send"]}</a>
      <span style="position:relative"><button class="ticon" onClick="{{{{toggleMore}}}}" aria-label="{S["t_rev_more_title"]}" title="{S["t_rev_more_title"]}">{mi("more", 24)}</button>{more_menu}</span></div>
  </div>
  <div class="grade-layout">
    <div class="info-panel">
      <div class="info-sec"><div class="rev-pager">
        <a class="ticon sm" href="{tfn("T-Review", L)}" title="{S["t_rev_prev"]}" aria-label="{S["t_rev_prev"]}"><span style="display:flex;transform:rotate(180deg)">{mi("chevron", 20)}</span></a>
        <span class="rp-mid"><span class="helper num" style="margin:0">{sub["id"]}</span><span class="rp-pos num">{S["t_rev_pos"]}</span><span class="rp-ctx">{S["t_rev_pos_ctx"]}</span></span>
        <a class="ticon sm" href="{tfn("T-Review", L)}" title="{S["t_rev_next"]}" aria-label="{S["t_rev_next"]}">{mi("chevron", 20)}</a>
      </div></div>
      <!-- previous / next submission (PM, 20 Sep): steps through the LO's submissions in the list's order
           without going back to it; in the prototype both arrows reload this one submission -->
      <!-- a 生徒には未公開 / Not visible to the student chip sat beside the ID and was removed (PM, 20 Sep):
           the status chip says In Review and the report header says draft feedback -->
      <div class="info-sec">
        <h3>{S["t_reviewer_info"]}</h3>
        <dl class="info-rows"><dt>{S["t_reviewer"]}</dt><dd>{S["t_teacher"]}</dd><dt>{S["t_auto_return"]}</dt><dd>{S["t_off"]}</dd></dl>
      </div>
      <div class="info-sec">
        <h3>{S["t_sub_info"]}</h3>
        <dl class="info-rows"><dt>{S["t_student_name"]}</dt><dd>{sub["student"]}</dd><dt>{S["t_course"]}</dt><dd>{S["t_course_name"]}</dd>
          <dt>{S["t_submitted"]}</dt><dd class="num">{sub["sub"]}</dd><dt>{S["t_file"]}</dt><dd>{S["a_file"]}</dd></dl>
      </div>
      <div class="info-sec">
        <h3>{S["t_rev_note_h"]}</h3>
        {field("", S["t_rev_note"], area=True)}
      </div>
      <div class="info-sec">
        <h3>{S["t_pend_h"]} <span class="tchip filled" style="height:20px;font-size:11px">{{{{pendN}}}} {S["t_pend_n"]}</span></h3>
        <p class="helper" style="margin:0 0 8px">{S["t_pend_line"]}</p>
        <span class="tbtn sm outlined">{mi("autorenew", 16)}{S["t_pend_approve"]}</span>
      </div>
    </div>
    <!-- a Comments section (drafts 3 / edited 1 / criteria 6) closed the panel and was removed
         (PM, 20 Sep: not useful when the comments are right there in the report) -->
    <div class="report">
      <div class="report-head"><strong style="font-weight:500">{S["t_rev_right"]}</strong><span class="helper" style="margin:0">{S["t_rev_right_n"]}</span><button class="tbtn sm" style="margin-left:auto" onClick="{{{{openCopy}}}}">{mi("description", 16)}{S["t_copy_btn"]}</button><button class="tbtn sm" onClick="{{{{openAdd}}}}">{mi("add", 16)}{S["t_missed"]}</button></div>
      <sc-if value="{{{{copyOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin:12px 20px 0;border:1px solid #E0E0E0;border-radius:4px;padding:12px 16px;background:#FAFAFA">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><b style="font-size:14px;font-weight:500">{S["t_copy_h"]}</b><span style="display:flex;gap:8px"><sc-if value="{{{{copied}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip published" style="height:24px">{mi("checkCircle", 12, "#1B7F3B")}{S["t_copied_txt"]}</span></sc-if><button class="tbtn contained sm" onClick="{{{{doCopy}}}}">{mi("description", 14)}{S["t_copy_btn"]}</button><button class="tbtn sm" onClick="{{{{closeCopy}}}}">{S["t_copy_close"]}</button></span></div>
        <pre style="white-space:pre-wrap;font:13px/20px inherit;margin:10px 0 6px;color:#1c1e2c">{plain}</pre>
        <span class="helper" style="margin:0">{S["t_copy_note"]}</span>
      </div></sc-if>
      <div class="q-item">
        <div class="q-top"><span class="q-no">{S["t_rev_left"]}</span><span class="q-title">{S["a_file"]}</span><span class="tchip">{S["t_recognised"]}</span></div>
        <div class="q-answer" style="margin-bottom:0">{raw}</div>
      </div>
      {items}
    </div>
  </div>
</div>
</div>'''
    return tpage(S, "T-Review", S["t_titles"]["rev"], body, logic=TREV_LOGIC.replace("%R%", json.dumps(S["t_dis_reasons"], ensure_ascii=False)))

TREV_LOGIC = """state = { more: false, dm: -1, dis: {}, add: false, added: false, copy: false, copied: false };
  renderVals() {
    const R = %R%; const v = { moreOpen: this.state.more, toggleMore: () => this.setState({ more: !this.state.more }),
      copyOpen: this.state.copy, copied: this.state.copied, openCopy: () => this.setState({ copy: true }), closeCopy: () => this.setState({ copy: false, copied: false }), doCopy: () => this.setState({ copied: true }),
      addOpen: this.state.add, openAdd: () => this.setState({ add: true }), closeAdd: () => this.setState({ add: false }), commitAdd: () => this.setState({ add: false, added: true }), added: this.state.added };
    let pend = this.state.added ? 1 : 0;
    for (let n = 1; n <= 3; n++) {
      const d = this.state.dis[n]; if (d !== undefined) pend++;
      v["dm" + n] = this.state.dm === n; v["tm" + n] = () => this.setState({ dm: this.state.dm === n ? -1 : n });
      v["dd" + n] = d !== undefined; v["dw" + n] = d !== undefined ? R[d] : ""; v["dc" + n] = d !== undefined ? "dismissed" : "";
      for (let j = 0; j < R.length; j++) v["dr" + n + "_" + j] = () => { const dis = Object.assign({}, this.state.dis); dis[n] = j; this.setState({ dis, dm: -1 }); };
    }
    v.pendN = String(pend); return v;
  }"""

def dash_head(S, L, screen, tab):
    """Dashboard page head as the Back Office renders it: h1, the four dashboard tabs (Group /
    Student link to each other), with the language toggle and FOR TESTING chip on the right."""
    hrefs = [tfn("T-DashGroup", L), tfn("T-DashStudent", L), None, tfn("T-DashAI", L)]
    tabs = "".join(
        (f'<a class="tab{" on" if i == tab else ""}" href="{h}">{t}</a>' if h else f'<span class="tab">{t}</span>')
        for i, (t, h) in enumerate(zip(S["t_dash_tabs"], hrefs)))
    return f'''{tcrumbs(S, screen, [])}
  <div class="tphead" style="margin-bottom:8px"><h1>{S["t_nav"][0]}</h1></div>
  <div class="tabs">{tabs}</div>'''

DF_JS = """fOpen: this.state.f, fCls: this.state.f ? "on" : "", toggleF: () => this.setState({ f: !this.state.f }), closeF: () => this.setState({ f: false }),"""
DFILT_LOGIC = """state = { f: false };
  renderVals() { return { """ + DF_JS + """ }; }"""

def dash_filter(S):
    """Course / Book selects, Filters, a divider, Apply — GroupDashboard's filter row. Filters opens
    production's panel (Enrollment status, Duration) with an AI Feedback section added (PM, 20 Sep):
    start-date and due-date ranges that keep only the feedback LOs falling inside them."""
    ro = ' style="background:#FAFAFA"'
    def date(v):
        return f'<span class="in{"" if v else " ph"}">{v or "YYYY/MM/DD"}{mi("calendar", 18, "rgba(0,0,0,.54)")}</span>'
    def rng(label, vals):
        a, b = vals
        return (f'<div class="df-range"><span class="lbl">{label}</span><div class="df-2">'
                f'<label class="field"><span class="lbl">{S["t_df_from"]}</span>{date(a)}</label>'
                f'<label class="field"><span class="lbl">{S["t_df_to"]}</span>{date(b)}</label></div></div>')
    panel = f'''<sc-if value="{{{{fOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop fpanel" style="width:440px">
        <h4>{S["t_filters"]}</h4>
        {field(S["t_df_enroll"], S["t_df_enroll_v"], icon="expandMore", extra=ro)}
        {field(S["t_df_dur"], S["t_df_dur_v"], icon="expandMore", extra=ro)}
        <div class="df-sec"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("rateReview", 12)}</span>{S["t_df_fb"]}</div>
        {rng(S["t_df_start"], S["t_df_start_v"])}
        {rng(S["t_df_due"], S["t_df_due_v"])}
        <span class="helper" style="margin:-4px 0 0">{S["t_df_help"]}</span>
        <div class="ffoot"><button class="tbtn" onClick="{{{{closeF}}}}">{S["t_reset"]}</button><button class="tbtn contained" onClick="{{{{closeF}}}}">{S["t_apply"]}</button></div>
      </div></sc-if>'''
    return f'''<div class="dash-filter">
    <div class="fld">{field(S["t_course"], f'<span class="ell">{S["t_course_name"]}</span>', icon="expandMore")}</div>
    <div class="fld">{field(S["t_f_book"], f'<span class="ell">{S["t_book"]}</span>', icon="expandMore")}</div>
    <span style="position:relative"><button class="tbtn neutral {{{{fCls}}}}" onClick="{{{{toggleF}}}}">{mi("filter", 18)}{S["t_filters"]}</button>{panel}</span><span class="vr"></span>
    <span class="tbtn contained">{S["t_apply"]}</span>
  </div>'''

def ov_card(icon, tone, label, val, unit, sub, href=None, L="ja"):
    body = (f'<span class="ic{" " + tone if tone else ""}">{mi(icon, 22)}</span>'
            f'<span style="min-width:0"><span class="lbl-sm">{label}</span><span class="val">{val}{f"<small>{unit}</small>" if unit else ""}</span>'
            f'{f"<span class=sub>{sub}</span>" if sub else ""}</span>')
    if href:
        return f'<a class="ov-card{" hot" if tone == "orange" else ""}" href="{tfn(href, L)}" style="color:inherit">{body}</a>'
    return f'<div class="ov-card">{body}</div>'

def dash_modes(S, L, on=None):
    """GroupDashboard's Topic Dashboard / LO Dashboard toggle — live on one board since 3 Nov (state.topic)."""
    m0, m1 = S["t_dash_modes"]
    return (f'<span class="toggle-group"><button class="{{{{tmCls}}}}" onClick="{{{{toTopic}}}}">{m0}</button>'
            f'<button class="{{{{lmCls}}}}" onClick="{{{{toLO}}}}">{m1}</button></span>')

def class_missed(S, L):
    """今週クラスが見落とした点 / What the class missed — an insight written by an LLM pass over the
    week's submissions and their generated draft feedback, grouped by rubric criterion (PM, 20 Sep:
    the basis is the drafts, not the returned comments — the teacher sees this before anything is
    returned), grounded two ways: the criterion counts stay as the anchor and the quoted passages
    link into the submissions they come from. Teacher-facing only. Lives in the Topic Dashboard's
    expanded row (PM, 20 Sep: merged there from the LO Dashboard's overview paper)."""
    G = S["t_gd"]
    quotes = "".join(
        f'<a class="bquote" href="{tfn("T-Review", L)}" title="{G["b3_open"]}"><span class="bq">“{q}”</span><span class="bwho">{who}</span>{mi("chevron", 16, "#9E9E9E")}</a>'
        for q, who in G["b3_quotes"])
    others = "".join(f'<div class="ins-row"><span class="tchip ins ins-{t}">{S["t_ins_types"][t]}</span><span>{x}</span></div>' for t, x in G["b3_more"])
    return (f'<div class="gd"><div class="blk" style="grid-column:1 / -1"><div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><h4>{mi("rateReview", 14)}{G["b3_h"]}</h4>'
            f'<span class="helper num" style="margin:0;white-space:nowrap">{G["b3_upd"]}</span></div><span class="helper" style="margin:0">{G["b3_lo"]}</span>'
            f'<div style="display:flex;align-items:center;gap:8px;margin-top:2px"><span class="tchip ins ins-miss">{S["t_ins_types"]["miss"]}</span><span class="helper" style="margin:0">{G["b3_rank"]}</span></div>'
            f'<p class="bline" style="margin-top:2px">{G["b3_insight"]}</p><div class="bquotes">{quotes}</div>'
            f'<span class="helper" style="margin:6px 0 0;font-weight:500;color:#757575">{G["b3_more_h"]}</span>{others}<div class="bchips">'
            + "".join(f'<span class="tchip">{c}<b>{n}{G["b3_unit"]}</b></span>' for c, n in G["b3_chips"])
            + f'</div><div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap"><a class="blink" href="{tfn("T-List", L)}">{S["t_view_subs"]}</a><span class="bwhy" style="margin:0">{mi("spark", 12)} {G["b3_gen"]}</span></div></div></div>')

TTOP_LOGIC = """state = { o: -1, f: false };
  renderVals() {
    const v = { """ + DF_JS + """ };
    for (let i = 0; i < 6; i++) { v["s" + i] = this.state.o === i ? "" : "hide"; v["oc" + i] = this.state.o === i ? "on" : ""; v["t" + i] = () => this.setState({ o: this.state.o === i ? -1 : i }); }
    return v;
  }"""

def topic_rows(S, L):
    """The Topic-mode rows of the Group Dashboard (3 Nov: folded into T-DashGroup behind the live Topic / LO toggle)."""
    """GroupDashboard in Topic Dashboard mode — production's default — as the code renders it:
    chapter / topic / average score / completion per topic, the topic name opening the LO matrix.
    For AI Feedback data one column is added: the topic's feedback LO with its counts."""
    chips = "".join(f'<span class="tchip" style="padding-right:4px">{c}<span class="tx">{mi("close", 12, "#fff")}</span></span>' for c in S["t_dash_chips"])
    k1, k2, k3 = S["t_tp_fb_lbl"]
    rows = ""
    # What the class missed (PM, 20 Sep: merged here from the LO Dashboard's overview) — one line per
    # feedback LO under its counts; 7-1 opens the full insight with its quotes in an expanded row
    for i, (ch, tp, avg, comp, fb) in enumerate(S["t_tp_rows"]):
        if not fb:
            continue  # topics without an AI Feedback LO are left off the board (PM, 20 Sep: clearer demo)
        ins = S["t_tp_ins"].get(i)
        full = False  # a 詳しく Details expansion (full insight, quotes, counts) was here and was removed (PM, 20 Sep:
                      # the teacher checks the submissions themself; the line only has to alert them)
        if fb:
            lo, sub, wait, ret, hl, start, due = fb
            wait_chip = (f'<a class="tchip wait" href="{tfn("T-List", L)}">{k2} {wait}</a>' if wait != "0"
                         else f'<span class="tchip" style="color:#757575">{k2} {wait}</span>')
            # start and due dates under the LO name (PM, 20 Sep: display them here too)
            dates = f'<span class="tp-dates num">{mi("calendar", 13, "#9E9E9E")}{S["t_tp_start"]} {start}<span class="sep">・</span>{S["t_tp_due"]} {due}</span>'
            more = (f'<button class="tp-more {{{{oc{i}}}}}" onClick="{{{{t{i}}}}}">{S["t_tp_more"]}{mi("expandMore", 16)}</button>' if full else "")
            if ins:
                typ, text = ins
                ins_line = f'<span class="tp-ins"><span class="tchip ins ins-{typ}">{S["t_ins_types"][typ]}</span><span>{text}</span>{more}</span>'
            else:
                ins_line = ""
            cell = (f'<a class="cell-link" href="{tfn("T-List", L)}" style="display:block">{lo}</a>{dates}'
                    f'<span style="display:flex;gap:6px"><span class="tchip">{k1} {sub}</span>{wait_chip}'
                    f'<span class="tchip published">{k3} {ret}</span>'
                    f'<span class="tchip" style="color:#ED6C02;gap:2px" title="{S["t_hl_title"]}">{mi("star", 12)}{hl}</span></span>{ins_line}')
            if tp == S["t_tp71"]:
                # AI Practice: the topic's practice LO under the feedback LO with the same shape — name, start
                # date, count chips, one insight line (PM comment on T13, 27 Sep: add similar question LO stats
                # here as well). Counts come from practice sets only; ad hoc widget sessions are named apart.
                pl = S["p_tp_lbl"]; pv = S["p_tp_vals"]; ptyp, ptext = S["p_tp_ins"]
                pchips = "".join(f'<span class="tchip">{k} {v}</span>' for k, v in zip(pl, pv))
                cell += (f'<div style="margin-top:10px;padding-top:10px;border-top:1px dashed #E0E0E0">'
                         f'<a class="cell-link" href="{tfn("P-Detail", L)}" style="display:inline-flex;align-items:center;gap:6px">{mi("spark", 14)}{S["p_lo"]}</a>'
                         f'<span style="display:flex;gap:6px;flex-wrap:wrap">{pchips}</span>'
                         f'<span class="tp-ins"><span class="tchip ins ins-{ptyp}">{S["t_ins_types"][ptyp]}</span><a href="{tfn("T-DashGroup", L)}" style="color:inherit">{ptext}</a></span>'
                         f'</div>')  # the ad hoc widget line was here and was removed (PM, 28 Sep: not required)
        else:
            cell = f'<span class="cell-muted">{S["t_tp_none"]}</span>'
        rows += (f'<tr><td style="white-space:normal">{ch}</td>'
                 f'<td style="white-space:normal"><a class="cell-link" href="{tfn("T-DashGroup", L)}" title="{S["t_tp_open"]}">{tp}</a></td>'
                 f'<td style="width:170px">{progress(avg)}</td><td style="min-width:360px">{cell}</td>'
                 f'<td class="num" style="text-align:right;width:120px"><a href="{tfn("T-DashGroup", L)}">{comp}</a></td></tr>')
        if full:
            rows += f'<tr class="sub {{{{s{i}}}}}"><td colspan="5" style="padding:12px 16px 16px;white-space:normal">{class_missed(S, L)}</td></tr>'
    return chips, rows


def progress(v, tone=None):
    if v is None or v < 0:
        return '<span class="dd">--</span>'
    cls = tone if tone else ("good" if v > 50 else "warn")
    return f'<span class="progress"><span class="pct">{v}%</span><span class="bar"><i class="{cls}" style="width:{v}%"></i></span></span>'

TGRP_LOGIC = SG_LOGIC.replace("state = { hl: false, f: false, hi: false };", "state = { hl: false, f: false, hi: false, topic: false, o: -1 };").replace(
    "return { hlCls:", "const v = { hlCls:").replace(
    """closeF: () => this.setState({ f: false }), resetF: () => this.setState({ hl: false, f: false }) };\n  }""",
    """closeF: () => this.setState({ f: false }), resetF: () => this.setState({ hl: false, f: false }),
             topicMode: this.state.topic, loMode: !this.state.topic, tmCls: this.state.topic ? "on" : "", lmCls: this.state.topic ? "" : "on",
             toTopic: () => this.setState({ topic: true }), toLO: () => this.setState({ topic: false }) };
    for (let i = 0; i < 6; i++) { v["s" + i] = this.state.o === i ? "" : "hide"; v["oc" + i] = this.state.o === i ? "on" : ""; v["t" + i] = () => this.setState({ o: this.state.o === i ? -1 : i }); }
    return v;
  }""")
assert "topicMode" in TGRP_LOGIC

def t_dash_group(S, L):
    """GroupDashboard on topic 7-1, both modes on one board (3 Nov: T-DashTopic folded in behind the live
    Topic / LO toggle): LO mode is the student × LO matrix — regular LOs show Completed or a score as production
    does, the AI Feedback LOs the submission status in the marking tones; Topic mode is the per-topic table with
    the feedback LO's counts and the one insight line.
    matrix — regular LOs show Completed or a score as production does, the AI Feedback LOs show
    the submission status in the marking tones and a link into Submission Grading."""
    chips = "".join(f'<span class="tchip" style="padding-right:4px">{c}<span class="tx">{mi("close", 12, "#fff")}</span></span>' for c in S["t_dash_chips"])
    # a tile row sat at the top of the paper — production's Questions Solved via AI, then the AI
    # Feedback overview tiles — and was removed (PM, 20 Sep: not required); the matrix carries the counts
    # LO column headers
    heads = ""
    for name, kind, vals in S["t_mx_los"]:
        if kind == "fb":
            a, b, c, hl = vals
            k1, k2, k3 = S["t_fb_kv"]
            nm = f'<a class="lo-name" href="{tfn("T-List", L)}" title="{name}"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("rateReview", 12)}</span><span>{name}</span></a>'
            kv = (f'<span class="kv-line">{k1}: <b>{a}</b></span><span class="kv-line">{k2}: <b><a href="{tfn("T-List", L)}">{b}</a></b></span>'
                  f'<span class="kv-line">{k3}: <b>{c}</b><span style="display:inline-flex;align-items:center;gap:2px;margin-left:8px;color:#ED6C02">{mi("star", 12)}<b style="color:#ED6C02">{hl}</b></span></span>')
        elif kind == "prac":
            # AI Practice (24 Sep, C10.5): students with sets, sets, questions done · correct — from practice sets only
            a, b, c = vals
            k1, k2, k3 = S["p_mx_kv"]
            nm = f'<a class="lo-name" href="{tfn("P-Detail", L)}" title="{name}"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("spark", 12)}</span><span>{name}</span></a>'
            kv = f'<span class="kv-line">{k1}: <b>{a}</b></span><span class="kv-line">{k2}: <b>{b}</b></span><span class="kv-line">{k3}: <b>{c}</b></span>'
        else:
            a, b, c = vals
            k1, k2, k3 = S["t_lo_kv"]
            nm = f'<span class="lo-name" title="{name}"><span>{name}</span></span>'
            kv = f'<span class="kv-line">{k1}: <b>{a}</b></span><span class="kv-line">{k2}: <b><a href="#">{b}</a></b></span><span class="kv-line">{k3}: <b>{c}</b></span>'
        heads += f'<th><div class="lo-col">{nm}{kv}</div></th>'
    hist = f'<span title="{S["t_history"]}" style="display:flex">{mi("history", 16)}</span>'
    def cell(c):
        if c[0] == "prac":
            # the practice LO's cell: sets · done/total · correct with the accuracy bar; informal ad hoc sessions
            # (the widget's) kept apart and labelled, never merged (C10.5); no completion status
            _, sets, done, total, correct, adhoc = c[:6]
            # the informal ad hoc line was here and was removed (PM, 28 Sep: not required, per the T13 line)
            if not sets:
                return f'<span class="stat-cell miss"><span class="dd">--</span></span>'
            bc, bd = c[6] if len(c) > 6 else (correct, done)   # best single set (correct, answered)
            def score(cc, dd):
                acc = int(cc / dd * 100) if dd else 0
                return (f'<span class="num" style="font-size:13px">{cc}/{dd}</span>'
                        f'<span class="progress" style="min-width:0;width:140px"><span class="pct">{acc}%</span><span class="bar"><i class="good" style="width:{acc}%"></i></span></span>')
            # Latest Score = correct / answered across the student's sets so far; Highest Score = the best
            # single set — the toggle switches between them (PM, 28 Sep: a similar-questions LO has a score)
            return (f'<a class="stat-cell" href="{tfn("T-DashStudent", L)}" style="color:inherit;flex-wrap:wrap;height:auto;min-height:52px;padding:8px 10px;gap:4px 8px">'
                    f'<span class="tchip type">{S["p_sets_n"].format(n=sets)}</span>'
                    f'<sc-if value="{{{{lat}}}}" hint-placeholder-val="{{{{true}}}}">{score(correct, done)}</sc-if>'
                    f'<sc-if value="{{{{hi}}}}" hint-placeholder-val="{{{{false}}}}">{score(bc, bd)}</sc-if></a>')
        if c[0] == "none":
            return '<span class="stat-cell miss"><span class="dd">--</span></span>'
        if c[0] == "comp":
            spark = f'<span title="AI Tutor">{mi("spark", 16)}</span>' if len(c) > 1 and c[1] else ""
            return f'<span class="stat-cell"><span class="tchip published">{S["t_completed"]}</span><span class="grow">{spark}{hist}</span></span>'
        if c[0] == "score":
            _, sc, ai, failed = c
            spark = f'<span title="AI Tutor">{mi("spark", 16)}</span>' if ai else ""
            return f'<span class="stat-cell{" miss" if failed else ""}"><span class="score">{sc}</span><span class="grow">{spark}{hist}</span></span>'
        _, st, n, sec = c[:4]
        hl = len(c) > 4 and c[4]
        # the 自動返却 Auto-returned secondary chip is not shown in the matrix (PM, 20 Sep: not needed);
        # it stays in Submission Grading and on the student dashboard rows. 再提出 Resubmitted stays.
        sec_chip = f'<span class="tchip st-secondary" style="height:20px;padding:0 6px;font-size:11px">{S["t_sec"][sec]}</span>' if sec and sec != "auto" else ""
        # a highlighted cell (PM, 20 Sep: the ★ Highlighted block is merged into the matrix) shows the
        # teacher's few-word reason under the status and opens that submission's review screen
        star = ""  # the lone ★ beside the status was dropped (PM, 20 Sep): the reason line below carries the star
        why = f'<span class="hl-why" title="{S["t_gd"]["b5_open"]}">{hl}</span>' if isinstance(hl, str) and hl else ""
        href = tfn("T-Review", L) if hl else tfn("T-List", L)
        return (f'<a class="stat-cell{" hl" if hl else ""}" href="{href}" style="color:inherit">{st_chip(S, st)}{sec_chip}'
                f'<span class="grow">{star}{hist}</span>{why}</a>')
    def has_hl(cells):
        return any(c[0] == "fb" and len(c) > 4 and c[4] for c in cells)
    hide_attr = ' class="{{hideRow}}"'
    rows = "".join(
        f'<tr{"" if has_hl(cells) else hide_attr}><td class="stu-col"><div class="stu-cell"><a class="cell-link" href="{tfn("T-DashStudent", L)}">{name}</a></div></td>'
        + "".join(f'<td>{cell(c)}</td>' for c in cells) + '</tr>'
        for name, cells in S["t_mx_students"])
    hl_chip = f'<button class="tchip hlf {{{{hlCls}}}}" onClick="{{{{toggleHl}}}}" title="{S["t_hl_title"]}">{mi("star", 14)}{S["t_hl_only"]}</button>'
    # the whole Latest / Highest Score toggle is greyed out when nothing in the matrix carries a score (PM, 20 Sep)
    has_score = any(kind in ("score", "prac") for _, kind, _ in S["t_mx_los"])  # PM, 28 Sep: a practice LO has a score, so the toggle is live
    hi_dis = "" if has_score else f' class="dis" title="{S["t_no_scores"]}"'
    # two insight panels sat below the matrix (comments by criterion, requirements that stopped a
    # submission) and were removed (PM, 20 Sep: not required)
    # a "Not submitted" block (counts and names per LO) was first in the row and was removed (PM, 20 Sep):
    # the matrix header's 提出 12/30 and the tinted -- cells already carry it
    # a "Waiting on you" block (drafts awaiting approval per LO, oldest one's age) followed and was
    # removed too (PM, 20 Sep: not required) — the matrix header's 確認待ち count and Submission Grading carry it
    # the OVERVIEW PAPER (AI Feedback · this week) sat here with its blocks; every block was removed or
    # merged in turn (PM, 20 Sep): not-submitted, waiting, acted-on — not required; ★ highlighted — merged
    # into the matrix cells; what the class missed — merged into the Topic Dashboard (T10), where the
    # teacher lands. This board is the matrix alone now.
    body = tnav(S, "dash") + f'''<div class="tmain">
<div class="tscroll">
  {dash_head(S, L, "T-DashGroup", 0)}
  <div style="display:flex;flex-direction:column;gap:24px">
    <div>{dash_filter(S)}<div class="chiplist">{chips}<a href="#" style="margin-left:4px">{S["t_reset"]}</a></div></div>
    <sc-if value="{{{{topicMode}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpaper" style="padding:16px">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:16px">
        <span class="tsearch">{mi("search", 20, "#757575")}<span>{S["t_tp_search"]}</span></span>
        {dash_modes(S, L)}
      </div>
      <div class="table-scroll"><table class="m tight"><thead><tr>{"".join(f"<th{' style=text-align:right' if i == 4 else ''}>{c}</th>" for i, c in enumerate(S["t_tp_cols"]))}</tr></thead>
        <tbody>{topic_rows(S, L)[1]}</tbody></table></div>
      <p class="helper" style="margin:10px 0 0">{S["t_tp_help"]}</p>
    </div></sc-if>
    <sc-if value="{{{{loMode}}}}" hint-placeholder-val="{{{{true}}}}"><div class="tpaper" style="padding:16px">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:16px">
        <span class="tsearch">{mi("search", 20, "#757575")}<span>{S["t_dash_search"]}</span></span>
        {dash_modes(S, L)}
      </div>
      <div style="display:flex;align-items:center;justify-content:flex-start;gap:16px;margin:16px 0 12px">
        <span class="toggle-group{" dis" if not has_score else ""}">{(f'<button class="{{{{latCls}}}}" onClick="{{{{setLat}}}}">{S["t_score_modes"][0]}</button><button class="{{{{hiCls}}}}" onClick="{{{{setHi}}}}">{S["t_score_modes"][1]}</button>' if has_score else f'<span{hi_dis}>{S["t_score_modes"][0]}</span><span{hi_dis}>{S["t_score_modes"][1]}</span>')}</span>
        {hl_chip}
      </div>
      <div class="matrix"><table>
        <thead><tr><th class="stu-col"><div class="stu-head">{S["t_stu_name"]}</div></th>{heads}</tr></thead>
        <tbody>{rows}</tbody>
      </table></div>
      <p class="helper" style="margin:10px 0 0">{S["t_matrix_help"]}</p>
    </div></sc-if>
  </div>
</div>
</div>'''
    return tpage(S, "T-DashGroup", S["t_titles"]["dg"], body, TGRP_LOGIC)

def t_dash_student(S, L):
    """StudentDashboard: the student list on the left, the selected student's page on the
    right — filter row, the production chapter / topic table with its expandable LO rows
    (the AI Feedback LOs show their status where a score would be), then this student's AI
    Feedback overview: counts, the submissions with links into the review, and the by-criterion
    profile of the comments they received."""
    sel = S["t_students"][0]
    roster = "".join(
        f'<a class="sl-item{" on" if i == 0 else ""}" href="{tfn("T-DashStudent", L)}">{n}<span class="sl-sub">{g}</span></a>'
        for i, (n, g) in enumerate(S["t_students"]))
    def sub_val(v):
        if v == "comp":
            return '<span class="dd">--</span>'  # production shows Completed here for an unscored LO; with a Status column it moves there (PM, 21 Sep)
        if v == "--":
            return '<span class="dd">--</span>'
        if v == "resub":
            return '<span class="dd">--</span>'  # a feedback LO has no highest score; the attempt count sits with the submission date (PM, 21 Sep)
        if v.startswith("fb:"):
            return '<span class="dd">--</span>'  # a feedback LO has no score; its status has its own column (PM, 21 Sep)
        if v == "prac":
            return f'<span class="num">{S["p_stu_score"]}</span>'  # AI Practice, Latest: correct / answered across the student's sets (PM, 28 Sep: no "correct" label)
        if v == "prac_hi":
            return f'<span class="num">{S["p_stu_high"]}</span>'  # AI Practice, Highest: the student's best single set (PM, 28 Sep: add highest score)
        return v
    ind = ""
    for ch, tp, date, avg, comp, open_, los in S["t_ind_rows"]:
        ind += (f'<tr><td style="width:44px;padding-right:0"><span class="ticon sm">{mi("expandLess" if open_ else "expandMore", 20)}</span></td>'
                f'<td style="white-space:normal">{ch}</td><td style="white-space:normal">{tp}</td><td class="num">{date if date != "--" else "<span class=dd>--</span>"}</td>'
                f'<td style="width:170px">{progress(avg)}</td><td class="num" style="text-align:right">{comp}</td></tr>')
        if open_:
            def fb_cells(n, a, b):
                """Returned / Comments / Criteria / action for a feedback LO row; -- for the others
                (PM, 20 Sep: the details fit into the table as columns, not a row beneath)."""
                det = S["t_stu_det"].get(n) if a.startswith("fb:") else None
                dd = '<span class="dd">--</span>'
                if a == "prac":
                    # AI Practice (24 Sep, C10.5): status derived from the sets, never a completion flag; the sets behind the ▾
                    status = (f'<span style="display:flex;gap:4px;align-items:center;flex-wrap:wrap"><span class="tchip wait">{S["p_stu_status_prog"]}</span></span>'
                              f'<span class="cell-muted num" style="display:block;font-size:12px;margin-top:4px">{S["p_stu_sets_line"]}</span>')
                    return (f'<td>{status}</td><td class="fcrit"><span class="dd">--</span></td>'
                            f'<td style="text-align:right;padding-left:0"><a class="tbtn sm" style="height:24px;padding:0 6px;min-width:0" href="{tfn("T-DashGroup", L)}">{S["p_stu_view"]}</a></td>')
                if not det:
                    done = f'<span class="tchip published">{S["t_completed"]}</span>' if a == "comp" else dd
                    return f'<td>{done}</td><td>{dd}</td><td></td>'
                sub_dt, ret_dt, cm, good, imp, fixed, crit, hl, act = det
                Lb = S["t_stu_det_lbl"]
                cms = f'<b style="font-weight:500">{cm}</b> <span class="cell-muted" style="font-size:12px">{Lb["good"]} {good} ・ {Lb["imp"]} {imp}' + (f' ・ {Lb["fixed"]} {fixed}' if fixed else "") + '</span>'
                # Status column (PM, 21 Sep): the status chip, its secondary chip, and the date of that status beneath
                ret_day = (ret_dt.split(",")[0] if "," in ret_dt else ret_dt.split(" ")[0]) if ret_dt else ""
                st_key = a[3:]
                sec_key = "resub" if b == "resub" else ("auto" if n in S["t_stu_auto"] else "")
                sec_chip = f'<span class="tchip st-secondary" style="height:20px;padding:0 6px;font-size:11px">{S["t_sec"][sec_key]}</span>' if sec_key else ""
                when = f'<span class="cell-muted num" style="display:block;font-size:12px;margin-top:4px">{Lb["ret"]} {ret_day}</span>' if ret_day else ""
                ver = S["t_stu_ver"].get(n, "")
                when += f'<span class="cell-muted num" style="display:block;font-size:12px;margin-top:4px">{S["t_stu_ver_lbl"]}: {ver}</span>' if ver else ""
                status = f'<span style="display:flex;gap:4px;align-items:center;flex-wrap:wrap">{st_chip(S, st_key)}{sec_chip}</span>{when}'
                # the comment count (3 ・ 良い点 1 ・ 改善点 2) was a column and was dropped (PM, 21 Sep: not useful);
                # the flagged criteria stay — they say where this student stumbles
                return (f'<td>{status}</td>'
                        f'<td class="fcrit">{crit}</td>'
                        f'<td style="text-align:right;padding-left:0"><a class="tbtn sm" style="height:24px;padding:0 6px;min-width:0" href="{tfn("T-Review", L)}">{act}</a></td>')
            def lo_name(n, a):
                det = S["t_stu_det"].get(n) if a.startswith("fb:") else None
                hl = det[7] if det else ""
                # a feedback LO's name links to its overview in Submission Grading (PM, 20 Sep)
                name = f'<a class="cell-link" href="{tfn("T-List", L)}">{n}</a>' if det else n
                if a == "prac":
                    name = f'<a class="cell-link" href="{tfn("P-Detail", L)}" style="display:inline-flex;align-items:center;gap:6px"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("spark", 12)}</span>{n}</a>'
                return name + (f'<span class="hl-why" style="display:block;margin-top:2px">{hl}</span>' if hl else "")
            def sub_date(d, b):
                return d + (f'<span class="cell-muted" style="display:block;font-size:12px">{S["t_resub_n"]}</span>' if b == "resub" else "")
            inner = "".join(
                f'<tr><td style="white-space:normal">{lo_name(n, a)}</td><td class="num">{sub_date(d, b)}</td><td>{sub_val(a)}</td><td>{sub_val(b)}</td>{fb_cells(n, a, b)}</tr>' for n, d, a, b in los)
            ind += (f'<tr class="sub"><td colspan="6"><table class="m inner"><colgroup><col class="c-lo"><col class="c-sub"><col class="c-sc"><col class="c-sc"><col class="c-st"><col class="c-cr"><col class="c-act"></colgroup><thead><tr>'
                    + "".join(f'<th>{c}</th>' for c in S["t_sub_cols"])
                    + f'</tr></thead><tbody>{inner}</tbody></table></td></tr>')
    # a separate AI Feedback paper (count tiles, a submissions table, a by-criterion profile) sat below the
    # production table and was merged into the LO rows above (PM, 20 Sep: merge into the existing matrix)
    body = tnav(S, "dash") + f'''<div class="tmain">
<div class="tscroll">
  {dash_head(S, L, "T-DashStudent", 1)}
  <div class="split">
    <div class="stu-list"><div class="sl-hd">{S["t_stu_list"]}<span class="ticon sm primary">{mi("personAdd", 20)}</span></div>{roster}</div>
    <div style="display:flex;flex-direction:column;gap:24px;min-width:0">
      <h2 class="dash-h2">{sel[0]}<span class="helper" style="display:inline;margin-left:10px">{sel[1]}</span></h2>
      {dash_filter(S)}
      <div class="tpaper" style="overflow:hidden"><div class="table-scroll"><table class="m tight">
        <thead><tr><th style="width:44px"></th>{"".join(f"<th{' style=text-align:right' if i == 4 else ''}>{c}</th>" for i, c in enumerate(S["t_ind_cols"]))}</tr></thead>
        <tbody>{ind}</tbody></table></div></div>
    </div>
  </div>
</div>
</div>'''
    return tpage(S, "T-DashStudent", S["t_titles"]["ds"], body, logic=DFILT_LOGIC)

TSET_LOGIC = """state = { pub: false, editing: false, review: true, resub: true, pre: true, lvl: 1, m0: true, m1: true, m2: true };
  renderVals() {
    const t = (k) => () => { const p = {}; p[k] = !this.state[k]; this.setState(p); };
    return {
      pubOn: this.state.pub, pubOff: !this.state.pub, doPublish: () => this.setState({ pub: true }),
      editing: this.state.editing, openEdit: () => this.setState({ editing: true }), closeEdit: () => this.setState({ editing: false }),
      rv: this.state.review ? "on" : "", rvOff: !this.state.review, toggleRv: t("review"),
      rs: this.state.resub ? "on" : "", rsOn: this.state.resub, toggleRs: t("resub"),
      pr: this.state.pre ? "on" : "", prOn: this.state.pre, togglePr: t("pre"),
      c0: this.state.m0 ? "on" : "", c1: this.state.m1 ? "on" : "", c2: this.state.m2 ? "on" : "",
      l0: this.state.lvl === 0 ? "on" : "", l1: this.state.lvl === 1 ? "on" : "", l2: this.state.lvl === 2 ? "on" : "", l3: "",
      sl0: () => this.setState({ lvl: 0 }), sl1: () => this.setState({ lvl: 1 }), sl2: () => this.setState({ lvl: 2 }), sl3: () => {},
      t0: t("m0"), t1: t("m1"), t2: t("m2"),
    };
  }"""

def t_settings(S, L):
    """The LO's Settings tab (PM, 20 Sep): what the Add LO dialog collected, read-only in the
    Back Office's key-value pattern — General Info, Settings, publishing state — with Edit
    settings reopening the dialog prefilled. Content (material, requirements, criteria) is the
    other tab."""
    def kv(rows):
        out = ""
        for k, v in rows:
            if v == "__desc__":
                v = f'<span style="display:block;max-width:640px;line-height:1.6">{S["t_v_desc"]}</span>'
            elif v == "__status__":
                v = (f'<sc-if value="{{{{pubOff}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tchip unpublished">{S["t_unpub"]}</span></sc-if>'
                     f'<sc-if value="{{{{pubOn}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip published">{S["t_pub"]}</span></sc-if>')
            elif v == "__course__":
                # the window is the course's (PM, 22 Sep): one line per course this book is assigned to, and the way there
                per_course = "".join(f'<span style="display:block;line-height:1.7">{c}: <span class="num">{w}</span> <span class="cell-muted">・ {r}</span></span>' for c, w, r in S["t_set_courses"])
                v = (f'<span style="display:block;color:#757575;font-size:13px;margin-bottom:2px">{S["t_set_course_lead"]}</span>{per_course}'
                     f'<a class="tbtn sm" href="{tfn("T-CourseBook", L)}" style="margin:6px 0 0 -10px">{mi("calendar", 16)}{S["t_edit_dates"]}</a>')
            out += f'<dt>{k}</dt><dd>{v}</dd>'
        return f'<dl class="tkv" style="max-width:none">{out}</dl>'
    edit = f'<button class="tbtn sm" onClick="{{{{openEdit}}}}">{mi("edit", 18)}{S["t_edit"]}</button>'
    body = tnav(S) + f'''<div class="tmain">
<div class="tscroll">
  {lo_head(S, L, "T-Settings", 1, pub=False, edit_action=True)}
  <div style="display:flex;flex-direction:column;gap:16px">
    <p class="helper" style="margin:-8px 0 0">{S["t_set_note"]}</p>
    <div class="tpaper"><div class="ph"><h3>{S["t_dlg_general"]}</h3>{edit}</div><div class="pb">{kv(S["t_set_gen"])}</div></div>
    <div class="tpaper"><div class="ph"><h3>{S["t_dlg_settings"]}</h3>{edit}</div><div class="pb">{kv(S["t_set_set"])}</div></div>
    <div class="tpaper"><div class="ph"><h3>{S["t_set_h_status"]}</h3></div><div class="pb">{kv(S["t_set_status"])}</div></div>
  </div>
</div>
<sc-if value="{{{{pubOn}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status">{mi("checkCircle", 20)}{S["t_pub_snack"]}</div></sc-if>
<sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}">{lo_dialog(S, L, edit=True)}</sc-if>
</div>'''
    return tpage(S, "T-Settings", S["t_titles"]["set"], body, logic=TSET_LOGIC)


# ---------- Course Management (CourseList → CourseDetail › Books → CourseBookDetail: LO Availability) ----------
# The submission window moved from the LO to the course (PM, 22 Sep). Production already has the page for
# it: Course › Books › <book> shows "Learning Objectives Availability" — chapter / topic / LO / start / end,
# edited in bulk (Edit Date → Save), importable and exportable as CSV. These three boards are that flow, as
# the syllabus squad renders it, with the AI Feedback LOs carrying their window there and nowhere else.

def course_head(S, L, screen, crumbs, title, acts=""):
    return f'''{tcrumbs(S, screen, crumbs)}
  <div class="tphead"><h1>{title}</h1><div class="acts">{acts}</div></div>'''

def qr_svg(data, size=120):
    """A real QR code (error correction H, margin 1 — QRCode.toCanvas's options in AIClassShare) as an inline SVG."""
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=1, border=1)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {n} {n}" shape-rendering="crispEdges" role="img" aria-label="QR {data}" '
            f'style="display:block"><rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="#212121"/></svg>')

TSHARE_LOGIC = """state = { share: false, copied: false };
  renderVals() {
    return { shareOpen: this.state.share, openShare: () => this.setState({ share: true, copied: false }),
             closeShare: () => this.setState({ share: false, copied: false }),
             copied: this.state.copied, copyCode: () => this.setState({ copied: true }) };
  }"""

TCOURSES_LOGIC = """state = { share: false, copied: false, add: false, created: false };
  renderVals() {
    return { shareOpen: this.state.share, openShare: () => this.setState({ share: true, copied: false }),
             closeShare: () => this.setState({ share: false, copied: false }),
             copied: this.state.copied, copyCode: () => this.setState({ copied: true }),
             addOpen: this.state.add, openAdd: () => this.setState({ add: true, created: false }),
             closeAdd: () => this.setState({ add: false }), saveAdd: () => this.setState({ add: false, created: true }),
             created: this.state.created, notCreated: !this.state.created };
  }"""

def add_course_dialog(S, L):
    """DialogUpsertCourse in ADD mode — a full-screen MDialogCustom: the title bar, the form on one paper
    (MPaperSectionWrapper › CourseForm), Cancel / Save in the footer. CourseForm's fields in its order:
    the course icon (AvatarInputHF), a dashed divider, Course Name (required), Location (SelectLocationInputHF —
    chips, a tree dialog behind it), Teaching Method (required; Individual / Group), Course Type, Subject,
    Book (multiple; the Adaptive switch that BookOrAdaptiveClass adds when the AI-learning feature is on is
    left out — PM, 23 Sep: remove). Drawn filled in,
    a third class of the statistics course linking the same book — Save adds it to the list."""
    name, method, ctype, subj = S["t_new_course"]
    chip = lambda t: f'<span class="tchip filled" style="height:26px">{t}<span style="display:inline-flex;width:16px;height:16px;border-radius:50%;background:#BDBDBD;color:#fff;align-items:center;justify-content:center;margin-left:2px">{mi("close", 12)}</span></span>'
    return f'''<sc-if value="{{{{addOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tfull" role="dialog" aria-label="{S["t_add_title"]}">
  <div class="tfull-head"><h2>{S["t_add_title"]}</h2><button class="ticon" onClick="{{{{closeAdd}}}}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</button></div>
  <div class="tfull-body">
    <div class="tform">
      <div style="display:flex;justify-content:center">
        <span style="position:relative;width:112px;height:112px">
          <span style="width:112px;height:112px;border-radius:50%;background:#E3F2FD;color:#0B79D0;display:flex;align-items:center;justify-content:center">{mi("library", 44)}</span>
          <span class="ticon" style="position:absolute;right:-4px;bottom:-4px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.3);color:#616161">{mi("camera", 20)}</span>
        </span>
      </div>
      <div style="border-top:1px dashed #BDBDBD"></div>
      {field(S["t_f_cname"], name, required=True)}
      {field(S["t_f_loc"], chip(S["t_loc_val"]), extra=' style="height:auto;min-height:40px;padding:6px 14px;gap:6px;flex-wrap:wrap"')}
      {field(S["t_f_method"], method, required=True, icon="expandMore")}
      {field(S["t_f_ctype"], ctype, icon="expandMore")}
      {field(S["t_f_subj"], subj, icon="expandMore")}
      {field(S["t_f_cbook"], chip(S["t_book"]), icon="expandMore", extra=' style="height:auto;min-height:40px;padding:6px 14px;gap:6px;flex-wrap:wrap"')}
    </div>
  </div>
  <div class="tfull-foot"><button class="tbtn" onClick="{{{{closeAdd}}}}">{S["t_cancel"]}</button><button class="tbtn contained" onClick="{{{{saveAdd}}}}">{S["t_save"]}</button></div>
</div></sc-if>
<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status" style="z-index:130">{mi("checkCircle", 20)}{S["t_created_msg"]}</div></sc-if>'''

def tcourse_logic(S):
    """T7's logic: Share Access, the ⋮ menu, the Books / Student tabs, and the per-student extension dialog
    (ext = the row index it is open for, -1 closed; extSavedFor = the row whose due date was extended)."""
    import json
    names = json.dumps([r[0] for r in S["t_stu_rows"]], ensure_ascii=False)
    n = len(S["t_stu_rows"])
    opens = ", ".join(f"openExt{i}: () => this.setState({{ ext: {i}, extSaved: false }})" for i in range(n))
    dones = ", ".join(f"extDone{i}: this.state.extSavedFor === {i}" for i in range(n))
    return f"""state = {{ share: false, copied: false, tab: "books", menu: false, ext: -1, extSaved: false, extSavedFor: -1 }};
  renderVals() {{
    const names = {names};
    return {{ shareOpen: this.state.share, openShare: () => this.setState({{ share: true, copied: false, menu: false }}),
             closeShare: () => this.setState({{ share: false, copied: false }}),
             menuOpen: this.state.menu, toggleMenu: () => this.setState({{ menu: !this.state.menu }}),
             copied: this.state.copied, copyCode: () => this.setState({{ copied: true }}),
             booksOn: this.state.tab === "books", stuOn: this.state.tab === "students", libOn: this.state.tab === "lib", tabLib: this.state.tab === "lib" ? "on" : "", showLib: () => this.setState({{ tab: "lib" }}),
             tabBooks: this.state.tab === "books" ? "on" : "", tabStu: this.state.tab === "students" ? "on" : "",
             showBooks: () => this.setState({{ tab: "books" }}), showStu: () => this.setState({{ tab: "students" }}),
             extOpen: this.state.ext >= 0, extName: this.state.ext >= 0 ? names[this.state.ext] : (this.state.extSavedFor >= 0 ? names[this.state.extSavedFor] : ""),
             closeExt: () => this.setState({{ ext: -1 }}), saveExt: () => this.setState({{ ext: -1, extSaved: true, extSavedFor: this.state.ext }}),
             extSaved: this.state.extSaved, {opens}, {dones} }};
  }}"""

def ext_dialog(S, L):
    """V2 proposal (24 Sep: per-student due-date extension is common in higher education and lives at the
    study plan's student level, not in the course's dates). Opened from a row on the Student tab: the
    course's AI Feedback LOs with their window, and one editable end date for this student; the first row is
    drawn already moved a week later. Save → snackbar and a chip on the student's row."""
    rows = ""
    first = True
    for ch, topics in S["t_av_rows"]:
        for tp, los in topics:
            for name, kind, start, end, resub in los:
                if kind != "fb" or not end: continue
                own = end
                extra = ""
                if first:
                    # the extension itself: a week after the course's end date
                    d = end.split(",")[0]; y, m, dd = d.split("/")
                    import datetime
                    nd = datetime.date(int(y), int(m), int(dd)) + datetime.timedelta(days=7)
                    own = f"{nd.year}/{nd.month:02d}/{nd.day:02d},{end.split(',')[1]}"
                    extra = f'<span class="tchip type" style="margin-left:8px">{S["t_ext_plus"]}</span>'
                    first = False
                rows += (f'<tr><td style="white-space:normal;min-width:220px"><span class="name-cell"><span class="lm-type" style="width:22px;height:22px;flex:0 0 22px">{mi("rateReview", 14)}</span><span style="font-weight:500">{name}</span></span></td>'
                         f'<td class="num" style="white-space:nowrap;color:#757575">{start} – {end}</td>'
                         f'<td style="white-space:nowrap"><span style="display:inline-flex;align-items:center"><input class="tinput" style="width:170px;height:36px;padding:0 8px;font-size:13px" value="{own}">{extra}</span></td></tr>')
    head = "".join(f"<th>{c}</th>" for c in S["t_ext_cols"])
    saved = S["t_ext_saved"].replace("{name}", "{{extName}}")
    return f'''<sc-if value="{{{{extOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim">
  <div class="dlg" style="max-width:820px">
    <div class="dlg-head"><h2 style="display:flex;align-items:center;gap:10px">{S["t_ext_title"]} — {{{{extName}}}}<span class="tchip new">{S["t_ext_v2"]}</span></h2><button class="ticon" onClick="{{{{closeExt}}}}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</button></div>
    <div class="dlg-body">
      <div class="alert info">{mi("info", 20, "#2196F3")}<span>{S["t_ext_lead"]}</span></div>
      <div class="tpaper" style="overflow:hidden"><div class="table-scroll"><table class="m" style="font-size:13px"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></div>
    </div>
    <div class="dlg-foot"><button class="tbtn" onClick="{{{{closeExt}}}}">{S["t_cancel"]}</button><button class="tbtn contained" onClick="{{{{saveExt}}}}">{S["t_save"]}</button></div>
  </div>
</div></sc-if>
<sc-if value="{{{{extSaved}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status" style="z-index:130">{mi("checkCircle", 20)}{saved}</div></sc-if>'''

def student_tab(S, L):
    """StudentTab.tsx as production lays it out: the 生徒情報 Student Info head with its 変更 Action menu
    (StudentsListAction), the name search and filter chips (StudentsListFormFilterAdvanced), then
    StudentsListTable — checkbox, Student Name (a link), Academic Year, Location, Enrollment Date
    (yyyy/LL/dd - yyyy/LL/dd), Class, School — production's columns minus Study Plan: with the course's dates
    auto-creating the study plan and enrolling every student (24 Sep), the column has nothing to say to a
    university tenant. A 参加方法 Joined via column was drawn and dropped (PM, 23 Sep). One row action is
    added as a V2 proposal: 期限を延長 Extend due date → a dialog that moves this student's end date only."""
    chips = "".join(f'<span class="tchip">{f}{mi("expandMore", 16)}</span>' for f in S["t_stu_filters"])
    head = ('<th style="width:44px;padding:0 8px"><span class="check"><span class="cbx"></span></span></th>'
            + "".join(f"<th>{c}</th>" for c in S["t_stu_cols"]) + '<th style="width:56px"></th>')
    trs = ""
    for i, (name, sid, year, loc, period, cls, school, plan, how, detail) in enumerate(S["t_stu_rows"]):
        done = f'<sc-if value="{{{{extDone{i}}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip type" style="margin-top:4px">{mi("event", 12)}{S["t_ext_chip"]}</span></sc-if>'
        trs += (f'<tr><td style="padding:0 8px"><span class="check"><span class="cbx"></span></span></td>'
                f'<td><a class="cell-link" href="{tfn("T-DashStudent", L)}">{name}</a><br><span class="cell-muted" style="font-size:12px">{sid}</span>{done}</td>'
                f'<td>{year}</td><td>{loc}</td><td class="num" style="white-space:nowrap">{period}</td><td>{cls}</td><td>{school}</td>'
                f'<td style="text-align:right;padding:6px 12px"><button class="ticon sm" style="color:#757575" onClick="{{{{openExt{i}}}}}" title="{S["t_ext_action"]}">{mi("event", 20)}</button></td></tr>')
    return f'''<div style="display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;height:36px">
      <h3 style="margin:0;font-size:16px;font-weight:500">{S["t_stu_h"]}</h3>
      <span class="tbtn outlined">{S["t_stu_action"]}{mi("expandMore", 18)}</span>
    </div>
    <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
      <span class="tsearch" style="flex:0 1 360px">{mi("search", 20, "#757575")}<span>{S["t_stu_search"]}</span></span>
      <span style="display:flex;gap:8px">{chips}</span>
    </div>
    <div class="tpaper" style="overflow:hidden">
      <div class="table-scroll"><table class="m" style="font-size:13px"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>
      <div class="pagination"><span>{S["t_rows_pp"]} 10</span><span>1-{len(S["t_stu_rows"])} / {len(S["t_stu_rows"])}</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
    </div>
  </div>'''

def share_dialog(S, L):
    """AIClassShare (src/squads/syllabus/@share/aiTutor/components/AIClassShare.tsx), the AI Tutor class page's
    Share Access dialog, opened for the course: the QR code students scan to join (Download), a divider, the
    class code to type instead (Copy → snackbar), Close. Under sc-if so the board renders closed; the row's
    share icon / the header's button open it."""
    return f'''<sc-if value="{{{{shareOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim">
  <div class="dlg" style="max-width:520px">
    <div class="dlg-head"><h2>{S["t_share"]}</h2><button class="ticon" onClick="{{{{closeShare}}}}" aria-label="{S["t_close"]}">{mi("close", 24)}</button></div>
    <div class="dlg-body" style="gap:0;padding:24px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:16px">
        <div><div style="font-size:14px;font-weight:500">{S["t_share"]}</div><div class="cell-muted" style="font-size:12px;margin-top:2px">{S["t_share_qr"]}</div></div>
        <span class="tbtn outlined">{mi("fileDownload", 18)}{S["t_download"]}</span>
      </div>
      <div style="margin-top:16px;width:fit-content;border:1px solid #E0E0E0;border-radius:4px;padding:8px">{qr_svg(S["t_class_code"], 136)}</div>
      <hr style="border:0;border-top:1px solid #E0E0E0;margin:24px 0">
      <div style="font-size:14px;font-weight:500">{S["t_code"]}</div><div class="cell-muted" style="font-size:12px;margin-top:2px">{S["t_share_code"]}</div>
      <div style="display:flex;gap:16px;align-items:center;margin-top:16px">
        <span class="field" style="flex:1 1 auto"><span class="lbl">{S["t_code"]}</span><span class="in num" style="color:#757575;letter-spacing:1px">{S["t_class_code"]}</span></span>
        <button class="tbtn outlined" onClick="{{{{copyCode}}}}">{mi("contentCopy", 18)}{S["t_copy"]}</button>
      </div>
    </div>
    <div class="dlg-foot"><button class="tbtn" style="color:#212121" onClick="{{{{closeShare}}}}">{S["t_close"]}</button></div>
  </div>
</div></sc-if>
<sc-if value="{{{{copied}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status" style="z-index:130">{mi("checkCircle", 20)}{S["t_copied"]}</div></sc-if>'''

def t_courses(S, L):
    """CourseList: page title, keyword search, Add course, the course table (Course Name with its avatar,
    Teaching Method, Course Type, Subject). Two courses share the statistics book — the Thursday and the
    Friday class — so the same LOs run on two schedules, which is what the move to the course is for."""
    head = f'<th class="idx">#</th>' + "".join(f"<th>{c}</th>" for c in S["t_cm_cols"]) + '<th style="width:56px"></th>'
    trs = ""
    for i, (name, method, ctype, subj, shared) in enumerate(S["t_cm_rows"]):
        av = f'<span class="avatar" style="background:{"#E3F2FD" if shared else "#F5F5F5"};color:{"#0B79D0" if shared else "#757575"}">{mi("library", 16)}</span>'
        nm = f'<a class="cell-link" href="{tfn("T-Course", L)}">{name}</a>' if shared else f'<span>{name}</span>'
        # ClassListTable's actions column: MIconButtonBase + ShareIcon (color primary) → AIClassShare; here it opens the same dialog for the course
        share = (f'<button class="ticon sm" style="color:#2196F3" onClick="{{{{openShare}}}}" title="{S["t_share"]}">{mi("share", 20)}</button>' if shared
                 else f'<span class="ticon sm" style="color:#BDBDBD" title="{S["t_share"]}">{mi("share", 20)}</span>')
        trs += (f'<tr><td class="idx num">{i+1}</td><td><span class="name-cell">{av}{nm}</span></td>'
                f'<td>{method}</td><td>{ctype}</td><td>{subj}</td><td style="text-align:right;padding:6px 12px">{share}</td></tr>')
    n = len(S["t_cm_rows"]); nname, nmethod, nctype, nsubj = S["t_new_course"]
    new_row = (f'<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}"><tr class="just-created">'
               f'<td class="idx num" style="box-shadow:inset 3px 0 0 #2196F3">{n+1}</td><td><span class="name-cell"><span class="avatar">{mi("library", 16)}</span><a class="cell-link" href="{tfn("T-Course", L)}">{nname}</a></span></td>'
               f'<td>{nmethod}</td><td>{nctype}</td><td>{nsubj}</td><td style="text-align:right;padding:6px 12px">'
               f'<button class="ticon sm" style="color:#2196F3" onClick="{{{{openShare}}}}" title="{S["t_share"]}">{mi("share", 20)}</button></td></tr></sc-if>')
    trs += new_row
    count = (f'<sc-if value="{{{{notCreated}}}}" hint-placeholder-val="{{{{true}}}}"><span>1-{n} / {n}</span></sc-if>'
             f'<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}"><span>1-{n+1} / {n+1}</span></sc-if>')
    body = tnav(S, "cm") + f'''<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "T-Courses", [])}
  <div class="tphead"><h1>{S["t_cm"]}</h1></div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:16px">
    <span class="tsearch">{mi("search", 20, "#757575")}<span>{S["t_cm_search"]}</span></span>
    <span style="display:flex;gap:8px"><button class="tbtn contained" onClick="{{{{openAdd}}}}">{mi("add", 18)}{S["t_cm_add"]}</button><span class="ticon">{mi("more", 24)}</span></span>
  </div>
  <div class="tpaper" style="overflow:hidden">
    <div class="table-scroll"><table class="m"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>
    <div class="pagination"><span>{S["t_rows_pp"]} 10</span>{count}<span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
  </div>
</div>
</div>
{share_dialog(S, L)}
{add_course_dialog(S, L)}'''
    return tpage(S, "T-Courses", S["t_titles"]["courses"], body, logic=TCOURSES_LOGIC)

def t_course(S, L):
    """CourseDetail, Books tab (production's first tab when course-book is on): the course's name, its ⋮
    (Edit / Assign Books), the tabs Books · Study Plan · Lesson · Student · Class · Settings, the info alert
    that says the LO dates are set per book, and the book table — the book name opens its availability page."""
    def tab(i, t):
        if i == 0: return f'<button class="tab {{{{tabBooks}}}}" onClick="{{{{showBooks}}}}">{t}</button>'
        if i == 3: return f'<button class="tab {{{{tabStu}}}}" onClick="{{{{showStu}}}}">{t}</button>'
        return f'<span class="tab">{t}</span>'
    tabs = "".join(tab(i, t) for i, t in enumerate(S["t_c_tabs"])) + f'<button class="tab {{{{tabLib}}}}" onClick="{{{{showLib}}}}">{S["t_lib_tab"]}<span class="tchip new" style="margin-left:6px">{S["t_new"]}</span></button>'
    # Course reference library (3 Nov, change list P2; [S28] T2/Q4, [S31] F7, [S33]): one entity, two uses — grounding and quote check
    lib_rows = "".join(f'<tr><td><span style="display:flex;align-items:center;gap:10px"><span class="fi" style="width:32px;height:32px;border-radius:4px;background:{"#E8F5E9" if k == "book" else "#FEEBEE"};color:{"#1B7F3B" if k == "book" else "#C62828"};display:inline-flex;align-items:center;justify-content:center">{mi("library" if k == "book" else "description", 18)}</span><span>{n}<span class="cell-muted" style="display:block;font-size:12px">{m}</span></span></span></td>'
                       f'<td><span class="tchip published">{mi("checkCircle", 12, "#1B7F3B")}{m.split("・")[-1].split("·")[-1].strip()}</span></td><td><span class="switch{" on" if g else ""}"><span class="track"></span></span></td><td><span class="switch{" on" if q else ""}"><span class="track"></span></span></td></tr>' for n, m, k, g, q in S["t_lib_files"])
    lib = f'''<div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper"><div class="ph"><h3>{S["t_lib_h"]}</h3><span class="tbtn sm">{mi("add", 18)}{S["t_lib_add"]}</span></div>
      <div class="pb" style="padding-top:8px"><p class="helper" style="margin:0 0 10px">{S["t_lib_note"]}</p>
        <div class="table-scroll"><table class="m"><thead><tr>{"".join(f"<th>{c}</th>" for c in S["t_lib_cols"])}</tr></thead><tbody>{lib_rows}</tbody></table></div>
        <div class="alert warn" style="margin-top:12px">{mi("info", 20, "#ED6C02")}<span>{S["t_lib_rights"]}</span></div>
      </div></div></div>'''
    row = (f'<tr><td class="idx num">1</td><td><a class="cell-link" href="{tfn("T-CourseBook", L)}">{S["t_book"]}</a></td></tr>')
    body = tnav(S, "cm") + f'''<div class="tmain">
<div class="tscroll">
  {course_head(S, L, "T-Course", [(S["t_cm"], tfn("T-Courses", L)), (S["t_course_name"], None)], S["t_course_name"],
               f'<span style="position:relative"><button class="ticon" onClick="{{{{toggleMenu}}}}" aria-label="More">{mi("more", 24)}</button>'
               f'<sc-if value="{{{{menuOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="right:0;top:40px;min-width:220px">'
               f'<span class="it">{mi("edit", 20, "#757575")}{S["t_c_menu"][0]}</span><span class="it">{mi("library", 20, "#757575")}{S["t_c_menu"][1]}</span>'
               f'<button class="it" onClick="{{{{openShare}}}}">{mi("qrCode", 20, "#757575")}{S["t_share"]}</button></div></sc-if></span>')}
  <div class="tabs">{tabs}</div>
  <sc-if value="{{{{booksOn}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-direction:column;gap:16px">
    <h3 style="margin:0;font-size:16px;font-weight:500">{S["t_c_books_h"]}</h3>
    <div class="tpaper" style="overflow:hidden">
      <div class="table-scroll"><table class="m"><thead><tr><th class="idx">#</th><th>{S["t_c_book_cols"][0]}</th></tr></thead><tbody>{row}</tbody></table></div>
      <div class="pagination"><span>{S["t_rows_pp"]} 10</span><span>1-1 / 1</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
    </div>
  </div></sc-if>
  <sc-if value="{{{{stuOn}}}}" hint-placeholder-val="{{{{false}}}}">{student_tab(S, L)}</sc-if>
  <sc-if value="{{{{libOn}}}}" hint-placeholder-val="{{{{false}}}}">{lib}</sc-if>
</div>
</div>
{share_dialog(S, L)}
{ext_dialog(S, L)}'''
    return tpage(S, "T-Course", S["t_titles"]["course"], body, logic=tcourse_logic(S))

TAV_LOGIC = """state = { edit: false, saved: false };
  renderVals() {
    return { editing: this.state.edit, viewing: !this.state.edit, saved: this.state.saved,
             openEdit: () => this.setState({ edit: true, saved: false }), cancelEdit: () => this.setState({ edit: false }),
             saveEdit: () => this.setState({ edit: false, saved: true }) };
  }"""

def av_table(S, L, edit=False):
    """CourseBookDetailContent's LO Availability table: chapter and topic cells span their rows as the
    production table merges them; each LO has its type icon; Start / End show as text, or as inputs in
    edit mode. One column is added for AI Feedback: 再提出締切 Resubmission Due — the resubmission date
    had nowhere else to go once dates left the LO (proposal, not yet decided by the PM)."""
    icon = {"lo": "lo", "link": "link", "flash": "flash", "fb": "rateReview", "prac": "spark", "paper": "edit"}
    def cell(v, kind="date"):
        if edit and kind == "date":
            return f'<input class="tinput" style="width:150px;height:36px;padding:0 8px;font-size:13px" value="{v}" placeholder="{S["t_av_ph"]}">'
        if not v:
            return f'<span class="dd">{S["t_av_none"]}</span>'
        return f'<span class="num">{v}</span>'
    trs = ""
    for ci, (ch, topics) in enumerate(S["t_av_rows"]):
        ch_rows = sum(len(los) for _, los in topics)
        first_ch = True
        for tp, los in topics:
            first_tp = True
            for name, kind, start, end, resub in los:
                cells = ""
                if first_ch:
                    cells += f'<td class="idx num" rowspan="{ch_rows}">{ci+1}</td><td rowspan="{ch_rows}" style="white-space:normal;vertical-align:top;width:170px;min-width:170px">{ch}</td>'
                    first_ch = False
                if first_tp:
                    cells += f'<td rowspan="{len(los)}" style="white-space:normal;vertical-align:top;border-left:1px solid #E0E0E0;width:170px;min-width:170px">{tp}</td>'
                    first_tp = False
                fb = kind == "fb"
                fb_chip = f'<span class="tchip type" style="margin-left:4px">{S["t_type_fb"]}</span>' if fb else (f'<span class="tchip type" style="margin-left:4px">{S["p_type_short"]}</span>' if kind == "prac" else "")
                bold = ' style="font-weight:500"' if fb else ""
                lo_cell = (f'<span class="name-cell"><span class="lm-type{" ppr" if kind == "paper" else ""}" style="width:22px;height:22px;flex:0 0 22px">{mi(icon[kind], 14)}</span>'
                           f'<span{bold}>{name}</span>{fb_chip}</span>')
                if not start and not end and kind != "prac":   # an LO added to the book after the dates were set: no window yet
                    # (a practice LO shows no dates at all — PM, 27 Sep: unconfirmed whether the type has a start/due concept)
                    lo_cell += f'<span class="cell-muted" style="display:block;font-size:12px;margin:4px 0 0 30px">{mi("warning", 14, "#C77700")} {S["t_av_nodates"]}</span>'
                    if edit: lo_cell = lo_cell.replace(S["t_av_nodates"], S["t_av_nodates"].split(" ・ ")[0].split(" · ")[0])
                if resub is None:
                    rs = f'<span class="dd">{S["t_av_none"]}</span>'
                elif resub == "off":
                    rs = f'<span class="cell-muted">{S["t_av_off"]}</span>'
                else:
                    rs = cell(resub)
                cells += (f'<td style="border-left:1px solid #E0E0E0;white-space:normal;min-width:220px">{lo_cell}</td>'
                          f'<td style="border-left:1px solid #E0E0E0;padding:12px 10px">{cell(start)}</td><td style="padding:12px 10px">{cell(end)}</td><td style="padding:12px 10px">{rs}</td>')
                trs += f'<tr>{cells}</tr>'
    head = f'<th class="idx">#</th>' + "".join(f"<th>{c}</th>" for c in S["t_av_cols"])
    return f'''<div class="tpaper" style="overflow:hidden">
      <div class="table-scroll"><table class="m"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>
      <div class="pagination"><span>{S["t_rows_pp"]} 10</span><span>1-3 / 3</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
    </div>'''

def t_coursebook(S, L):
    """CourseBookDetail: breadcrumb Course Management / course / book, the book as the title, then the
    section head 学習項目の公開期間 with Edit Date and Import/Export (ActionPanelV2); Edit Date turns the
    date cells into inputs and swaps the actions for Cancel / Save; Save shows production's success
    snackbar. Click 編集 — it works."""
    acts_view = (f'<sc-if value="{{{{viewing}}}}" hint-placeholder-val="{{{{true}}}}"><span style="display:flex;gap:8px">'
                 f'<button class="tbtn outlined" onClick="{{{{openEdit}}}}">{mi("calendar", 18)}{S["t_lo_av_edit"]}</button>'
                 f'<span class="tbtn outlined">{mi("cloudUp", 18)}{S["t_imp_exp"]}</span></span></sc-if>')
    acts_edit = (f'<sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}"><span style="display:flex;gap:8px">'
                 f'<button class="tbtn outlined" onClick="{{{{cancelEdit}}}}">{S["t_cancel"]}</button>'
                 f'<button class="tbtn contained" onClick="{{{{saveEdit}}}}">{S["t_save"]}</button></span></sc-if>')
    body = tnav(S, "cm") + f'''<div class="tmain">
<div class="tscroll">
  {course_head(S, L, "T-CourseBook", [(S["t_cm"], tfn("T-Courses", L)), (S["t_course_name"], tfn("T-Course", L)), (S["t_book"], None)], S["t_book"])}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;height:40px">
      <h3 style="margin:0;font-size:16px;font-weight:500">{S["t_lo_av"]}</h3>{acts_view}{acts_edit}
    </div>
    <div class="alert info">{mi("info", 20, "#2196F3")}<span>{S["t_av_shared"]} {S["t_av_source"]}<br><span class="cell-muted" style="font-size:13px">{S["t_av_fb_help"]}</span></span></div>
    <sc-if value="{{{{viewing}}}}" hint-placeholder-val="{{{{true}}}}">{av_table(S, L)}</sc-if>
    <sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}">{av_table(S, L, edit=True)}</sc-if>
  </div>
</div>
<sc-if value="{{{{saved}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack" role="status">{mi("checkCircle", 20)}{S["t_av_saved"]}</div></sc-if>
</div>'''
    return tpage(S, "T-CourseBook", S["t_titles"]["cbook"], body, logic=TAV_LOGIC)

TBUILDERS = {"T-Book": t_book, "T-Dialog": t_dialog, "T-Material": t_material, "T-Settings": t_settings,
             "T-Courses": t_courses, "T-Course": t_course, "T-CourseBook": t_coursebook,
             "T-Queue": t_queue, "T-List": t_list, "T-Review": t_review,
             "T-DashGroup": t_dash_group, "T-DashStudent": t_dash_student}


# =====================================================================================
# AI PRACTICE — the Similar Questions Practice LO (RISO first; here fitted into the Kindai course)
# Source: jamessim-source/AIpractice — docs/prototype-plan.md, docs/c10-finalized-logic.md (PRD C10,
# PM decisions of 24 Sep), contract/openapi.yaml, mock-service/seed.py, and the clickable prototype
# prototype/sqp-prototype.html (branch `prototype`). The logic below is that prototype's, redrawn on this
# canvas's production components: Book Management, Course Management, the dashboards, the student app.
# The bank is statistics (Topic 7-1 相関分析) so the practice LO sits in the same book as the rest.
# =====================================================================================

P_JA = dict(
    # names
    p_type="類題演習 LO", p_type_short="類題演習", p_type_en="Similar Questions Practice LO",
    p_lo="第7回 類題演習（相関分析）", p_src_lo="第7回 講義資料", p_src_lo_full="第7回 講義資料（PDF）",
    p_src_chip="演習の元", p_ai="AI",
    # Back Office — Add LO dialog
    p_dlg_title="学習目標（LO）を追加", p_dlg_name="第7回 類題演習（相関分析）", p_dlg_ext="—",
    p_dlg_desc="第7回 講義資料（PDF）の問題を切り取ると、AIが類題を集めて演習セットをつくります。何度でもセットを追加できます。",
    p_f_link="リンク元の LO", p_link_req="必須", p_link_hint="この教材の中で「演習の元として利用可」がオンの LO だけが表示されます。すでに他の類題演習 LO にリンクされている LO も選べます。",
    p_link_none="この教材に対象の LO がありません。先に PDF LO の「演習の元として利用可」をオンにしてください。",
    p_empty_lbl="対象 LO がないときの表示",
    p_hidden="この種類では非表示：満点、合格点、手動採点、AI Tutor、パスワード。生徒にはセット数・解答数・正解数だけを表示し、完了ステータスはありません。",
    p_cant_save="保存できません：類題演習 LO は作成時に対象 LO へのリンクが必要です。",
    p_gate="Syllabus_BackOffice_AIPractice ・ syllabus.ai_practice.is_enabled",
    p_gate_note="フラグとテナント設定の両方がオンのときだけ、この種類が選べます。",
    # Back Office — source LO settings
    p_src_type="学習目標（PDF 学習ガイド付き）", p_src_pages="24ページ ・ 公開中",
    p_tog="演習の元として利用可", p_tog_desc="生徒はこの LO の PDF から類題演習セットを作れます。既定はオフ。",
    p_tog_locked="オフにできません：生徒がすでに演習セットを作成しています。",
    p_linked_by="リンクされている類題演習 LO", p_linked_none="まだこの LO にリンクする類題演習 LO はありません。",
    p_src_kv=[("種類", "学習目標"), ("学習ガイド", "第7回_講義資料.pdf ・ 24ページ"), ("AI Tutor", "オフ"), ("公開期間", "__course__")],
    # Back Office — practice LO detail
    p_det_kv_link="リンク元の LO", p_det_sets="生徒が作ったセット数", p_det_sets_v="7 セット（生徒 5人 / 30人）",
    p_det_comp="完了ステータス", p_det_comp_v="なし（仕様 ・ PRD C3）", p_det_over="先生・管理者による操作", p_det_over_v="なし ・ セットの削除・変更・再生成はできません",
    p_det_visible="生徒アプリでの見え方", p_det_visible_v="トピック「7-1　相関分析」の中に ✦ バッジと「類題演習」タグ付きのカードとして表示されます。セット数だけを示し、完了チップはありません。",
    p_det_dates="公開期間", p_det_dates_v="コース管理で開始日を設定（終了日なし ・ 締切のない LO）", p_det_dash="ダッシュボードで見る",
    p_det_stock="用意された類題", p_det_stock_v="出典 3問 ・ 在庫は生徒に表示しません",
    # dashboards
    p_dash_col="類題演習", p_mx_kv=["セットのある生徒", "セット", "解答 ・ 正解"], p_mx_none="--",
    p_sets_n="{n}セット", p_done_of="{d}/{t}問", p_correct_n="正解 {c}", p_adhoc_n="非公式 {n}回", p_acc="正答率",
    p_tp_line="✦ 第7回 類題演習 ・ セットのある生徒 5/30 ・ セット 7 ・ 解答 28問 ・ 正解 22問",
    p_no_due="締切なし", p_tp_start_v="2026/11/06 09:00",
    p_tp_lbl=["セットのある生徒", "セットを完了した生徒"], p_tp_vals=["5人 / 30人", "3人 / 30人"],
    p_tp_ins=("miss", "Q3「相関と因果」の正答率が 45% と最も低い（11問中 5問正解）。Q1・Q2 は 85% 以上。"),
    p_tp_adhoc="ウィジェットでの練習（セット外）2人",
    p_stu_sets_line="セット 2（完了 1 ・ 途中 1）", p_stu_status_prog="途中", p_stu_status_done="完了", p_stu_view="セット一覧",
    p_stu_score="6/8", p_stu_high="5/6",
    # student — course / to-do
    p_lt="類題演習", p_course_sub="第7回 講義資料 の PDF から ・ 2セット", p_todo_chip="セット2 つづき 2/4",
    # student — practice LO screen
    p_questions="問題数", p_correct="正解数", p_round_line="1回 10問ずつ ・ {d}/{t}問 解答 ・ 間違い {w}問",
    p_sets_h="セット", p_set_n="セット{i}", p_done="完了", p_notdone="未完了", p_q_n="{d}/{t}問", p_correct_q="正解 {c}問",
    p_print="印刷する", p_add_set="演習を追加する", p_create_set="演習セットをつくる", p_from_pdf="第7回 講義資料 の PDF から",
    p_history="学習履歴", p_hist_row="{r}/{n}問 正解", p_hist=[("11月9日 14:02", 1, 5, 6)],
    p_cta_done_note="セット1 は完了しています", p_cta_print="セット1 を印刷する", p_cta_print2="セット2 を印刷する",
    p_cta_resume_note="セット2 ・ つづき（2/4）", p_resume="つづきから始める", p_start="演習を始める",
    p_no_status="セットは何度でも追加できます。",
    # student — crop
    p_crop_title="第7回 講義資料（PDF）", p_crop_mode="演習をつくる", p_crop_hint="PDF の問題を枠で囲んでください（複数可）。学習ガイド画面の「Mana AI」クロップと同じ操作です。",
    p_crop_pages="p.12–14 / 24", p_crop_cta="演習をつくる →", p_frames_n="{n}か所 選択中", p_frames_none="枠を1つ以上選ぶと「演習をつくる」が押せます",
    p_pdf_h="7-1 相関分析 — 演習問題", p_pdf_sub="第7回 講義資料 p.12–14",
    # student — setup
    p_setup_title="切り取った範囲", p_dest="追加先", p_count="問題数", p_per_q="問 × {k}問題", p_max_per="1問につき 最大 {m}問",
    p_total="全部で {n}問つくります", p_cap_hint="上限は選んだ範囲でいちばん少ない在庫に合わせています。",
    p_create="演習を作る", p_question="問題", p_one="1問",
    p_nomatch_t="この範囲の類題は用意されていません。", p_nomatch_b="問題全体が枠に入るように切り取って、もう一度お試しください。",
    p_nomatch_h="セットは作成されません。生成へのフォールバックはありません。", p_recrop="もう一度 切り取る", p_demo_nomatch="DEMO：一致なし",
    p_demo_match="DEMO：一致あり",
    # student — wait / practice
    p_making="作成中", p_collecting="類題を集めています…", p_wait_note="作成のときだけ表示します。読み取りだけなら待たせません。",
    p_practice="類題演習", p_one_attempt="1回だけ答えられます", p_next="次へ →", p_end_round="この回を終える",
    p_correct_bang="正解！", p_correct_is="正解は {ci}", p_round_done="演習 おわり！", p_round_sum="{n}問のうち {r}問 正解",
    p_set_done="このセットは完了しました", p_back_sets="セット一覧に戻る", p_q_of="{i} / {n}",
    # student — print
    p_sheet_title="類題演習 セット1（6問）", p_sheet_chip="印刷プレビュー ・ PDF は都度再生成", p_q_label="問{n}",
    p_sheet_foot="出典の問題と在庫数は印刷しません。", p_print_btn="印刷する", p_close="閉じる",
    # titles
    p_titles={"dialog": "BO — LOを追加（類題演習）", "src": "BO — 元の LO の設定（演習の元として利用可）", "det": "BO — 類題演習 LO の詳細",
              "sets": "類題演習 — セット一覧", "crop": "類題演習 — PDF を切り取る", "setup": "類題演習 — 切り取った範囲", "wait": "類題演習 — 作成中",
              "prac": "類題演習 — 解く", "print": "類題演習 — 印刷", "msets": "モバイル — 類題演習 セット一覧", "mcrop": "モバイル — PDF を切り取る",
              "msetup": "モバイル — 切り取った範囲", "mwait": "モバイル — 作成中", "mprac": "モバイル — 解く"},
)

P_EN = dict(
    p_type="Similar Questions Practice LO", p_type_short="Similar Questions Practice", p_type_en="Similar Questions Practice LO",
    p_lo="Session 7 similar-questions practice (correlation)", p_src_lo="Session 7 lecture slides", p_src_lo_full="Session 7 lecture slides (PDF)",
    p_src_chip="source", p_ai="AI",
    p_dlg_title="Add Learning Objective", p_dlg_name="Session 7 similar-questions practice (correlation)", p_dlg_ext="—",
    p_dlg_desc="Crop questions from the Session 7 lecture slides (PDF) and the AI collects similar questions into a practice set. Add as many sets as you like.",
    p_f_link="Linked source LO", p_link_req="required", p_link_hint="Only LOs in this book with \"Available as practice source\" turned on are offered. An LO already linked by another practice LO stays available.",
    p_link_none="No eligible LOs in this book. Turn on \"Available as practice source\" on a PDF LO first.",
    p_empty_lbl="Empty state",
    p_hidden="Hidden for this type: max score, grade to pass, manual grading, AI Tutor, password. Students see sets, questions done and questions correct — no completion status.",
    p_cant_save="Cannot save: a Similar Questions Practice LO must be linked to an eligible LO when created.",
    p_gate="Syllabus_BackOffice_AIPractice · syllabus.ai_practice.is_enabled",
    p_gate_note="The type is offered only when the feature flag and the tenant setting are both on.",
    p_src_type="Learning Objective (with study-guide PDF)", p_src_pages="24 pages · Published",
    p_tog="Available as practice source", p_tog_desc="Students can build similar-question practice sets from this LO's PDF. Default off.",
    p_tog_locked="Cannot be turned off: students already have practice sets.",
    p_linked_by="Linked by (Similar Questions Practice LOs)", p_linked_none="No practice LO links to this LO yet.",
    p_src_kv=[("Type", "Learning Objective"), ("Study guide", "Session7_lecture_slides.pdf · 24 pages"), ("AI Tutor", "Off"), ("Availability", "__course__")],
    p_det_kv_link="Linked source LO", p_det_sets="Sets created by students", p_det_sets_v="7 sets (5 of 30 students)",
    p_det_comp="Completion status", p_det_comp_v="None by design (PRD C3)", p_det_over="Teacher / admin override", p_det_over_v="None · sets cannot be deleted, altered or regenerated",
    p_det_visible="Visible to students as", p_det_visible_v="A card in topic \"7-1 · Correlation analysis\" with the ✦ badge and the tag \"Similar Questions Practice\". It shows the set count only; there is no completion chip.",
    p_det_dates="Availability", p_det_dates_v="Start date set in Course Management (no end date — an LO without a deadline)", p_det_dash="Open in the dashboard",
    p_det_stock="Prepared similar questions", p_det_stock_v="3 source questions · stock is never shown to students",
    p_dash_col="Similar Questions Practice", p_mx_kv=["Students with sets", "Sets", "Done · correct"], p_mx_none="--",
    p_sets_n="{n} sets", p_done_of="{d}/{t} questions", p_correct_n="{c} correct", p_adhoc_n="{n} informal", p_acc="Accuracy",
    p_tp_line="✦ Session 7 similar-questions practice · students with sets 5/30 · sets 7 · answered 28 · correct 22",
    p_no_due="No due date", p_tp_start_v="6 Nov 2026, 09:00",
    p_tp_lbl=["Students with sets", "Students who completed their sets"], p_tp_vals=["5 of 30", "3 of 30"],
    p_tp_ins=("miss", "Q3 \"Correlation and causation\" has the lowest accuracy at 45% (5 of 11 correct). Q1 and Q2 are above 85%."),
    p_tp_adhoc="Ad hoc widget practice (outside sets): 2 students",
    p_stu_sets_line="2 sets (1 completed · 1 in progress)", p_stu_status_prog="In progress", p_stu_status_done="Completed", p_stu_view="View sets",
    p_stu_score="6/8", p_stu_high="5/6",
    p_lt="Practice", p_course_sub="From the Session 7 lecture slides PDF · 2 sets", p_todo_chip="Set 2 · continue 2/4",
    p_questions="Questions", p_correct="Correct", p_round_line="10 per round · {d}/{t} answered · {w} wrong",
    p_sets_h="Sets", p_set_n="Set {i}", p_done="Done", p_notdone="Not done", p_q_n="{d}/{t} questions", p_correct_q="{c} correct",
    p_print="Print set", p_add_set="Add practice", p_create_set="Create practice set", p_from_pdf="from the Session 7 lecture slides PDF",
    p_history="History", p_hist_row="{r}/{n} correct", p_hist=[("9 Nov, 14:02", 1, 5, 6)],
    p_cta_done_note="Set 1 is completed", p_cta_print="Print set 1", p_cta_print2="Print set 2",
    p_cta_resume_note="Set 2 · continue (2/4)", p_resume="Continue", p_start="Start practice",
    p_no_status="Sets can be added at any time.",
    p_crop_title="Session 7 lecture slides (PDF)", p_crop_mode="Make practice", p_crop_hint="Draw frames around the questions in the PDF (several allowed). Same gesture as the \"Mana AI\" crop on the study-guide screen.",
    p_crop_pages="p.12–14 / 24", p_crop_cta="Make practice →", p_frames_n="{n} selected", p_frames_none="Select at least one frame to enable \"Make practice\"",
    p_pdf_h="7-1 Correlation analysis — exercises", p_pdf_sub="Session 7 lecture slides p.12–14",
    p_setup_title="Cropped range", p_dest="Add to", p_count="Questions", p_per_q=" per question × {k}", p_max_per="up to {m} per question",
    p_total="{n} questions in total", p_cap_hint="The maximum follows the question with the least stock in your selection.",
    p_create="Create practice", p_question="question", p_one="1",
    p_nomatch_t="Similar questions are not available for this range.", p_nomatch_b="Please ensure your crop contains the question in full and try again.",
    p_nomatch_h="No set is created. There is no generative fallback.", p_recrop="Crop again", p_demo_nomatch="DEMO: no match",
    p_demo_match="DEMO: match",
    p_making="Creating", p_collecting="Collecting similar questions…", p_wait_note="Shown for creation only, never for read-only transitions.",
    p_practice="Similar questions", p_one_attempt="One attempt per question", p_next="Next →", p_end_round="Finish this round",
    p_correct_bang="Correct!", p_correct_is="The correct answer is {ci}", p_round_done="Round complete!", p_round_sum="{r} of {n} correct",
    p_set_done="This set is completed", p_back_sets="Back to sets", p_q_of="{i} / {n}",
    p_sheet_title="Similar questions · Set 1 (6 questions)", p_sheet_chip="Print preview · PDF re-rendered on demand", p_q_label="Q{n}",
    p_sheet_foot="Source question and stock counts are not printed.", p_print_btn="Print", p_close="Close",
    p_titles={"dialog": "BO — Add LO (Similar Questions Practice)", "src": "BO — Source LO settings (Available as practice source)", "det": "BO — Similar Questions Practice LO detail",
              "sets": "Practice — sets", "crop": "Practice — crop the PDF", "setup": "Practice — cropped range", "wait": "Practice — creating",
              "prac": "Practice — solve", "print": "Practice — print", "msets": "Mobile — practice sets", "mcrop": "Mobile — crop the PDF",
              "msetup": "Mobile — cropped range", "mwait": "Mobile — creating", "mprac": "Mobile — solve"},
)
JA.update(P_JA); EN.update(P_EN)

# The bank: three source questions on the Session 7 slides (p.12–14), stock 4 / 3 / 2, so the shallowest-stock
# cap is visible (cropping all three gives max 2). Content in JA and EN; the correct option index is fixed.
P_BANK = [
    {"id": "sq_r", "page": 12, "label": ("問1 相関係数の解釈", "Q1 Interpreting r"), "variants": [
        (("相関係数 r = 0.82 のとき、2変数の関係として最も適切なものはどれか。", "For r = 0.82, which best describes the relationship between the two variables?"),
         (("強い正の相関", "Strong positive correlation"), ("弱い正の相関", "Weak positive correlation"), ("強い負の相関", "Strong negative correlation"), ("相関なし", "No correlation")), 0,
         ("r が 0.7 を超えると一般に強い相関とされ、符号が正なので正の相関。", "r above about 0.7 is generally called strong, and the sign is positive.")),
        (("相関係数 r = −0.15 のとき、最も適切なものはどれか。", "For r = −0.15, which is the best description?"),
         (("強い負の相関", "Strong negative correlation"), ("弱い負の相関", "Weak negative correlation"), ("強い正の相関", "Strong positive correlation"), ("完全な相関", "Perfect correlation")), 1,
         ("絶対値が 0.2 未満なのでほとんど相関がなく、符号が負。", "An absolute value under 0.2 is barely any correlation, and the sign is negative.")),
        (("相関係数 r = −0.91 のとき、最も適切なものはどれか。", "For r = −0.91, which is the best description?"),
         (("弱い負の相関", "Weak negative correlation"), ("相関なし", "No correlation"), ("強い負の相関", "Strong negative correlation"), ("強い正の相関", "Strong positive correlation")), 2,
         ("絶対値が 0.9 を超えるので強い相関、符号が負。", "An absolute value above 0.9 is a strong correlation, and the sign is negative.")),
        (("相関係数 r が取りうる値の範囲はどれか。", "What is the range of values the correlation coefficient r can take?"),
         (("0 以上 1 以下", "0 to 1"), ("−1 以上 1 以下", "−1 to 1"), ("−∞ から ∞", "−∞ to ∞"), ("0 以上 100 以下", "0 to 100")), 1,
         ("相関係数は共分散を両標準偏差の積で割った値で、−1 から 1 の範囲に収まる。", "r is the covariance divided by the product of the two standard deviations, which stays between −1 and 1.")),
    ]},
    {"id": "sq_scatter", "page": 13, "label": ("問2 散布図の読み取り", "Q2 Reading a scatter plot"), "variants": [
        (("散布図で点が右下がりに並ぶとき、相関係数の符号はどれか。", "When the points of a scatter plot run downward to the right, what is the sign of r?"),
         (("正", "Positive"), ("負", "Negative"), ("0", "Zero"), ("決まらない", "Cannot be told")), 1,
         ("一方が増えると他方が減る関係なので負の相関。", "One variable falls as the other rises, so the correlation is negative.")),
        (("散布図で点がほぼ水平に散らばっているとき、相関係数はどれに近いか。", "When the points are scattered almost horizontally, what is r close to?"),
         (("1", "1"), ("−1", "−1"), ("0", "0"), ("0.5", "0.5")), 2,
         ("x が変わっても y の傾向が変わらないので、相関はほとんどない。", "y shows no trend as x changes, so there is almost no correlation.")),
        (("散布図で点がほぼ一直線上に右上がりに並ぶとき、相関係数はどれに近いか。", "When the points lie almost on a straight line rising to the right, what is r close to?"),
         (("0", "0"), ("−1", "−1"), ("0.3", "0.3"), ("1", "1")), 3,
         ("直線に近く右上がりなので、1 に近い強い正の相関。", "Nearly a straight rising line means a strong positive correlation close to 1.")),
    ]},
    {"id": "sq_cause", "page": 14, "label": ("問3 相関と因果", "Q3 Correlation and causation"), "variants": [
        (("アイスクリームの売上と水難事故の件数に正の相関がある。最も適切な解釈はどれか。", "Ice-cream sales and drowning accidents are positively correlated. Which interpretation is best?"),
         (("アイスクリームが事故の原因である", "Ice cream causes the accidents"), ("事故がアイスクリームの売上を増やす", "Accidents increase ice-cream sales"), ("気温など第三の変数の影響の可能性がある", "A third variable such as temperature may drive both"), ("相関があるので因果もある", "Correlation implies causation")), 2,
         ("両方に影響する第三の変数（気温）を疑うのが妥当。相関は因果を意味しない。", "Suspect a third variable (temperature) that affects both. Correlation does not imply causation.")),
        (("相関係数が高いとき、必ず言えることはどれか。", "When r is high, which statement is always true?"),
         (("一方が他方の原因である", "One variable causes the other"), ("2変数は直線的に関連している", "The two variables are linearly related"), ("外れ値はない", "There are no outliers"), ("サンプルサイズが十分である", "The sample size is sufficient")), 1,
         ("高い相関が示すのは直線的な関連の強さだけで、因果・外れ値・標本サイズは別の話。", "A high r shows only the strength of a linear relationship; causation, outliers and sample size are separate questions.")),
    ]},
]
def pl(pair, L):
    return pair[0] if L == "ja" else pair[1]

# Set 1 (completed, 6 questions): Q1 ×4 + Q2 ×2 — 5 correct. Set 2 (in progress, 4 questions): Q2 v3, Q3 v1, Q3 v2, Q1 v1
# — the first two answered (1 correct), the last two open. The student resumes at the third.
P_SET1 = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1)]
P_SET2 = [(1, 2), (2, 0), (2, 1), (0, 0)]
def pq(ref):
    sq, v = ref
    return P_BANK[sq]["variants"][v]

# ---------- Back Office ----------
def p_dialog(S, L):
    """DialogCreateLearningMaterial with the new sub-type chosen (C10.3 'Add learning material'): the type
    select reads 類題演習 LO, General Info as for any LO, and in Settings the required 'Linked source LO'
    picker fed by the book's eligible LOs (one radio option here — the Session 7 slides PDF, marked 演習の元),
    with production's empty-state copy noted, the hidden-fields note and the flag/tenant-setting gate.
    Confirm goes to the new LO's page. Cancel back to the tree."""
    pick = (f'<div class="tpaper" style="padding:0;overflow:hidden;border:1px solid #BDBDBD;box-shadow:none">'
            f'<button class="check on" style="width:100%;padding:12px 14px;gap:12px" onClick="{{{{noop}}}}"><span class="cbx" style="border-radius:50%">{mi("check", 14, "#fff")}</span>'
            f'<span class="lm-type">{mi("lo", 16)}</span><span style="flex:1 1 auto;text-align:left">{S["p_src_lo"]}</span>'
            f'<span class="tchip type">{S["p_src_chip"]}</span><span class="cell-muted" style="font-size:12px">p.1–24</span></button></div>'
            f'<span class="helper">{S["p_link_hint"]}</span>')
    dialog = f'''<div class="tscrim">
  <div class="dlg">
    <div class="dlg-head"><h2>{S["p_dlg_title"]}</h2><a class="ticon" href="{tfn("T-Book", L)}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</a></div>
    <div class="dlg-body">
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_general"]}</h3>
        <div class="lm-grid">
          <label class="field"><span class="lbl">{S["t_dlg_select"]} <span class="req">*</span></span><span class="in" style="gap:8px"><span class="lm-type" style="width:22px;height:22px">{mi("spark", 14)}</span>{S["p_type"]}<span class="tchip new">{S["t_new"]}</span><span class="gr">{mi("expandMore", 22)}</span></span></label>
          {field(S["t_f_name"], S["p_dlg_name"], required=True)}
          <div class="span2">{field(S["t_f_desc"], S["p_dlg_desc"], area=True)}</div>
          {field(S["t_f_ext"], S["t_ph_ext"], placeholder=True)}
        </div>
        <span class="helper" style="display:flex;gap:6px;align-items:center;margin-top:10px">{mi("lock", 14, "#9E9E9E")}<span class="num">{S["p_gate"]}</span> ・ {S["p_gate_note"]}</span>
      </div>
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_settings"]}</h3>
        <div class="settings-list">
          <div class="setting">
            <span class="setting-label" style="font-weight:500">{S["p_f_link"]} <span class="req" style="color:#F44336">*</span> <span class="cell-muted" style="font-weight:400;font-size:12px">{S["p_link_req"]}</span></span>
            {pick}
            <span class="helper" style="color:#9E9E9E;display:flex;gap:6px;align-items:flex-start"><span style="flex:0 0 auto;margin-top:2px">{mi("info", 14, "#9E9E9E")}</span><span><b style="color:#757575">{S["p_empty_lbl"]}:</b> {S["p_link_none"]}</span></span>
          </div>
        </div>
      </div>
    </div>
    <div class="dlg-foot"><a class="tbtn" href="{tfn("T-Book", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("P-Detail", L)}">{S["t_confirm"]}</a></div>
  </div>
</div>'''
    return tpage(S, "P-Dialog", S["p_titles"]["dialog"], book_page(S, L, "P-Dialog", extra=dialog), logic='state = {}; renderVals(){ return { noop: () => {} }; }')

def p_head(S, L, screen, name, type_chip, crumbs, acts=""):
    return f'''{tcrumbs(S, screen, crumbs)}
  <div class="tphead">
    <h1>{name}{type_chip}<span class="tchip published">{S["t_pub"]}</span></h1>
    <div class="acts">{acts}<span class="ticon">{mi("more", 24)}</span></div>
  </div>
  <div class="tabs"><span class="tab">{S["t_lo_tabs"][0]}</span><span class="tab on">{S["t_lo_tabs"][1]}</span></div>'''

P_SRC_LOGIC = """state = { on: true };
  renderVals() { return { tg: this.state.on ? "on" : "", tgOn: this.state.on, toggle: () => {} }; }"""

def p_source(S, L):
    """The source LO's Settings tab (C10.3 'LO detail / edit — source LO'): production's read-only settings
    for a Learning Objective with a study-guide PDF, plus the eligibility switch 'Available as practice source'
    — on, and locked with the reason because students already have sets — and 'Linked by', listing the
    practice LO that points here. Shown only for supported types (v1: a PDF LO), default off."""
    kv = ""
    for k, v in S["p_src_kv"]:
        if v == "__course__":
            v = f'{S["t_course_name"]} ・ 2026/11/06 09:00 – ・ <a href="{tfn("T-CourseBook", L)}">{S["t_edit_dates"]}</a>'
        kv += f'<dt>{k}</dt><dd>{v}</dd>'
    body = tnav(S) + f'''<div class="tmain">
<div class="tscroll">
  {p_head(S, L, "P-Source", S["p_src_lo"], f'<span class="tchip type">{mi("lo", 14)}{S["p_src_type"]}</span>',
          [(S["t_bm"], tfn("T-Book", L)), (S["t_book"], tfn("T-Book", L)), (S["p_src_lo"], None)],
          f'<a class="tbtn outlined" href="#">{mi("edit", 18)}{S["t_edit"]}</a>')}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper"><div class="ph"><h3>{S["t_dlg_settings"]}</h3></div><div class="pb"><dl class="tkv" style="max-width:none">{kv}</dl></div></div>
    <div class="tpaper">
      <div class="ph"><h3>{S["p_type_short"]}</h3></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:14px">
        <div style="display:flex;align-items:flex-start;gap:16px">
          <span class="switch on" style="opacity:.55;cursor:default"><span class="track"></span><span style="font-weight:500">{S["p_tog"]}</span></span>
        </div>
        <span class="helper" style="margin:-6px 0 0 62px">{S["p_tog_desc"]}</span>
        <div class="alert warn" style="margin-left:62px">{mi("lock", 20, "#ED6C02")}<span>{S["p_tog_locked"]}</span></div>
        <div class="divider" style="height:1px;background:#E0E0E0"></div>
        <span class="setting-label" style="font-weight:500">{S["p_linked_by"]}</span>
        <ul class="lm-list" style="padding:0"><li class="lm" style="padding-left:0"><span class="lm-type">{mi("spark", 16)}</span><a class="nm" href="{tfn("P-Detail", L)}">{S["p_lo"]}</a><span class="tchip type">{S["p_type_short"]}</span><span class="cell-muted" style="font-size:12px">{S["p_det_sets_v"]}</span></li></ul>
      </div>
    </div>
  </div>
</div>
</div>'''
    return tpage(S, "P-Source", S["p_titles"]["src"], body, logic=P_SRC_LOGIC)

def p_detail(S, L):
    """The practice LO's own page (C10.3 'Practice LO detail'): Settings shows only the linked source LO
    (a link to its settings) — PM, 24 Sep; the 'Visible to students as' paper was removed the same day — plus a way into the dashboard.
    The set count, the start date (Course Management, no end date), completion status none by design and
    no teacher/admin override are recorded in the board's note, not on the page."""
    # Settings shows only the linked source LO (PM comment on P3, 24 Sep: "Show only linked source LO").
    # The stock, set count, dates, completion-status and override statements moved to the board's note.
    rows = [
        (S["p_det_kv_link"], f'<a href="{tfn("P-Source", L)}" style="display:inline-flex;align-items:center;gap:6px"><span class="lm-type" style="width:20px;height:20px">{mi("lo", 12)}</span>{S["p_src_lo_full"]}</a> <span class="tchip type">{S["p_src_chip"]}</span>'),
    ]
    kv = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows)
    body = tnav(S) + f'''<div class="tmain">
<div class="tscroll">
  {p_head(S, L, "P-Detail", S["p_lo"], f'<span class="tchip type">{mi("spark", 14)}{S["p_type"]}</span>',
          [(S["t_bm"], tfn("T-Book", L)), (S["t_book"], tfn("T-Book", L)), (S["p_lo"], None)],
          f'<a class="tbtn" href="{tfn("T-DashGroup", L)}">{mi("dashboard", 18)}{S["p_det_dash"]}</a><a class="tbtn outlined" href="{tfn("P-Dialog", L)}">{mi("edit", 18)}{S["t_edit"]}</a>')}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper"><div class="ph"><h3>{S["t_dlg_settings"]}</h3></div><div class="pb"><dl class="tkv" style="max-width:none">{kv}</dl></div></div>
  </div>
</div>
<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{true}}}}"><div class="snack" role="status">{mi("checkCircle", 20)}{S["t_snack"]}</div></sc-if>
</div>'''
    return tpage(S, "P-Detail", S["p_titles"]["det"], body, logic='state = { created: true }; renderVals(){ return { created: this.state.created }; }')

# ---------- student, shared pieces ----------
def p_ring(d, t, size=44):
    deg = int(d / t * 360) if t else 0
    inner = size - 10
    return (f'<span style="width:{size}px;height:{size}px;border-radius:50%;flex:0 0 {size}px;display:flex;align-items:center;justify-content:center;'
            f'background:conic-gradient(#395ad2 {deg}deg, rgba(28,30,44,.12) 0)"><span style="width:{inner}px;height:{inner}px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700">{d}/{t}</span></span>')

def p_stat(S, done, total, correct, wide=False):
    pct = int(done / total * 100) if total else 0
    return f'''<div class="{"card" if wide else "mcard"}" style="{"padding:20px 24px" if wide else ""}">
    <div style="display:flex">
      <div style="flex:1;text-align:center"><b style="display:block;font-size:28px;line-height:36px;color:#395ad2">{done}<span style="font-size:14px;color:rgba(28,30,44,.45)">/{total}</span></b><span class="cap">{S["p_questions"]}</span></div>
      <div style="flex:1;text-align:center;border-left:1px solid rgba(28,30,44,.12)"><b style="display:block;font-size:28px;line-height:36px;color:#395ad2">{correct}</b><span class="cap">{S["p_correct"]}</span></div>
    </div>
    <div style="height:8px;border-radius:999px;background:rgba(28,30,44,.12);overflow:hidden;margin-top:12px"><i style="display:block;height:100%;width:{pct}%;background:#395ad2;border-radius:999px"></i></div>
    <p class="cap" style="text-align:center;margin-top:8px">{S["p_round_line"].format(d=done, t=total, w=done - correct)}</p>
  </div>'''

P_SETS_LOGIC = """state = { sel: 2 };
  renderVals() {
    const s = this.state.sel;
    return { sel1: s === 1 ? "on" : "", sel2: s === 2 ? "on" : "", is1: s === 1, is2: s === 2,
             pick1: () => this.setState({ sel: 1 }), pick2: () => this.setState({ sel: 2 }) };
  }"""

def p_set_rows(S, L, mobile=False):
    """Two set rows (Koki's prototype: tapping a row selects it and the bottom CTA follows; default = the
    topmost unfinished set), the dashed ＋ row, and the history. Set 1 is completed; Set 2 is 2/4. Every set is printable."""
    row_cls = "lo" if not mobile else "lo"
    def row(i, d, t, c, done, sel_hole, pick_hole):
        chip = (f'<span class="chip done">{S["p_done"]}</span>' if done else f'<span class="chip pre">{S["p_notdone"]}</span>')
        extra = f'<span>{S["p_q_n"].format(d=d, t=t)}</span>' + (f'<span>{S["p_correct_q"].format(c=c)}</span>' if done else "")
        # print is available for every generated set, finished or not (PM, 24 Sep): the sheet is question + options only
        pr = (f'<a class="btn ghost" style="height:36px" href="{fn("P-Print", L)}" aria-label="{S["p_print"]}" title="{S["p_print"]}">{ic("download", 18)}</a>' if not mobile
              else f'<span class="btn ghost" style="height:36px;padding:0 8px" aria-label="{S["p_print"]}">{ic("download", 18)}</span>')
        return (f'<button class="{row_cls} {{{{{sel_hole}}}}}" style="border:2px solid transparent" onClick="{{{{{pick_hole}}}}}">{p_ring(d, t)}'
                f'<span class="t"><b>{S["p_set_n"].format(i=i)}</b><i>{chip}{extra}</i></span>{pr}</button>')
    rows = row(1, 6, 6, 5, True, "sel1", "pick1") + row(2, 2, 4, 1, False, "sel2", "pick2")
    add = (f'<a class="{row_cls}" style="box-shadow:none;border:2px dashed rgba(28,30,44,.2);background:transparent" href="{fn("P-Crop" if not mobile else "M-PCrop", L)}">'
           f'<span class="tile" style="background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.08)">{ic("plus", 26)}</span><span class="t"><b>{S["p_add_set"]}</b><i><span>{S["p_from_pdf"]}</span></i></span>{ic("right", 20, "#c7c7cc", 2.4)}</a>')
    hist = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 4px;border-top:1px solid rgba(28,30,44,.08)"><span class="b2 muted">{when} <b style="color:rgba(28,30,44,.87)">{S["p_set_n"].format(i=i)}</b></span><b class="b2">{S["p_hist_row"].format(r=r, n=n)}</b></div>'
                   for when, i, r, n in S["p_hist"])
    return rows, add, hist

def p_cta(S, L, mobile=False):
    """The bottom CTA that follows the selected set: Set 1 (completed) → print; Set 2 → continue at 2/4, with print beside it
    (print is available at any point for a generated set — PM, 24 Sep)."""
    go_prac = fn("M-PPractice" if mobile else "P-Practice", L)
    go_print = fn("P-Print", L)
    btn = "mbtn primary" if mobile else "btn primary"
    return (f'<sc-if value="{{{{is1}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;flex-direction:column;gap:8px;align-items:stretch"><p class="cap" style="text-align:center">{S["p_cta_done_note"]}</p>'
            f'<a class="{btn}" href="{go_print}">{ic("download", 18)}{S["p_cta_print"]}</a></div></sc-if>'
            f'<sc-if value="{{{{is2}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-direction:column;gap:8px;align-items:stretch"><p class="cap" style="text-align:center">{S["p_cta_resume_note"]}</p>'
            f'<a class="{btn}" href="{go_prac}">{ic("play", 18)}{S["p_resume"]}</a>'
            + (f'<span class="mbtn neutral">{ic("download", 18)}{S["p_cta_print2"]}</span>' if mobile else f'<a class="btn ghost" href="{go_print}">{ic("download", 18)}{S["p_cta_print2"]}</a>')
            + '</div></sc-if>')

# ---------- student, PC ----------
def p_sets(S, L):
    """The practice LO screen on the web (C10.4 screen 2): stat box (問題数 done/total, 正解数, bar, the
    round line), the set list — selecting a row swaps the CTA — the ＋ row, the history, no completion chip
    on the LO, no crown, no delete."""
    rows, add, hist = p_set_rows(S, L)
    body = header(S, "P-Sets", S["p_lo"], crumb=f'{S["course"]} › {S["wk7"]} › {S["t71"]}', back_href=fn("Main", L),
                  right_extra=f'<span class="chip lt fb" style="height:26px">{ic("sparkle", 12)}{S["p_type_short"]}</span>') + f'''
<div class="body"><div class="col" style="width:760px">
  {p_stat(S, 8, 10, 6, wide=True)}
  {sect(S["p_sets_h"], f'<span class="cap">{S["p_no_status"]}</span>')}
  {rows}
  {add}
  {sect(S["p_history"])}
  <div class="card" style="padding:6px 16px">{hist}</div>
  <div class="card" style="padding:16px 24px">{p_cta(S, L)}</div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["p_titles"]["sets"], body, logic=P_SETS_LOGIC)

P_CROP_LOGIC = """state = { f: [false, false, false] };
  renderVals() {
    const f = this.state.f, n = f.filter(Boolean).length;
    const tog = (i) => () => { const g = f.slice(); g[i] = !g[i]; this.setState({ f: g }); };
    const no = (i) => f[i] ? String(f.slice(0, i + 1).filter(Boolean).length) : "";
    return { f0: f[0] ? "on" : "", f1: f[1] ? "on" : "", f2: f[2] ? "on" : "", n0: no(0), n1: no(1), n2: no(2),
             t0: tog(0), t1: tog(1), t2: tog(2), any: n > 0, none: n === 0, n: String(n) };
  }"""

def p_pdf_page(S, L, mobile=False):
    """The Session 7 slides as a PDF page: three exercise boxes (p.12–14) that toggle a numbered blue frame
    when clicked — the 'Mana AI' crop gesture in practice mode."""
    boxes = ""
    for i, sq in enumerate(P_BANK):
        v = sq["variants"][0]
        boxes += (f'<button class="pq {{{{f{i}}}}}" onClick="{{{{t{i}}}}}"><span class="pno">{{{{n{i}}}}}</span>'
                  f'<span style="display:flex;justify-content:space-between;gap:8px;align-items:baseline"><b>{pl(sq["label"], L)}</b><span class="cap">p.{sq["page"]}</span></span>'
                  f'<span class="b2" style="line-height:20px">{pl(v[0], L)}</span></button>')
    return f'''<div class="ppdf{" m" if mobile else ""}">
    <div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:{13 if mobile else 15}px">{S["p_pdf_h"]}</b><span class="cap">{S["p_pdf_sub"]}</span></div>
    <div style="height:6px;border-radius:3px;background:#e9e9ec;width:60%"></div><div style="height:6px;border-radius:3px;background:#e9e9ec;width:85%"></div>
    {boxes}
  </div>'''

P_CSS = """
.ppdf{background:#fff;border:1px solid rgba(28,30,44,.12);border-radius:6px;padding:20px 24px;display:flex;flex-direction:column;gap:12px;box-shadow:0 8px 16px rgba(0,0,0,.08)}
.ppdf.m{padding:14px;gap:10px}
.pq{position:relative;display:flex;flex-direction:column;gap:6px;text-align:left;border:2px dashed rgba(28,30,44,.18);border-radius:6px;padding:10px 12px 10px 14px;background:#fff;font-family:inherit;color:inherit;cursor:pointer}
.pq:hover{border-color:rgba(57,90,210,.5)}
.pq.on{border:2px solid #395ad2;box-shadow:0 0 0 3px rgba(57,90,210,.18);background:#f7f8ff}
.pq .pno{position:absolute;left:-10px;top:-10px;width:22px;height:22px;border-radius:50%;background:#395ad2;color:#fff;font-size:12px;font-weight:700;display:none;align-items:center;justify-content:center}
.pq.on .pno{display:flex}
.popt{display:flex;align-items:center;gap:12px;width:100%;text-align:left;border:1.5px solid rgba(28,30,44,.16);border-radius:10px;padding:12px 14px;background:#fff;font-family:inherit;color:inherit;font-size:15px;line-height:22px;cursor:pointer}
.popt:hover{background:#fafafc}
.popt .mk{width:22px;height:22px;border-radius:50%;border:2px solid rgba(28,30,44,.24);flex:0 0 22px;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:#fff}
.popt.ok{border-color:#1f7a4d;background:#e6f5ee}.popt.ok .mk{background:#1f7a4d;border-color:#1f7a4d}
.popt.ng{border-color:#d13842;background:#fbe7e9}.popt.ng .mk{background:#d13842;border-color:#d13842}
.popt.dis{cursor:default}
.pfb{border-radius:10px;padding:12px 14px;font-size:14px;line-height:22px}
.pfb.ok{background:#e6f5ee;color:#1f7a4d}.pfb.ng{background:#fbe7e9;color:#8a1f2a}
.pfb b{display:block;margin-bottom:2px}
.prange{width:100%;accent-color:#395ad2;height:32px}
.pspin{width:44px;height:44px;border-radius:50%;border:4px solid rgba(57,90,210,.2);border-top-color:#395ad2;animation:pspin 1s linear infinite}
@keyframes pspin{to{transform:rotate(360deg)}}
.psq{padding:12px 0;border-top:1px solid rgba(28,30,44,.1);font-size:14px;line-height:22px}
.psq b{display:inline-block;width:40px}
.psq ol{margin:6px 0 0 40px;padding-left:18px}
"""

def p_crop(S, L):
    """The PDF crop in practice mode (C10.4 screen 3): the linked LO's study guide with the existing
    'Mana AI' frames — up to five, spanning pages — and the confirm pill relabelled 演習をつくる →, enabled
    once one frame is drawn. Click the exercises to frame them."""
    body = header(S, "P-Crop", S["p_crop_title"], crumb=f'{S["course"]} › {S["t71"]} › {S["p_lo"]}', back_href=fn("P-Sets", L),
                  right_extra=f'<span class="chip review" style="height:28px">{ic("scan", 14)}{S["p_crop_mode"]}</span>') + f'''
<div class="body"><div style="width:1080px;margin:0 auto;display:grid;grid-template-columns:1fr 320px;gap:24px;align-items:start">
  <div style="display:flex;flex-direction:column;gap:12px">
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="cap" style="white-space:nowrap;flex:0 0 auto">{S["p_crop_pages"]}</span><span class="cap" style="text-align:right">{S["p_crop_hint"]}</span></div>
    {p_pdf_page(S, L)}
  </div>
  <div style="display:flex;flex-direction:column;gap:16px;position:sticky;top:0">
    <div class="card" style="display:flex;flex-direction:column;gap:12px">
      <p class="sub1">{S["p_setup_title"]}</p>
      <sc-if value="{{{{any}}}}" hint-placeholder-val="{{{{true}}}}"><p class="b2">{S["p_frames_n"].replace("{n}", "{{n}}")}</p></sc-if>
      <sc-if value="{{{{none}}}}" hint-placeholder-val="{{{{false}}}}"><p class="b2 muted">{S["p_frames_none"]}</p></sc-if>
      <p class="cap">{S["p_dest"]}: <b>{S["p_lo"]}</b></p>
      <sc-if value="{{{{any}}}}" hint-placeholder-val="{{{{true}}}}"><a class="btn primary" href="{fn("P-Setup", L)}">{ic("sparkle", 16)}{S["p_crop_cta"]}</a></sc-if>
      <sc-if value="{{{{none}}}}" hint-placeholder-val="{{{{false}}}}"><span class="btn dis">{ic("sparkle", 16)}{S["p_crop_cta"]}</span></sc-if>
    </div>
  </div>
</div></div>'''
    return page(S, S["p_titles"]["crop"], body, logic=P_CROP_LOGIC)

P_SETUP_LOGIC = """state = { count: 2, nomatch: false };
  renderVals() {
    const c = this.state.count, k = 3;
    return { count: String(c), total: String(c * k), onCount: (e) => this.setState({ count: +e.target.value || 1 }),
             match: !this.state.nomatch, nomatch: this.state.nomatch, toggleDemo: () => this.setState({ nomatch: !this.state.nomatch }) };
  }"""

def p_setup_rows(S, L):
    return "".join(f'<div style="display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid rgba(28,30,44,.08)"><span class="ctag">p.{sq["page"]}</span><span class="b2" style="flex:1 1 auto;font-weight:700">{pl(sq["label"], L)}</span><span class="chip neutral" style="height:22px">{S["p_question"]}</span></div>'
                   for sq in P_BANK)

def p_slider(S, L, mobile=False):
    k = 3
    return f'''<div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:{22 if mobile else 26}px;color:#395ad2">{{{{count}}}}<span style="font-size:14px;color:rgba(28,30,44,.6);font-weight:500">{S["p_per_q"].format(k=k)}</span></b><span class="cap">{S["p_max_per"].format(m=2)}</span></div>
    <input class="prange" type="range" min="1" max="2" step="1" value="{{{{count}}}}" onInput="{{{{onCount}}}}" aria-label="{S["p_count"]}">
    <div style="display:flex;justify-content:space-between"><span class="cap">{S["p_one"]}</span><span class="cap">2</span></div>
    <p class="sub1" style="text-align:center;color:#395ad2">{S["p_total"].replace("{n}", "{{total}}")}</p>
    <p class="cap">{S["p_cap_hint"]}</p>'''

def p_nomatch(S, L, mobile=False):
    return f'''<div class="{"mcard" if mobile else "card"}" style="border-left:4px solid #d13842">
      <p class="sub1" style="color:#d13842">{S["p_nomatch_t"]}</p>
      <p class="b2" style="line-height:20px">{S["p_nomatch_b"]}</p>
    </div>'''

def p_setup(S, L):
    """切り取った範囲 (C10.4 screen 4): after Next the frames are uploaded and matched — one row per detected
    question with its page, the read-only 追加先 line, and a per-question slider 1..max where max is the
    shallowest remaining stock in the crop (2 here), with the live total. The DEMO pill flips to NO_MATCH:
    the committed copy, もう一度 切り取る, nothing created."""
    body = header(S, "P-Setup", S["p_setup_title"], crumb=f'{S["course"]} › {S["t71"]} › {S["p_lo"]}', back_href=fn("P-Crop", L),
                  right_extra=f'<button class="chip pick" onClick="{{{{toggleDemo}}}}"><sc-if value="{{{{match}}}}" hint-placeholder-val="{{{{true}}}}">{S["p_demo_nomatch"]}</sc-if><sc-if value="{{{{nomatch}}}}" hint-placeholder-val="{{{{false}}}}">{S["p_demo_match"]}</sc-if></button>') + f'''
<div class="body"><div class="col" style="width:760px">
  <sc-if value="{{{{match}}}}" hint-placeholder-val="{{{{true}}}}">
  <div class="card" style="padding:8px 24px">{p_setup_rows(S, L)}
    <div style="display:flex;align-items:center;gap:12px;padding:12px 0"><span class="cap">{S["p_dest"]}</span><span class="b2" style="font-weight:700">{S["p_lo"]}</span></div></div>
  {sect(S["p_count"])}
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:10px">{p_slider(S, L)}</div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end"><a class="btn primary" href="{fn("P-Wait", L)}">{ic("sparkle", 16)}{S["p_create"]}</a></div>
  </sc-if>
  <sc-if value="{{{{nomatch}}}}" hint-placeholder-val="{{{{false}}}}">
  {p_nomatch(S, L)}
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end"><a class="btn primary" href="{fn("P-Crop", L)}">{ic("scan", 16)}{S["p_recrop"]}</a></div>
  </sc-if>
</div></div>'''
    return page(S, S["p_titles"]["setup"], body, logic=P_SETUP_LOGIC)

def p_wait(S, L):
    """The wait state (C10.4 screen 5), for creation only: spinner and 類題を集めています… — retrieval, not
    generation. DEMO → the set list with the new set."""
    body = header(S, "P-Wait", S["p_making"], back_href=fn("P-Setup", L)) + f'''
<div class="body" style="display:flex;align-items:center;justify-content:center">
  <div class="card" style="width:420px;padding:40px 32px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center">
    <span class="pspin"></span>
    <p class="sub1">{S["p_collecting"]}</p>
    <p class="cap">{S["p_wait_note"]}</p>
  </div>
</div>
<a class="demo" href="{fn("P-Sets", L)}"><span class="tag">DEMO</span>{S["p_sets_h"]} {ic("right", 16, "#fff", 2.4)}</a>'''
    return page(S, S["p_titles"]["wait"], body)

def p_practice_logic(L):
    """Set 2 resumes at its third question. Two open questions (Q3 v1, Q1 v1) are drawn as sc-if blocks; the
    option classes and the feedback box are holes. Correct so far: 1 of 2 answered."""
    qs = [pq(P_SET2[2]), pq(P_SET2[3])]
    corr = [q[2] for q in qs]
    return f"""state = {{ i: 0, sel: [-1, -1], right: 1, end: false }};
  renderVals() {{
    const corr = {corr}; const i = this.state.i, sel = this.state.sel;
    const v = {{ q0: i === 0 && !this.state.end, q1: i === 1 && !this.state.end, end: this.state.end,
                 idx: String(i + 3), right: String(this.state.right), lastQ: i === 1 }};
    for (let q = 0; q < 2; q++) {{
      const a = sel[q] >= 0;
      v["a" + q] = a; v["u" + q] = !a;
      v["ok" + q] = a && sel[q] === corr[q]; v["ng" + q] = a && sel[q] !== corr[q];
      for (let o = 0; o < 4; o++) {{
        v["c" + q + o] = !a ? "" : (o === corr[q] ? "ok" : (o === sel[q] ? "ng" : "dis"));
        v["m" + q + o] = !a ? "" : (o === corr[q] ? "✓" : (o === sel[q] ? "✗" : ""));
        v["p" + q + o] = () => {{ if (sel[q] >= 0) return; const s = sel.slice(); s[q] = o; this.setState({{ sel: s, right: this.state.right + (o === corr[q] ? 1 : 0) }}); }};
      }}
    }}
    v.next = () => this.setState({{ i: 1 }}); v.finish = () => this.setState({{ end: true }});
    return v;
  }}"""

def p_question_block(S, L, q, n, total, qi, mobile=False):
    """One question card: text, four options (letters A–D, marks and tones from holes), the feedback box."""
    text, opts, corr, expl = q
    letters = "ABCD"
    options = "".join(f'<button class="popt {{{{c{qi}{o}}}}}" onClick="{{{{p{qi}{o}}}}}"><span class="mk">{{{{m{qi}{o}}}}}</span><span>{letters[o]}. {pl(opt, L)}</span></button>' for o, opt in enumerate(opts))
    ci = letters[corr]
    fb = (f'<sc-if value="{{{{ok{qi}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="pfb ok"><b>{S["p_correct_bang"]}</b>{pl(expl, L)}</div></sc-if>'
          f'<sc-if value="{{{{ng{qi}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="pfb ng"><b>{S["p_correct_is"].format(ci=ci)}. {pl(opts[corr], L)}</b>{pl(expl, L)}</div></sc-if>')
    return f'''<div class="{"mcard" if mobile else "card"}" style="display:flex;flex-direction:column;gap:12px;{"" if mobile else "padding:24px"}">
      <span class="cap">{n} / {total}</span>
      <p class="{"b1" if not mobile else "b2"}" style="font-weight:700;line-height:{26 if not mobile else 22}px">{pl(text, L)}</p>
      <div style="display:flex;flex-direction:column;gap:8px">{options}</div>
      {fb}
    </div>'''

def p_footer(S, L, qi, mobile=False, back=None):
    btn = "mbtn primary" if mobile else "btn primary"
    nxt = (f'<button class="{btn}" onClick="{{{{next}}}}">{S["p_next"]}</button>' if qi == 0 else f'<button class="{btn}" onClick="{{{{finish}}}}">{S["p_end_round"]}</button>')
    return (f'<sc-if value="{{{{u{qi}}}}}" hint-placeholder-val="{{{{true}}}}"><p class="cap" style="text-align:center">{S["p_one_attempt"]}</p></sc-if>'
            f'<sc-if value="{{{{a{qi}}}}}" hint-placeholder-val="{{{{false}}}}">{nxt}</sc-if>')

def p_end_block(S, L, mobile=False):
    back = fn("M-PSets" if mobile else "P-Sets", L)
    btn = "mbtn primary" if mobile else "btn primary"
    return f'''<div class="{"mcard" if mobile else "card"}" style="align-items:center;text-align:center;gap:10px;padding:32px 24px;display:flex;flex-direction:column">
      <b style="font-size:40px;line-height:48px;color:#395ad2">{{{{right}}}}/4</b>
      <p class="sub1">{S["p_round_done"]}</p>
      <p class="b2">{S["p_round_sum"].replace("{n}", "4").replace("{r}", "{{right}}")}</p>
      <p class="cap">{S["p_set_done"]}</p>
      <a class="{btn}" style="margin-top:8px" href="{back}">{S["p_back_sets"]}</a>
    </div>'''

def p_practice(S, L):
    """Practice (C10.4 screen 6) — the reused web MCQ module in a webview: one attempt per question, the
    correct option marked and the wrong one crossed, the explanation under the options, 次へ →, then
    この回を終える → the round-end screen with the set completed. Resumes at question 3 of 4."""
    qs = [pq(P_SET2[2]), pq(P_SET2[3])]
    body = header(S, "P-Practice", S["p_practice"], crumb=f'{S["p_lo"]} › {S["p_set_n"].format(i=2)}', back_href=fn("P-Sets", L),
                  right_extra=f'<span class="chip neutral" style="height:28px">{S["p_q_of"].replace("{i}", "{{idx}}").replace("{n}", "4")}</span>') + f'''
<div class="body"><div class="col" style="width:720px">
  <sc-if value="{{{{q0}}}}" hint-placeholder-val="{{{{true}}}}">{p_question_block(S, L, qs[0], 3, 4, 0)}<div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">{p_footer(S, L, 0)}</div></sc-if>
  <sc-if value="{{{{q1}}}}" hint-placeholder-val="{{{{false}}}}">{p_question_block(S, L, qs[1], 4, 4, 1)}<div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">{p_footer(S, L, 1)}</div></sc-if>
  <sc-if value="{{{{end}}}}" hint-placeholder-val="{{{{false}}}}">{p_end_block(S, L)}</sc-if>
</div></div>'''
    return page(S, S["p_titles"]["prac"], body, logic=p_practice_logic(L))

def p_print(S, L):
    """Print (C10.4 screen 7): the whole set as a sheet — questions and options only; the source question
    and stock counts never printed; re-rendered on demand, nothing stored."""
    items = ""
    for n, ref in enumerate(P_SET1):
        text, opts, corr, expl = pq(ref)
        items += f'<div class="psq"><b>{S["p_q_label"].format(n=n + 1)}</b>{pl(text, L)}<ol type="A">{"".join(f"<li>{pl(o, L)}</li>" for o in opts)}</ol></div>'
    body = header(S, "P-Print", S["p_sheet_title"], crumb=f'{S["p_lo"]} › {S["p_set_n"].format(i=1)}', back_href=fn("P-Sets", L),
                  right_extra=f'<span class="chip review" style="height:28px">{S["p_sheet_chip"]}</span>') + f'''
<div class="body"><div class="col" style="width:760px">
  <div class="card" style="padding:32px 40px;display:flex;flex-direction:column">
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px"><b class="h4" style="font-size:20px">{S["p_sheet_title"]}</b><span class="cap">{S["course"]} ・ {S["t71"]}</span></div>
    {items}
  </div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end;gap:12px"><a class="btn neutral" href="{fn("P-Sets", L)}">{S["p_close"]}</a><span class="btn primary">{ic("download", 18)}{S["p_print_btn"]}</span></div>
</div></div>'''
    return page(S, S["p_titles"]["print"], body)

# ---------- student, mobile ----------
def m_psets(S, L):
    rows, add, hist = p_set_rows(S, L, mobile=True)
    body = mheader(S, "M-PSets", S["p_lo"], back_href=fn("M-Main", L)) + f'''
<div class="mbody" style="padding-bottom:140px">
  <p class="cap" style="margin:-4px 0 -8px;display:flex;gap:6px;align-items:center">{ic("sparkle", 12)}{S["p_type_short"]} ・ {S["t71"]}</p>
  {p_stat(S, 8, 10, 6)}
  <p class="cap" style="margin:-4px 0 -8px;font-weight:700">{S["p_sets_h"]}</p>
  {rows}
  {add}
  <p class="cap" style="margin:-4px 0 -8px;font-weight:700">{S["p_history"]}</p>
  <div class="mcard" style="padding:2px 12px">{hist}</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">{p_cta(S, L, mobile=True)}</div>'''
    return mpage(S, "M-PSets", S["p_titles"]["msets"], body, logic=P_SETS_LOGIC)

def m_pcrop(S, L):
    body = mheader(S, "M-PCrop", S["p_crop_title"], back_href=fn("M-PSets", L), right=f'<span class="chip review" style="height:26px;font-size:11px">{S["p_crop_mode"]}</span>') + f'''
<div class="mbody" style="padding-bottom:160px">
  <p class="cap">{S["p_crop_hint"]}</p>
  {p_pdf_page(S, L, mobile=True)}
  <p class="cap" style="text-align:center">{S["p_crop_pages"]}</p>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20;display:flex;flex-direction:column;gap:8px">
  <sc-if value="{{{{any}}}}" hint-placeholder-val="{{{{true}}}}"><p class="cap" style="text-align:center">{S["p_frames_n"].replace("{n}", "{{n}}")}</p><a class="mbtn primary" href="{fn("M-PSetup", L)}">{ic("sparkle", 16)}{S["p_crop_cta"]}</a></sc-if>
  <sc-if value="{{{{none}}}}" hint-placeholder-val="{{{{false}}}}"><p class="cap" style="text-align:center">{S["p_frames_none"]}</p><span class="mbtn dis">{ic("sparkle", 16)}{S["p_crop_cta"]}</span></sc-if>
</div>'''
    return mpage(S, "M-PCrop", S["p_titles"]["mcrop"], body, logic=P_CROP_LOGIC)

def m_psetup(S, L):
    body = mheader(S, "M-PSetup", S["p_setup_title"], back_href=fn("M-PCrop", L), right=f'<button class="chip pick" style="height:26px;font-size:11px;padding:0 10px" onClick="{{{{toggleDemo}}}}"><sc-if value="{{{{match}}}}" hint-placeholder-val="{{{{true}}}}">{S["p_demo_nomatch"]}</sc-if><sc-if value="{{{{nomatch}}}}" hint-placeholder-val="{{{{false}}}}">{S["p_demo_match"]}</sc-if></button>') + f'''
<div class="mbody" style="padding-bottom:120px">
  <sc-if value="{{{{match}}}}" hint-placeholder-val="{{{{true}}}}">
  <div class="mcard" style="padding:4px 14px;gap:0">{p_setup_rows(S, L)}<div style="display:flex;align-items:center;gap:10px;padding:10px 0"><span class="cap">{S["p_dest"]}</span><span class="b2" style="font-weight:700">{S["p_lo"]}</span></div></div>
  <p class="cap" style="margin:-4px 0 -8px;font-weight:700">{S["p_count"]}</p>
  <div class="mcard" style="gap:8px">{p_slider(S, L, mobile=True)}</div>
  </sc-if>
  <sc-if value="{{{{nomatch}}}}" hint-placeholder-val="{{{{false}}}}">{p_nomatch(S, L, mobile=True)}</sc-if>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">
  <sc-if value="{{{{match}}}}" hint-placeholder-val="{{{{true}}}}"><a class="mbtn primary" href="{fn("M-PWait", L)}">{ic("sparkle", 16)}{S["p_create"]}</a></sc-if>
  <sc-if value="{{{{nomatch}}}}" hint-placeholder-val="{{{{false}}}}"><a class="mbtn primary" href="{fn("M-PCrop", L)}">{ic("scan", 16)}{S["p_recrop"]}</a></sc-if>
</div>'''
    return mpage(S, "M-PSetup", S["p_titles"]["msetup"], body, logic=P_SETUP_LOGIC)

def m_pwait(S, L):
    body = mheader(S, "M-PWait", S["p_making"], back_href=fn("M-PSetup", L)) + f'''
<div class="mbody" style="align-items:center;justify-content:center;text-align:center">
  <span class="pspin"></span>
  <p class="sub1">{S["p_collecting"]}</p>
  <p class="cap">{S["p_wait_note"]}</p>
</div>
<a class="demo" style="right:12px;bottom:14px;padding:8px 10px 8px 12px" href="{fn("M-PSets", L)}"><span class="tag">DEMO</span>{ic("right", 16, "#fff", 2.4)}</a>'''
    return mpage(S, "M-PWait", S["p_titles"]["mwait"], body)

def m_ppractice(S, L):
    qs = [pq(P_SET2[2]), pq(P_SET2[3])]
    body = mheader(S, "M-PPractice", S["p_practice"], back_href=fn("M-PSets", L), right=f'<span class="chip neutral" style="height:26px;font-size:11px">{S["p_q_of"].replace("{i}", "{{idx}}").replace("{n}", "4")}</span>') + f'''
<div class="mbody" style="padding-bottom:120px">
  <sc-if value="{{{{q0}}}}" hint-placeholder-val="{{{{true}}}}">{p_question_block(S, L, qs[0], 3, 4, 0, mobile=True)}</sc-if>
  <sc-if value="{{{{q1}}}}" hint-placeholder-val="{{{{false}}}}">{p_question_block(S, L, qs[1], 4, 4, 1, mobile=True)}</sc-if>
  <sc-if value="{{{{end}}}}" hint-placeholder-val="{{{{false}}}}">{p_end_block(S, L, mobile=True)}</sc-if>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20;display:flex;flex-direction:column;gap:8px">
  <sc-if value="{{{{q0}}}}" hint-placeholder-val="{{{{true}}}}">{p_footer(S, L, 0, mobile=True)}</sc-if>
  <sc-if value="{{{{q1}}}}" hint-placeholder-val="{{{{false}}}}">{p_footer(S, L, 1, mobile=True)}</sc-if>
  <sc-if value="{{{{end}}}}" hint-placeholder-val="{{{{false}}}}"><p class="cap" style="text-align:center">{S["p_no_status"]}</p></sc-if>
</div>'''
    return mpage(S, "M-PPractice", S["p_titles"]["mprac"], body, logic=p_practice_logic(L))

PSCREENS_T = ["P-Dialog", "P-Source", "P-Detail"]
PSCREENS_W = ["P-Sets", "P-Crop", "P-Setup", "P-Wait", "P-Practice", "P-Print"]
PSCREENS_M = ["M-PSets", "M-PCrop", "M-PSetup", "M-PWait", "M-PPractice"]
PBUILDERS = {"P-Dialog": p_dialog, "P-Source": p_source, "P-Detail": p_detail,
             "P-Sets": p_sets, "P-Crop": p_crop, "P-Setup": p_setup, "P-Wait": p_wait, "P-Practice": p_practice, "P-Print": p_print,
             "M-PSets": m_psets, "M-PCrop": m_pcrop, "M-PSetup": m_psetup, "M-PWait": m_pwait, "M-PPractice": m_ppractice}
TO_MOBILE.update({"P-Sets": "M-PSets", "P-Crop": "M-PCrop", "P-Setup": "M-PSetup", "P-Wait": "M-PWait", "P-Practice": "M-PPractice", "P-Print": "M-PSets"})
TO_PC.update({"M-PSets": "P-Sets", "M-PCrop": "P-Crop", "M-PSetup": "P-Setup", "M-PWait": "P-Wait", "M-PPractice": "P-Practice"})


# =====================================================================================
# AI GRADING — the Paper Submission LO (紙提出物 · AI採点), fitted into the Kindai course.
# Source: the AI Grading prototype (claude.ai/artifact/Y4bgKxLmeTo86Zi8cBBzvn — US-1 dialog, US-3 upload,
# US-4 flat question list, US-6 bulk import, US-7 overview matrix, US-8 marking review), redrawn on this
# canvas's production components. The Session 7 check-up quiz becomes the paper LO: a 10-point quiz sat
# on paper in class, scanned on the copier, bulk-imported, AI-marked, reviewed and returned — the
# 9/10 the dashboards already show for it.
# =====================================================================================
G_JA = dict(
    g_type="紙提出物（AI採点）", g_type_short="紙提出物", g_lo="第7回 確認クイズ", g_lo6="第6回 確認クイズ", g_ext="KU-STAT-Q07", g_ext6="KU-STAT-Q06",
    g_titles={"dialog": "学習目標を追加 — 紙提出物", "detail": "紙提出物 — 問題リスト", "los": "提出物の採点 — 学習目標", "imp": "紙提出物の一括取り込み",
              "proc": "一括取り込み — 処理と結果", "ov": "概要 — クラスの結果", "mark": "添削 — 生徒ごとの確認"},
    # dialog (US-1)
    g_dlg_name="第7回 確認クイズ", g_f_paper="レポート回", g_v_paper="1", g_mg="添削指導", g_mg_on="あり", g_mg_off="なし",
    g_mg_note="この種類では「あり」で固定です",
    g_apv="添削の承認フローを適用する", g_apv_help="返却の前に、管理者が採点を承認するステップが入ります。",
    g_allow="生徒による提出を許可する", g_allow_off="なし：先生が生徒の代わりに提出します（複合機でまとめてスキャン）。生徒は返却後に結果を見られます。",
    g_allow_on="あり：生徒は学習者アプリでこの学習項目を開始・提出できます。返却後に結果を見られます。",
    g_pass="合格点", g_v_pass="6", g_cap="上限点", g_v_cap="10", g_pw="パスワード", g_pw_ph="任意",
    g_dlg_desc="第7回の講義内容（相関係数・散布図・有意性）の確認クイズ。授業内に紙で実施します。",
    # LO detail (US-3, US-4)
    g_up_h="教材のアップロード", g_up_hint="問題（問題用紙）と解答（正答）のPDFをここにアップロードし、「読み取りを開始」を押すと、AIが問題番号を抽出し、読み取れた範囲で正答と配点を入力します。",
    g_drop="ファイルをドラッグ＆ドロップ または ファイルを選択", g_drop_sub="問題・解答のPDF ・ 1ファイル 1GB まで ・ 複数可",
    g_files=[("第7回確認クイズ_問題.pdf", "問題", "2ページ ・ 1.2 MB"), ("第7回確認クイズ_解答.pdf", "解答", "1ページ ・ 0.4 MB")],
    g_detected="AI判別", g_process="読み取りを開始", g_processed="読み取り済み",
    g_rub_opt="読み取り時に採点基準（ルーブリック）も生成する", g_rub_opt_help="任意。教材から評価項目と配点の比重をAIが提案します。あとから生成することもできます。",
    g_rub_h="採点基準（ルーブリック）", g_rub_optional="任意", g_rub_sub="AIが教材（問題用紙・解答）から生成した評価項目と比重です。項目は編集・削除・追加できます。採点時、AIがどの基準を各設問に当てるかを判断し、正答とあわせて参照します。生徒には設問ごとのコメントとして返します。",
    g_rub_empty="採点基準はまだありません。", g_rub_empty_sub="正答だけでも採点できます。採点基準をつくると、部分点の考え方と生徒へのコメントがそろいます。",
    g_rub_gen="AIで採点基準を生成する", g_rub_gen_wait="生成中…", g_rub_cols=["評価項目", "対象設問", "比重"], g_rub_add="＋ 項目を追加", g_rub_total="合計", g_rub_total_ng="合計を100%にしてください",
    g_rub_regen="再生成", g_rub_ai="AI生成", g_rub_ph="評価項目を入力",
    g_rubrics=[("相関係数の計算と符号の解釈", "r の値を正しく求め、正負の相関を判断できる", "問1・問2", 30),
               ("散布図の読み取りと外れ値の指摘", "散布図の傾きと外れ値を根拠を添えて説明できる", "問2(2)・問3", 25),
               ("決定係数と相関の強さの判断", "r² を求め、相関の強さを判断できる", "問4", 15),
               ("相関と因果の区別・有意性の判断", "相関≠因果を第三の変数の例とともに述べ、n と p 値から有意性を判断できる", "問5・問6", 30)],
    g_ql_h="問題リスト", g_ql_draft="下書き — 未保存です。AIが読み取れた内容のみ入力しています。空欄は読み取れなかった項目です。",
    g_ql_saved="保存しました。この問題リストに対して採点します。", g_cols=["問題番号", "正答", "配点", "タグ"],
    g_total_q="設問数：", g_total_s="学習項目の合計点数：", g_pts="点", g_save="✓ 保存", g_saved_chip="保存済み",
    g_preview="プレビュー中", g_preview_hint="アップロードしたファイルを、右の抽出結果と見比べてください。", g_page="ページ", g_add_q="＋ 問題を追加",
    g_tag_ph="— タグを選択", g_tags={"k": "知", "t": "考"}, g_tags_full={"k": "知識・技能", "t": "思考・判断"},
    g_questions=[("1", "r = 0.82", 1, "k"), ("2(1)", "正の相関", 1, "k"), ("2(2)", "右下がり ・ r < 0", 1, "k"), ("3", "散布図に外れ値が1点", 2, "t"),
                 ("4(1)", "", 1, "k"), ("4(2)", "", 1, "k"), ("5", "相関≠因果 ・ 第三の変数", 2, "t"), ("6", "n = 30, p < 0.05", 1, "t")],
    # Learning Objectives tab (US-6 entry)
    g_seg=["添削待ち", "添削済"], g_lo_cols=["#", "学習目標", "コース ・ 教材", "進捗"], g_marked="{m}/{n}件 添削済", g_returned="{m}/{n}件 返却済",
    g_menu_import="紙提出物の一括取り込み", g_open_ov="概要を開く",
    # bulk import (US-6)
    g_imp_h="紙提出物の一括取り込み", g_layout="用紙レイアウト", g_layout_sub="スキャンしたPDFの用紙レイアウト",
    g_single="A4片面", g_single_tag="フェーズ1 ・ MVP", g_single_help="1ページ＝1人の提出。ヘッダーに学習項目外部IDとユーザーネーム（QR）。全問が片面に収まるときはこれで十分です。",
    g_double="A4両面", g_double_tag="複数枚対応", g_double_help="1枚両面＝1人の提出。IDは表面のみ。裏面は直後にスキャンされた表面に対応づけます。裏面が欠けると問題数の不一致として表示されます。",
    g_imp_drop_sub="複合機（MFP）でスキャンしたPDF ・ 1ファイル 100ページ・100MB 以上に対応 ・ ストレージへ直接アップロード",
    g_imp_files=[("scan_20261110_quiz07_A.pdf", "18ページ ・ 42 MB"), ("scan_20261110_quiz07_B.pdf", "12ページ ・ 28 MB")],
    g_uploaded="アップロード完了", g_pages="アップロードしたページ数", g_expected="想定される提出物数",
    g_read_hint="各ページの QR / ヘッダーから読み取って照合します：", g_read_items=["test_id — 学習項目外部ID（学習目標との照合）", "student_id — ユーザーネーム（生徒との照合）", "page X / Y — 使用しません"],
    g_start="処理を開始", g_cancel_up="アップロードを中止",
    # processing + result
    g_bg="バックグラウンドで処理中", g_job="ジョブ", g_job_id="JOB-7A2F", g_job_note="この画面を離れても処理は続きます", g_leave="この画面を離れて通知を受け取る",
    g_stages=[("ページを画像化", "30ページを読み込み", "done"), ("傾き補正・自動回転", "3件の傾きを補正", "done"), ("白紙・裏写りの除外", "0件の白紙を除外", "done"),
              ("QR / OCR 読み取り", "30 / 30", "done"), ("裏面を表面と対応づける", "A4片面では使用しません", "na"), ("問題数を照合", "29 / 30", "run"),
              ("生徒・学習項目と照合", "", "todo"), ("Learnosity問題を作成中", "", "todo")],
    g_demo="DEMO：完了", g_res_h="提出物", g_res_cols=["#", "", "ユーザーネーム", "生徒名", "学習項目外部ID", "学習目標", "開始ページ"],
    g_res_rows=[("KU-2041", "山田 花子", "KU-STAT-Q07", "1/30", ""), ("KU-2042", "佐藤 太郎", "KU-STAT-Q07", "2/30", ""), ("KU-2043", "鈴木 一郎", "KU-STAT-Q07", "3/30", ""),
                ("", "", "KU-STAT-Q07", "4/30", "user"), ("KU-2045", "高橋 健", "KU-STAT-Q07", "5/30", "q"), ("KU-2046", "伊藤 さくら", "KU-STAT-Q07", "6/30", ""),
                ("KU-2047", "渡辺 大輝", "KU-STAT-Q07", "7/30", ""), ("KU-2048", "中村 結衣", "KU-STAT-Q07", "8/30", "")],
    g_res_more="…ほか 22件", g_err_user="ユーザーネームが読み取れませんでした — 必須です", g_err_q="8問中 7問の問題番号を読み取りました — この学習目標の8問と一致しません。再スキャンしてください。",
    g_not_detected="読み取れませんでした", g_only_err="要対応の行のみ表示", g_res_hint="2件が要対応（ユーザーネーム 1 ・ 問題数 1） ・ 28件は今すぐ取り込めます。",
    g_res_ok="✓ すべての行が入力済みです", g_aimark="AIで採点する（{n}件）", g_cell_hint="クリックすると値が消え、入力し直せます ・ リストから選択、または Enter で確定",
    g_q_detail="{f} / {n}問 ・ {p}ページ", g_pageview="ページを開く",
    # overview (US-7)
    g_ov_h="概要", g_basic="基本情報", g_b_book="教材", g_b_course="コース", g_b_ext="学習項目外部ID", g_b_marker="添削担当", g_marker_v="安本 先生",
    g_apv_short="承認フロー", g_role_t="講師", g_role_a="管理者", g_role_hint="この画面を見ている人。承認フローがある場合、2つの役割でできることが変わります。",
    g_bulk_return="生徒に一括返却", g_bulk_finish="添削を一括で終了する", g_bulk_approve="添削を一括で承認する", g_start_mark="添削を開始",
    g_return_dis="承認フローがあるため、講師は返却できません。管理者が承認して返却します。",
    g_ov_cols=["生徒", "ステータス", "合計点数"], g_max="配点", g_avg="コース平均", g_subs_n="{n}件の提出",
    g_status={"nc": "未確認", "c": "確認済", "rt": "返却済み"},
    g_students=[("山田 花子", "KU-2041", "c", [1, 1, 1, 2, 1, 1, 1, 1]), ("佐藤 太郎", "KU-2042", "nc", [1, 1, 0, 2, 1, 0, 2, 1]), ("鈴木 一郎", "KU-2043", "nc", [1, 0, 1, 1, 1, 1, 0, 1]),
                ("田中 美咲", "KU-2044", "nc", [1, 1, 1, 2, 1, 1, 2, 1]), ("高橋 健", "KU-2045", "nc", [0, 1, 1, 0, 1, 0, 1, 0]), ("伊藤 さくら", "KU-2046", "nc", [1, 1, 1, 1, 0, 1, 2, 0]),
                ("渡辺 大輝", "KU-2047", "nc", [1, 0, 0, 2, 1, 1, 1, 1])],
    # marking (US-8)
    g_mk_pos="生徒 {i} / {n}", g_summary="一覧", g_confirmed="確認済", g_not_confirmed="未確認", g_pdf_lbl="スキャン", g_zoom="80%",
    g_score="得点", g_total="合計", g_close="閉じる", g_fb_lbl="フィードバック", g_fb_add="＋ フィードバックを追加", g_fb_del="フィードバックを削除", g_fb_hint="設問ごとに1件。AIの案を編集するか、削除して書き直せます。", g_confirm_next="確定して次へ", g_edited="{n}問を修正",
    g_mark_o="正解 — 配点を満点で付与", g_mark_t="部分正解 — 得点を入力（講師のみ）", g_mark_x="不正解 — 0点", g_back_hint="左の一覧から生徒を選ぶと、いつでも戻れます",
    g_sheet_title="第7回 確認クイズ", g_sheet_sub="地域環境統計学 ・ 2026/11/10 ・ 氏名：", g_ai_line="AIの一次採点 ・ ○ / ✕ のみ ・ △ は先生だけが付けられます",
)
G_EN = dict(
    g_type="Paper Submission (AI Grading)", g_type_short="Paper Submission", g_lo="Session 7 check-up quiz", g_lo6="Session 6 check-up quiz", g_ext="KU-STAT-Q07", g_ext6="KU-STAT-Q06",
    g_titles={"dialog": "Add LO — Paper Submission", "detail": "Paper Submission — question list", "los": "Submission Grading — Learning Objectives", "imp": "Bulk Import Submissions",
              "proc": "Bulk import — processing and result", "ov": "Overview — class results", "mark": "Marking — student review"},
    g_dlg_name="Session 7 check-up quiz", g_f_paper="Paper Count", g_v_paper="1", g_mg="Manual Grading", g_mg_on="On", g_mg_off="Off",
    g_mg_note="Fixed to On for this type",
    g_apv="Apply marking-approval workflow", g_apv_help="An Admin approves the marks before they are returned to the students.",
    g_allow="Allow student to submit", g_allow_off="Off: the teacher submits on the student's behalf (bulk scan on the copier). Students see the result once it is returned.",
    g_allow_on="On: students can start and submit this LO in the learner app. They see the result once it is returned.",
    g_pass="Score to Pass", g_v_pass="6", g_cap="Capped Score", g_v_cap="10", g_pw="Password", g_pw_ph="Optional",
    g_dlg_desc="Check-up quiz on Session 7 (correlation coefficient, scatter plots, significance). Sat on paper in class.",
    g_up_h="Upload materials", g_up_hint="Upload the Question sheet and the Answer key as PDFs, then press Process: AI extracts the question index and fills in Correct Answer and Max Score where it can read them.",
    g_drop="Drag & drop your files or browse", g_drop_sub="Question and Answer PDFs · up to 1 GB per file · multiple files allowed",
    g_files=[("quiz07_questions.pdf", "Question", "2 pages · 1.2 MB"), ("quiz07_answer_key.pdf", "Answer", "1 page · 0.4 MB")],
    g_detected="AI detected", g_process="Process", g_processed="Processed",
    g_rub_opt="Also generate rubrics when processing", g_rub_opt_help="Optional. AI proposes criteria and weights from the materials; you can generate them later instead.",
    g_rub_h="Rubrics", g_rub_optional="Optional", g_rub_sub="Criteria and weights AI generated from the uploaded materials (Question sheet and Answer key). Edit, remove or add items. When marking, AI decides which criteria apply to each question and uses them with the answer key; the student sees them as the per-question comments.",
    g_rub_empty="No rubrics yet.", g_rub_empty_sub="Marking works with the answer key alone. Rubrics add a shared view of partial credit and the comments students receive.",
    g_rub_gen="Generate rubrics with AI", g_rub_gen_wait="Generating…", g_rub_cols=["Criterion", "Questions", "Weight"], g_rub_add="+ Add item", g_rub_total="Total", g_rub_total_ng="Weights must add up to 100%",
    g_rub_regen="Regenerate", g_rub_ai="AI generated", g_rub_ph="Enter a criterion",
    g_rubrics=[("Computing r and reading its sign", "Works out r correctly and judges positive vs negative correlation", "Q1 · Q2", 30),
               ("Reading the scatter plot and spotting outliers", "Explains the slope of the scatter and the outlier with a reason", "Q2(2) · Q3", 25),
               ("Coefficient of determination and strength", "Works out r² and judges the strength of the correlation", "Q4", 15),
               ("Correlation vs causation, significance", "States correlation ≠ causation with a third-variable example; judges significance from n and p", "Q5 · Q6", 30)],
    g_ql_h="Question List", g_ql_draft="Draft — not saved yet. AI wrote what it could read; empty cells mean nothing was detected.",
    g_ql_saved="Saved. Marking runs against this question list.", g_cols=["Question index", "Correct Answer", "Max Score", "Tag"],
    g_total_q="Total questions:", g_total_s="LO Total Score:", g_pts="pts", g_save="✓ SAVE", g_saved_chip="Saved",
    g_preview="Previewing", g_preview_hint="Compare the uploaded file against the extracted list on the right.", g_page="Page", g_add_q="+ add question",
    g_tag_ph="— select tag", g_tags={"k": "K", "t": "T"}, g_tags_full={"k": "Knowledge & skills", "t": "Thinking & judgement"},
    g_questions=[("1", "r = 0.82", 1, "k"), ("2(1)", "Positive correlation", 1, "k"), ("2(2)", "Downward · r < 0", 1, "k"), ("3", "One outlier on the scatter plot", 2, "t"),
                 ("4(1)", "", 1, "k"), ("4(2)", "", 1, "k"), ("5", "Correlation ≠ causation · third variable", 2, "t"), ("6", "n = 30, p < 0.05", 1, "t")],
    g_seg=["To Mark", "Marked"], g_lo_cols=["#", "Learning Objective", "Course · Book", "Progress"], g_marked="{m}/{n} marked", g_returned="{m}/{n} returned",
    g_menu_import="Bulk Import Submissions", g_open_ov="Open overview",
    g_imp_h="Bulk Import Submissions", g_layout="Layout", g_layout_sub="Sheet layout on the scanned PDF",
    g_single="Single-sided A4", g_single_tag="Phase 1 · MVP", g_single_help="1 PDF page = 1 student submission. The header carries the External LO ID and the username (QR). Enough when every question fits on one side.",
    g_double="Double-sided A4", g_double_tag="Multi-page policy", g_double_help="One sheet, both sides = 1 submission. The ID is on the front only; the back is matched to the front scanned just before it. A missing back surfaces as a question-count error.",
    g_imp_drop_sub="PDFs scanned on the copier (MFP) · designed for 100+ pages and 100+ MB per file · uploaded direct to storage",
    g_imp_files=[("scan_20261110_quiz07_A.pdf", "18 pages · 42 MB"), ("scan_20261110_quiz07_B.pdf", "12 pages · 28 MB")],
    g_uploaded="Uploaded", g_pages="Pages uploaded", g_expected="Submissions expected",
    g_read_hint="Read from the QR / header of every page to match it up:", g_read_items=["test_id — the External LO ID, matching the page to a learning objective", "student_id — the username, matching the page to a student", "page X / Y — not used"],
    g_start="Start processing", g_cancel_up="Cancel upload",
    g_bg="Processing in the background", g_job="Job", g_job_id="JOB-7A2F", g_job_note="you can leave this page, processing continues", g_leave="Leave and notify me",
    g_stages=[("Rasterise pages", "30 pages in", "done"), ("Deskew & auto-rotate", "3 deskewed", "done"), ("Blank & bleed-through filter", "0 blank skipped", "done"),
              ("QR / OCR extraction", "30 / 30", "done"), ("Pair each back with its front", "not used for single-sided A4", "na"), ("Verify the question count", "29 / 30", "run"),
              ("Match to students and LOs", "", "todo"), ("Creating Learnosity questions", "", "todo")],
    g_demo="DEMO: done", g_res_h="Submissions", g_res_cols=["#", "", "Username", "Student Name", "External LO ID", "Learning Objective", "Start Page"],
    g_res_rows=[("KU-2041", "Hanako Yamada", "KU-STAT-Q07", "1/30", ""), ("KU-2042", "Taro Sato", "KU-STAT-Q07", "2/30", ""), ("KU-2043", "Ichiro Suzuki", "KU-STAT-Q07", "3/30", ""),
                ("", "", "KU-STAT-Q07", "4/30", "user"), ("KU-2045", "Ken Takahashi", "KU-STAT-Q07", "5/30", "q"), ("KU-2046", "Sakura Ito", "KU-STAT-Q07", "6/30", ""),
                ("KU-2047", "Daiki Watanabe", "KU-STAT-Q07", "7/30", ""), ("KU-2048", "Yui Nakamura", "KU-STAT-Q07", "8/30", "")],
    g_res_more="… 22 more rows", g_err_user="Username not detected — required", g_err_q="7 of 8 question indexes found — does not match the 8 preset on this LO. Re-scan this sheet.",
    g_not_detected="not detected", g_only_err="Show only rows that need attention", g_res_hint="2 rows need attention (1 Username · 1 question count) · 28 rows can be imported now.",
    g_res_ok="✓ every row is complete", g_aimark="AI-mark {n} submissions", g_cell_hint="Click to clear this value and type a new one · pick from the list or press Enter",
    g_q_detail="{f} of {n} questions · {p} page", g_pageview="Open page",
    g_ov_h="Overview", g_basic="Basic info", g_b_book="Book", g_b_course="Course", g_b_ext="External LO ID", g_b_marker="Marker", g_marker_v="Prof. Yasumoto",
    g_apv_short="Approval workflow", g_role_t="Teacher", g_role_a="Admin", g_role_hint="Who is looking at this screen. With an approval workflow the two roles can do different things.",
    g_bulk_return="Bulk Return To Students", g_bulk_finish="Bulk Finish Marking", g_bulk_approve="Bulk Approve Marking", g_start_mark="Start Marking",
    g_return_dis="An approval workflow is on, so the teacher cannot return. An Admin approves and returns.",
    g_ov_cols=["Student", "Status", "Total Score"], g_max="Max", g_avg="Course average", g_subs_n="{n} submissions",
    g_status={"nc": "Not Confirmed", "c": "Confirmed", "rt": "Returned"},
    g_students=[("Hanako Yamada", "KU-2041", "c", [1, 1, 1, 2, 1, 1, 1, 1]), ("Taro Sato", "KU-2042", "nc", [1, 1, 0, 2, 1, 0, 2, 1]), ("Ichiro Suzuki", "KU-2043", "nc", [1, 0, 1, 1, 1, 1, 0, 1]),
                ("Misaki Tanaka", "KU-2044", "nc", [1, 1, 1, 2, 1, 1, 2, 1]), ("Ken Takahashi", "KU-2045", "nc", [0, 1, 1, 0, 1, 0, 1, 0]), ("Sakura Ito", "KU-2046", "nc", [1, 1, 1, 1, 0, 1, 2, 0]),
                ("Daiki Watanabe", "KU-2047", "nc", [1, 0, 0, 2, 1, 1, 1, 1])],
    g_mk_pos="Student {i} of {n}", g_summary="Summary", g_confirmed="Confirmed", g_not_confirmed="Not Confirmed", g_pdf_lbl="Scan", g_zoom="80%",
    g_score="Score", g_total="Total", g_close="Close", g_fb_lbl="Feedback", g_fb_add="+ Add feedback", g_fb_del="Remove feedback", g_fb_hint="One per question. Edit the AI's draft, or remove it and write your own.", g_confirm_next="Confirm and Next", g_edited="{n} changed",
    g_mark_o="Correct — award full marks", g_mark_t="Partially correct — enter a score (teacher only)", g_mark_x="Incorrect — zero", g_back_hint="Pick any student from the list on the left to go back",
    g_sheet_title="Session 7 check-up quiz", g_sheet_sub="Regional & Environmental Statistics · 10 Nov 2026 · Name:", g_ai_line="AI first pass · ○ / ✕ only · △ is for the teacher",
)
JA.update(G_JA); EN.update(G_EN)

G_CSS = """
/* AI Grading — the paper LO */
.lm-type.ppr{background:#EDE7F6;color:#5E35B1}
.tchip.ppr{background:#EDE7F6;border-color:transparent;color:#5E35B1}
.gradio{display:flex;align-items:center;gap:8px;font-size:14px}
.gradio .rd{width:18px;height:18px;border-radius:50%;border:2px solid #757575;display:inline-flex;align-items:center;justify-content:center;flex:0 0 18px}
.gradio.on .rd{border-color:#2196F3}.gradio.on .rd::after{content:"";width:10px;height:10px;border-radius:50%;background:#2196F3}
.gradio.dis{color:#BDBDBD}.gradio.dis .rd{border-color:#BDBDBD}
.gql{width:100%;border-collapse:collapse;font-size:13px;table-layout:fixed}
.gql th,.gql td{border:1px solid #E0E0E0;padding:6px 10px;text-align:left;vertical-align:middle;height:40px}
.gql th{background:#FAFAFA;font-weight:500;color:#424242}
.gql td.num,.gql th.num{text-align:right}
.gql td.empty{color:#BDBDBD;font-style:italic}
.gql .rowctl{display:flex;gap:4px;color:#9E9E9E;font-size:11px}
.gql .rowctl span{width:18px;height:18px;border:1px solid #E0E0E0;border-radius:3px;display:inline-flex;align-items:center;justify-content:center;background:#fff}
.gpill{display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 10px;border-radius:12px;background:#F5F5F5;font-size:12px;color:#424242}
.gpill b{color:#212121}
.gsheet{background:#fff;border:1px solid #E0E0E0;box-shadow:0 1px 3px rgba(0,0,0,.12);padding:22px 26px;display:flex;flex-direction:column;gap:10px;font-size:11px;color:#424242}
.gsheet .ln{height:8px;border-radius:2px;background:#EEEEEE}
.gsheet .q{display:flex;align-items:center;gap:10px;padding:6px 0;border-bottom:1px dashed #EEEEEE}
.gsheet .q b{width:34px;color:#212121}.gsheet .q .ln{flex:1}
.gsheet .q .box{width:64px;height:22px;border:1px solid #9E9E9E;border-radius:2px;display:inline-flex;align-items:center;justify-content:center;font-family:'Noto Sans JP',sans-serif;font-weight:500;color:#1A237E}
.gsheet .q .ai{width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700}
.gsheet .q .ai.o{color:#2E7D32;border:2px solid #2E7D32}.gsheet .q .ai.x{color:#C62828}
.gmc{text-align:center;font-weight:500;min-width:56px}
.gmc.full{background:rgba(76,175,80,.14);color:#2E7D32}.gmc.zero{background:#FEEBEE;color:#C62828}.gmc.part{background:#FFF3E0;color:#C77700}.gmc.avg{background:#FAFAFA;color:#616161;font-weight:400}
.gmc .of{color:#9E9E9E;font-weight:400;font-size:11px}
.gstage{display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid #F5F5F5;font-size:14px}
.gstage .st{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;flex:0 0 22px}
.gstage.done .st{background:rgba(76,175,80,.16);color:#2E7D32}.gstage.run .st{background:#E3F2FD;color:#0B79D0}
.gstage.na{color:#9E9E9E}.gstage.na .st{background:#F5F5F5;color:#BDBDBD}.gstage.todo{color:#9E9E9E}.gstage.todo .st{border:2px solid #E0E0E0}
.gstage .cnt{margin-left:auto;color:#757575;font-size:13px}
.grow-err td{background:#FEEBEE}.grow-err .rerr{display:block;font-size:11px;color:#C62828;white-space:normal;margin-top:2px}
.grow-hand td{background:#E3F2FD}
.gsel{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);background:#212121;color:#fff;border-radius:8px;padding:10px 16px;display:flex;align-items:center;gap:16px;font-size:14px;box-shadow:0 6px 16px rgba(0,0,0,.3);z-index:20}
.gsel a{color:#90CAF9}
.gmk{display:grid;grid-template-columns:240px 1fr 380px;height:100%;min-height:0}
.gmk .rail{border-right:1px solid #E0E0E0;background:#FAFAFA;display:flex;flex-direction:column;min-height:0}
.gmk .stu{display:flex;align-items:center;gap:10px;padding:10px 16px;font-size:14px;cursor:pointer;border-left:3px solid transparent}
.gmk .stu.on{background:#E3F2FD;border-left-color:#2196F3}
.gmk .stu .dot{width:10px;height:10px;border-radius:50%;background:#BDBDBD;flex:0 0 10px}.gmk .stu.done .dot{background:#4CAF50}
.gmk .viewer{background:#ECEFF1;display:flex;flex-direction:column;min-height:0}
.gmk .panel{border-left:1px solid #E0E0E0;display:flex;flex-direction:column;min-height:0}
.qrow{padding:10px 16px;border-bottom:1px solid #F0F0F0;display:flex;flex-direction:column;gap:6px}
.qrow.hand{background:#E3F2FD}
.qrow .qh{display:flex;justify-content:space-between;font-size:13px}.qrow .qh b{font-weight:500}.qrow .qh span{color:#757575}
.qrow .qc{display:flex;align-items:center;gap:8px}
.sbox{width:56px;height:32px;border:1px solid #BDBDBD;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;font-weight:500;font-size:14px;background:#fff}
.sbox.full{border-color:#4CAF50;color:#2E7D32}.sbox.zero{border-color:#E57373;color:#C62828}.sbox.part{border-color:#FFB74D;color:#C77700}
.mkb{width:32px;height:32px;border-radius:4px;border:1px solid #E0E0E0;background:#fff;font-size:16px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;color:#757575;font-family:inherit}
.mkb.o.on{background:rgba(76,175,80,.16);border-color:#4CAF50;color:#2E7D32}.mkb.t.on{background:#FFF3E0;border-color:#FFB74D;color:#C77700}.mkb.x.on{background:#FEEBEE;border-color:#E57373;color:#C62828}
"""

def g_icon(size=16):
    return mi("edit", size)

def g_head(S, L, screen, crumbs, title, chip=True, acts="", sub=""):
    return f'''{tcrumbs(S, screen, crumbs)}
  <div class="tphead">
    <h1>{title}{(f'<span class="tchip ppr">{g_icon(14)}{S["g_type_short"]}</span><span class="tchip published">{S["t_pub"]}</span>') if chip else ""}</h1>
    <div class="acts">{acts}</div>
  </div>{sub}'''

# ---------- G1 · Add LO dialog, Paper Submission type (US-1) ----------
G_DLG_LOGIC = """state = { apv: false, allow: true };
  renderVals() { return { ap: this.state.apv ? "on" : "", apOn: this.state.apv, toggleAp: () => this.setState({ apv: !this.state.apv }),
    al: this.state.allow ? "on" : "", alOn: this.state.allow, alOff: !this.state.allow, toggleAl: () => this.setState({ allow: !this.state.allow }) }; }"""

def g_dialog(S, L):
    """DialogCreateLearningMaterial with the Paper Submission type chosen (AI Grading US-1): General Info as for
    any LO plus Paper Count; Settings — Manual Grading fixed to On (Off shown, disabled), the marking-approval
    switch, the NEW Allow student to submit switch (default Off, help text per state), Score to Pass, Capped
    Score, Password. Rules, URL tracking, Practice Mode, Enforce answer checking are not shown for this type."""
    ro = ' style="background:#FAFAFA"'
    dialog = f'''<div class="tscrim">
  <div class="dlg">
    <div class="dlg-head"><h2>{S["t_dlg_title"]}</h2><a class="ticon" href="{tfn("T-Book", L)}" aria-label="{S["t_cancel"]}">{mi("close", 24)}</a></div>
    <div class="dlg-body">
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_general"]}</h3>
        <div class="lm-grid">
          <label class="field"><span class="lbl">{S["t_dlg_select"]} <span class="req">*</span></span><span class="in" style="gap:8px"><span class="lm-type ppr" style="width:22px;height:22px">{g_icon(14)}</span>{S["g_type"]}<span class="tchip new">{S["t_new"]}</span><span class="gr">{mi("expandMore", 22)}</span></span></label>
          {field(S["t_f_name"], S["g_dlg_name"], required=True)}
          <div class="span2">{field(S["t_f_desc"], S["g_dlg_desc"], area=True)}</div>
          {field(S["t_f_ext"], S["g_ext"])}
          {field(S["g_f_paper"], S["g_v_paper"])}
        </div>
      </div>
      <div class="lm-section">
        <h3 class="sec-head">{S["t_dlg_settings"]}</h3>
        <div class="settings-list">
          <div class="setting">
            <span class="setting-label" style="font-weight:500">{S["g_mg"]}</span>
            <div style="display:flex;gap:24px;align-items:center;margin-top:6px">
              <span class="gradio dis"><span class="rd"></span>{S["g_mg_off"]}</span>
              <span class="gradio on"><span class="rd"></span>{S["g_mg_on"]}</span>
              <span class="helper" style="margin:0">{mi("lock", 14, "#9E9E9E")} {S["g_mg_note"]}</span>
            </div>
          </div>
          <div class="setting">
            <button class="switch {{{{ap}}}}" onClick="{{{{toggleAp}}}}"><span class="track"></span><span>{S["g_apv"]}</span></button>
            <sc-if value="{{{{apOn}}}}" hint-placeholder-val="{{{{false}}}}"><span class="helper">{S["g_apv_help"]}</span></sc-if>
          </div>
          <div class="setting">
            <button class="switch {{{{al}}}}" onClick="{{{{toggleAl}}}}"><span class="track"></span><span>{S["g_allow"]}</span><span class="tchip new" style="margin-left:8px">{S["t_new"]}</span></button>
            <sc-if value="{{{{alOff}}}}" hint-placeholder-val="{{{{true}}}}"><span class="helper">{S["g_allow_off"]}</span></sc-if>
            <sc-if value="{{{{alOn}}}}" hint-placeholder-val="{{{{false}}}}"><span class="helper">{S["g_allow_on"]}</span></sc-if>
          </div>
          <div class="setting">
            <div class="lm-grid">
              {field(S["g_pass"], S["g_v_pass"])}
              {field(S["g_cap"], S["g_v_cap"])}
              {field(S["g_pw"], S["g_pw_ph"], placeholder=True, icon="lock")}
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="dlg-foot"><a class="tbtn" href="{tfn("T-Book", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("G-Detail", L)}">{S["t_confirm"]}</a></div>
  </div>
</div>'''
    return tpage(S, "G-Dialog", S["g_titles"]["dialog"], book_page(S, L, "G-Dialog", extra=dialog), logic=G_DLG_LOGIC)

# ---------- G2 · LO detail — upload and the flat question list (US-3, US-4) ----------
G_DET_LOGIC = """state = { saved: false, page: 1, rub: "none", opt: false, on: [true, true, true, true, false, false], w: [30, 25, 15, 30, 0, 0] };
  renderVals() {
    const st = this.state;
    const out = { draft: !st.saved, saved: st.saved, save: () => this.setState({ saved: true }),
      pg: String(st.page), prev: () => this.setState({ page: 1 }), next: () => this.setState({ page: 2 }),
      optOn: st.opt ? "on" : "", toggleOpt: () => this.setState({ opt: !st.opt }),
      rubNone: st.rub === "none", rubWait: st.rub === "wait", rubList: st.rub === "list",
      gen: () => { this.setState({ rub: "wait" }); setTimeout(() => this.setState({ rub: "list", on: [true, true, true, true, false, false], w: [30, 25, 15, 30, 0, 0] }), 1400); },
      add: () => { const on = st.on.slice(); const i = on.indexOf(false); if (i >= 0) { on[i] = true; this.setState({ on }); } } };
    let total = 0;
    for (let k = 0; k < 6; k++) {
      out["h" + k] = st.on[k] ? "" : "rowoff"; out["w" + k] = String(st.w[k]); if (st.on[k]) total += st.w[k];
      out["d" + k] = () => { const on = st.on.slice(); on[k] = false; this.setState({ on }); };
      out["e" + k] = (e) => { const w = st.w.slice(); w[k] = Math.max(0, Math.min(100, parseInt(e.target.value || "0", 10) || 0)); this.setState({ w }); };
    }
    out.total = String(total); out.totalOk = total === 100; out.totalNg = total !== 100;
    return out;
  }"""

def g_sheet(S, scores=None, with_ai=False):
    """A drawn quiz sheet: title line, name box, one line per question with the answer box; with_ai adds the
    AI's ○ / ✕ per question (the marking screen)."""
    rows = ""
    for k, (idx, ans, mx, tag) in enumerate(S["g_questions"]):
        ai = ""
        if with_ai and scores is not None:
            v = scores[k]
            ai = f'<span class="ai {"o" if v >= mx else "x"}">{"○" if v >= mx else "✕"}</span>'
        rows += f'<div class="q"><b>{idx}</b><span class="ln"></span><span class="ln" style="flex:.6"></span><span class="box">{ans[:6] if ans else ""}</span>{ai}</div>'
    return f'''<div class="gsheet">
    <div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:14px;color:#212121">{S["g_sheet_title"]}</b><span style="font-family:monospace;font-size:10px;color:#757575">▣ {S["g_ext"]} ・ KU-2041</span></div>
    <div style="font-size:10px;color:#757575">{S["g_sheet_sub"]} <span style="display:inline-block;width:120px;border-bottom:1px solid #9E9E9E"></span></div>
    <div class="ln" style="width:70%"></div>
    {rows}
  </div>'''

def g_detail(S, L):
    """The paper LO under Submission Grading › Learning Objectives (US-3 upload, US-4 flat question list): one upload
    area for Question and Answer PDFs — after Process each file shows what AI classified it as — then the
    question list: the uploaded sheet on the left (paginated, zoom), the flat grid on the right (Question index ·
    Correct Answer · Max Score · Tag; cells AI could not read stay empty), totals and per-tag pills, a draft
    banner until SAVE. Click SAVE."""
    files = "".join(f'<span class="tfile"><span class="fi" style="background:#FEEBEE;color:#C62828">{mi("description", 18)}</span>{n}<span class="cell-muted" style="font-size:12px">{sz}</span>'
                    f'<span class="tchip type" style="height:20px;font-size:11px" title="{S["g_detected"]}">{mi("spark", 12)}{kind}</span><span class="ticon sm">{mi("close", 16)}</span></span>'
                    for n, kind, sz in S["g_files"])
    qs = S["g_questions"]
    rows = ""
    for i, (idx, ans, mx, tag) in enumerate(qs):
        anscell = f'<td>{ans}</td>' if ans else f'<td class="empty">{S["g_not_detected"]}</td>'
        tagcell = f'<span class="tchip filled" style="height:22px;font-size:12px">{S["g_tags"][tag]} {S["g_tags_full"][tag]}</span>' if tag else f'<span class="cell-muted">{S["g_tag_ph"]}</span>'
        rows += (f'<tr><td style="width:36px;text-align:center"><span class="cbx-td"></span></td><td style="width:78px"><span class="rowctl"><span>+</span><span>▲</span><span>▼</span></span></td>'
                 f'<td><b style="font-weight:500">{idx}</b></td>{anscell}<td class="num">{mx}</td><td>{tagcell}</td></tr>')
    total_q = len(qs); total_s = sum(m for _, _, m, _ in qs)
    pills = "".join(f'<span class="gpill">{S["g_tags"][t]}<b>{sum(m for _, _, m, tg in qs if tg == t)}{S["g_pts"]}</b></span>' for t in ("k", "t"))
    # Book Management owns the question and answer key (PM, 30 Sep): the LO's Content tab, as T3 is for AI Feedback;
    # Submission Grading keeps the student PDFs, the submission list and the per-submission detail (G4–G7)
    body = tnav(S, "book") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {g_head(S, L, "G-Detail", [(S["t_bm"], tfn("T-Book", L)), (S["t_book"], tfn("T-Book", L)), (S["g_lo"], None)], S["g_lo"],
           acts=f'<a class="tbtn" href="{tfn("G-Overview", L)}">{mi("people", 18)}{S["t_view_subs"]}</a><a class="tbtn outlined" href="{tfn("G-Dialog", L)}">{mi("edit", 18)}{S["t_edit"]}</a><span class="ticon">{mi("more", 24)}</span>')}
  <div class="tabs"><span class="tab on">{S["t_lo_tabs"][0]}</span><a class="tab" href="{tfn("G-Dialog", L)}">{S["t_lo_tabs"][1]}</a></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper">
      <div class="ph"><h3>{S["g_up_h"]}</h3><span class="helper" style="margin:0;display:flex;gap:6px;align-items:center">{mi("info", 16, "#757575")}{S["g_up_hint"]}</span></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:14px">
        <div class="tdrop">{mi("cloudUp", 22)}{S["g_drop"]}<span style="color:#757575;font-weight:400">{S["sep"]} {S["g_drop_sub"]}</span></div>
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">{files}<span class="tchip published" style="margin-left:6px">{mi("checkCircle", 14)}{S["g_processed"]}</span>
          <span class="spc" style="flex:1"></span><span class="tbtn contained dis">{mi("spark", 18)}{S["g_process"]}</span></div>
        <div style="display:flex;flex-direction:column;gap:2px"><button class="switch {{{{optOn}}}}" onClick="{{{{toggleOpt}}}}"><span class="track"></span><span>{S["g_rub_opt"]}</span><span class="tchip new" style="margin-left:8px">{S["t_new"]}</span></button><span class="helper" style="margin:0 0 0 52px">{S["g_rub_opt_help"]}</span></div>
      </div>
    </div>
    <div class="tpaper">
      <div class="ph"><h3>{S["g_ql_h"]}</h3>
        <span style="display:flex;align-items:center;gap:10px"><span class="gpill">{S["g_total_q"]}<b>{total_q}</b></span><span class="gpill">{S["g_total_s"]}<b>{total_s} {S["g_pts"]}</b></span><span style="width:1px;height:20px;background:#E0E0E0"></span>{pills}</span></div>
      <div class="pb" style="display:grid;grid-template-columns:38% 1fr;gap:20px;align-items:start">
        <div style="display:flex;flex-direction:column;gap:10px">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px">
            <span class="tchip filled" style="max-width:220px;overflow:hidden;text-overflow:ellipsis">{S["g_preview"]}: {S["g_files"][0][0]}</span>
            <span style="display:flex;align-items:center;gap:6px;font-size:13px;color:#616161"><button class="ticon sm" onClick="{{{{prev}}}}">{mi("back", 16)}</button><span class="num">{{{{pg}}}} / 2</span><button class="ticon sm" onClick="{{{{next}}}}" style="transform:rotate(180deg)">{mi("back", 16)}</button><span style="margin-left:8px">− {S["g_zoom"]} +</span></span>
          </div>
          {g_sheet(S)}
          <span class="helper" style="margin:0">{S["g_preview_hint"]}</span>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px;min-width:0">
          <table class="gql"><thead><tr><th style="width:36px"><span class="cbx-th"></span></th><th style="width:78px"></th><th style="width:110px">{S["g_cols"][0]}</th><th>{S["g_cols"][1]}</th><th class="num" style="width:80px">{S["g_cols"][2]}</th><th style="width:170px">{S["g_cols"][3]}</th></tr></thead>
            <tbody>{rows}</tbody></table>
          <div style="display:flex;justify-content:space-between;align-items:center"><span class="helper" style="margin:0">{S["g_add_q"]}</span>
            <span><sc-if value="{{{{draft}}}}" hint-placeholder-val="{{{{true}}}}"><button class="tbtn contained" onClick="{{{{save}}}}">{S["g_save"]}</button></sc-if>
            <sc-if value="{{{{saved}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip published">{mi("check", 14)}{S["g_saved_chip"]}</span></sc-if></span></div>
        </div>
      </div>
    </div>
    {g_rubrics(S, L)}
  </div>
</div>
</div>'''
    return tpage(S, "G-Detail", S["g_titles"]["detail"], body, logic=G_DET_LOGIC)

def g_rubrics(S, L):
    """The optional rubrics section (PM, 30 Sep): criteria with weights generated by AI from the uploaded materials, as an
    editable list — edit the text and weight, delete a row, add a row; the weights must add up to 100%. Empty until
    generated (or until Process ran with the option on)."""
    rows = ""
    for k in range(6):
        if k < len(S["g_rubrics"]):
            title, desc, qs, w = S["g_rubrics"][k]; ai = f'<span class="tchip type" style="height:18px;font-size:10px">{mi("spark", 10)}{S["g_rub_ai"]}</span>'
        else:
            title, desc, qs, w, ai = "", "", "", 0, ""
        rows += f'''<tr class="{{{{h{k}}}}}">
          <td style="width:36px;text-align:center"><span class="cbx-td"></span></td>
          <td><input class="tinput" style="height:34px;width:100%" defaultValue="{title}" placeholder="{S["g_rub_ph"]}"><span style="display:flex;gap:8px;align-items:center;margin-top:4px"><span class="cell-muted" style="font-size:12px">{desc}</span>{ai}</span></td>
          <td class="num" style="width:110px"><span style="display:inline-flex;align-items:center;gap:4px"><input class="tinput num" style="height:34px;width:64px;text-align:right" defaultValue="{{{{w{k}}}}}" onInput="{{{{e{k}}}}}" inputmode="numeric">%</span></td>
          <td style="width:44px"><button class="ticon sm" onClick="{{{{d{k}}}}}" aria-label="delete">{mi("del", 18)}</button></td></tr>'''
    return f'''<div class="tpaper">
      <div class="ph"><h3 style="display:flex;align-items:center;gap:8px">{S["g_rub_h"]}<span class="tchip filled" style="height:20px;font-size:11px">{S["g_rub_optional"]}</span><span class="tchip new">{S["t_new"]}</span></h3>
        <sc-if value="{{{{rubList}}}}" hint-placeholder-val="{{{{false}}}}"><span style="display:flex;align-items:center;gap:10px"><sc-if value="{{{{totalOk}}}}" hint-placeholder-val="{{{{true}}}}"><span class="gpill">{S["g_rub_total"]}<b>{{{{total}}}}%</b></span></sc-if><sc-if value="{{{{totalNg}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip red">{S["g_rub_total"]} {{{{total}}}}% ・ {S["g_rub_total_ng"]}</span></sc-if><button class="tbtn outlined sm" onClick="{{{{gen}}}}">{mi("autorenew", 16)}{S["g_rub_regen"]}</button></span></sc-if></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:12px">
        <span class="helper" style="margin:0">{S["g_rub_sub"]}</span>
        <sc-if value="{{{{rubNone}}}}" hint-placeholder-val="{{{{true}}}}"><div style="border:1px dashed #E0E0E0;border-radius:4px;padding:28px 20px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center">
          <b style="font-size:14px;font-weight:500">{S["g_rub_empty"]}</b><span class="helper" style="margin:0;max-width:560px">{S["g_rub_empty_sub"]}</span>
          <button class="tbtn contained" style="margin-top:8px" onClick="{{{{gen}}}}">{mi("spark", 18)}{S["g_rub_gen"]}</button></div></sc-if>
        <sc-if value="{{{{rubWait}}}}" hint-placeholder-val="{{{{false}}}}"><div style="border:1px dashed #E0E0E0;border-radius:4px;padding:28px 20px;display:flex;align-items:center;justify-content:center;gap:12px;color:#757575"><span class="pspin" style="width:24px;height:24px;border-width:3px"></span>{S["g_rub_gen_wait"]}</div></sc-if>
        <sc-if value="{{{{rubList}}}}" hint-placeholder-val="{{{{false}}}}">
          <table class="gql"><thead><tr><th style="width:36px"><span class="cbx-th"></span></th><th>{S["g_rub_cols"][0]}</th><th class="num" style="width:110px">{S["g_rub_cols"][2]}</th><th style="width:44px"></th></tr></thead>
            <tbody>{rows}</tbody></table>
          <div style="display:flex;justify-content:space-between;align-items:center"><button class="tbtn neutral sm" onClick="{{{{add}}}}">{S["g_rub_add"]}</button><button class="tbtn contained">{S["g_save"]}</button></div>
        </sc-if>
      </div>
    </div>'''

# ---------- G3 · Submission Grading, the Learning Objectives tab ----------
G_LOS_LOGIC = """state = { seg: "tomark", menu: false };
  renderVals() { return { tm: this.state.seg === "tomark", mk: this.state.seg === "marked", tmCls: this.state.seg === "tomark" ? "on" : "", mkCls: this.state.seg === "marked" ? "on" : "",
    setTm: () => this.setState({ seg: "tomark" }), setMk: () => this.setState({ seg: "marked" }), menuOpen: this.state.menu, toggleMenu: () => this.setState({ menu: !this.state.menu }) }; }"""

def g_lo_row(S, L, i, name, kind, ext, prog_txt, pct, href):
    icon = (f'<span class="lm-type ppr" style="width:22px;height:22px">{g_icon(14)}</span>' if kind == "paper"
            else f'<span class="lm-type" style="width:22px;height:22px">{mi("rateReview", 14)}</span>')
    chip = f'<span class="tchip ppr" style="height:20px;font-size:11px">{S["g_type_short"]}</span>' if kind == "paper" else f'<span class="tchip type" style="height:20px;font-size:11px">{S["t_type_fb"]}</span>'
    return (f'<tr><td class="idx num">{i}</td><td><span style="display:flex;align-items:center;gap:8px">{icon}<a class="cell-link" href="{href}">{name}</a></span>'
            f'<span class="cell-muted" style="display:block;font-size:12px;margin:4px 0 0 30px"><span class="num">{ext}</span> ・ {chip}</span></td>'
            f'<td>{S["t_course_name"]}<span class="cell-muted" style="display:block;font-size:12px">{S["t_book"]}</span></td>'
            f'<td style="min-width:260px">{prog_txt}<span class="progress" style="display:flex;margin-top:6px;min-width:0"><span class="bar" style="flex:1"><i class="good" style="width:{pct}%"></i></span></span></td></tr>')

def g_los(S, L):
    """Submission Grading (ToReviewListPage) on its Learning Objectives tab: one row per LO with submissions —
    the paper LOs with their marked / total progress, the AI Feedback LO with its returned / total — under
    the To Mark / Marked segments; the LO name opens the LO's detail (paper) or overview (feedback). The ⋯
    menu carries Bulk Import Submissions (US-6). Click the segments; click ⋯."""
    tomark = (g_lo_row(S, L, 1, S["g_lo"], "paper", S["g_ext"], S["g_marked"].format(m=12, n=30), 40, tfn("G-Overview", L)) +
              g_lo_row(S, L, 2, S["lo_fb7_name"], "fb", "KU-STAT-R07", S["g_returned"].format(m=3, n=12), 25, tfn("T-List", L)))
    marked = (g_lo_row(S, L, 1, S["g_lo6"], "paper", S["g_ext6"], S["g_marked"].format(m=30, n=30), 100, tfn("G-Overview", L)) +
              g_lo_row(S, L, 2, S["lo_fb6_name"], "fb", "KU-STAT-R06", S["g_returned"].format(m=28, n=30), 93, tfn("T-List", L)))
    menu = f'''<span style="position:relative"><button class="ticon" onClick="{{{{toggleMenu}}}}">{mi("more", 24)}</button>
      <sc-if value="{{{{menuOpen}}}}" hint-placeholder-val="{{{{true}}}}"><div class="tpop" style="right:0;top:44px;min-width:280px"><a class="it" href="{tfn("G-Import", L)}">{mi("cloudUp", 20, "#757575")}{S["g_menu_import"]}</a></div></sc-if></span>'''
    head = "".join(f'<th{" class=idx" if i == 0 else ""}>{c}</th>' for i, c in enumerate(S["g_lo_cols"]))
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "G-LOs", [(S["t_course"], "#"), (S["t_toreview"], None)])}
  <div class="tphead">
    <h1>{S["t_toreview"]}</h1>
    <div class="acts">{menu}</div>
  </div>
  <div class="tabs"><a class="tab" href="{tfn("T-Queue", L)}">{S["t_sg_tabs"][0]}</a><span class="tab on">{S["t_sg_tabs"][1]}</span></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tfilterbar"><div class="left"><span class="tsearch">{mi("search", 20, "#757575")}<span>{S["t_sg_search"]}</span></span><span class="tbtn neutral">{mi("shuffle", 18)}{S["t_filters"]}</span></div></div>
    <div class="tseg" role="group"><button class="{{{{tmCls}}}}" onClick="{{{{setTm}}}}" style="font-family:inherit;border:0;background:none;cursor:pointer">{S["g_seg"][0]} (2)</button><button class="{{{{mkCls}}}}" onClick="{{{{setMk}}}}" style="font-family:inherit;border:0;background:none;cursor:pointer">{S["g_seg"][1]} (2)</button></div>
    <div class="tpaper" style="overflow:hidden">
      <div class="table-scroll"><table class="m"><thead><tr>{head}</tr></thead>
        <tbody><sc-if value="{{{{tm}}}}" hint-placeholder-val="{{{{true}}}}">{tomark}</sc-if><sc-if value="{{{{mk}}}}" hint-placeholder-val="{{{{false}}}}">{marked}</sc-if></tbody></table></div>
      <div class="pagination"><span>{S["t_rows_pp"]} 50</span><span>1-2 / 2</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div>
    </div>
  </div>
</div>
</div>'''
    return tpage(S, "G-LOs", S["g_titles"]["los"], body, logic=G_LOS_LOGIC)

# ---------- G4 · Bulk Import Submissions — layout, upload, confirm (US-6) ----------
G_IMP_LOGIC = """state = { layout: "single", info: false };
  renderVals() { return { single: this.state.layout === "single", dbl: this.state.layout === "double", sCls: this.state.layout === "single" ? "on" : "", dCls: this.state.layout === "double" ? "on" : "",
    setS: () => this.setState({ layout: "single" }), setD: () => this.setState({ layout: "double" }), infoOpen: this.state.info, toggleInfo: () => this.setState({ info: !this.state.info }) }; }"""

def g_import(S, L):
    """Bulk Import Submissions (US-6), a full screen reached from the ⋯ menu of Submission Grading: the sheet
    layout (Single-sided A4 — Phase 1 MVP — or Double-sided A4, with the info panel behind ⓘ), the dropzone for
    the copier's PDFs uploaded straight to storage, the two files listed as uploaded, the page and submission
    counts and what is read from each page, then Start processing. Click the layouts; click ⓘ."""
    files = "".join(f'<div class="titem"><span class="fi" style="width:32px;height:32px;border-radius:4px;background:#FEEBEE;color:#C62828;display:inline-flex;align-items:center;justify-content:center">{mi("description", 18)}</span><span style="flex:1">{n}<span class="cell-muted" style="display:block;font-size:12px">{sz}</span></span>'
                    f'<span class="progress" style="width:200px;min-width:0"><span class="pct">100%</span><span class="bar"><i class="good" style="width:100%"></i></span></span><span class="tchip published" style="height:22px">{mi("checkCircle", 12)}{S["g_uploaded"]}</span><span class="ticon sm">{mi("close", 16)}</span></div>'
                    for n, sz in S["g_imp_files"])
    reads = "".join(f'<li style="margin:2px 0"><span class="num">{r}</span></li>' for r in S["g_read_items"])
    def layout_card(hole_cls, hole_set, name, tag, help_, is_single):
        sketch = ('<div style="width:44px;height:60px;border:1px solid #9E9E9E;border-radius:2px;background:#fff;position:relative"><span style="position:absolute;left:4px;top:4px;width:14px;height:14px;background:#212121;opacity:.8"></span><span style="position:absolute;left:6px;right:6px;top:26px;height:3px;background:#E0E0E0"></span><span style="position:absolute;left:6px;right:6px;top:34px;height:3px;background:#E0E0E0"></span><span style="position:absolute;left:6px;right:6px;top:42px;height:3px;background:#E0E0E0"></span></div>'
                  if is_single else
                  '<div style="display:flex;gap:4px"><div style="width:44px;height:60px;border:1px solid #9E9E9E;border-radius:2px;background:#fff;position:relative"><span style="position:absolute;left:4px;top:4px;width:14px;height:14px;background:#212121;opacity:.8"></span><span style="position:absolute;left:6px;right:6px;top:30px;height:3px;background:#E0E0E0"></span></div><div style="width:44px;height:60px;border:1px dashed #9E9E9E;border-radius:2px;background:#fff;position:relative"><span style="position:absolute;left:6px;right:6px;top:10px;height:3px;background:#E0E0E0"></span><span style="position:absolute;left:6px;right:6px;top:18px;height:3px;background:#E0E0E0"></span></div></div>')
        return (f'<button class="check {{{{{hole_cls}}}}}" onClick="{{{{{hole_set}}}}}" style="align-items:flex-start;padding:14px 16px;border:1px solid #E0E0E0;border-radius:8px;gap:14px;text-align:left;flex:1">'
                f'<span class="cbx" style="border-radius:50%;margin-top:2px">{mi("check", 14, "#fff")}</span>{sketch}<span style="flex:1"><b style="font-weight:500;display:block">{name} <span class="tchip filled" style="height:20px;font-size:11px;margin-left:6px">{tag}</span></b>'
                f'<sc-if value="{{{{infoOpen}}}}" hint-placeholder-val="{{{{true}}}}"><span class="helper" style="margin:6px 0 0;white-space:normal;display:block">{help_}</span></sc-if></span></button>')
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {tcrumbs(S, "G-Import", [(S["t_course"], "#"), (S["t_toreview"], tfn("G-LOs", L)), (S["g_imp_h"], None)])}
  <div class="tphead"><h1>{S["g_imp_h"]}</h1><div class="acts"></div></div>
  <div style="display:flex;flex-direction:column;gap:16px;max-width:1040px">
    <div class="tpaper">
      <div class="ph"><h3>{S["g_layout"]}</h3><span style="display:flex;align-items:center;gap:8px"><span class="helper" style="margin:0">{S["g_layout_sub"]}</span><button class="ticon sm" onClick="{{{{toggleInfo}}}}" title="{S["g_layout_sub"]}">{mi("info", 18, "#757575")}</button></span></div>
      <div class="pb" style="display:flex;gap:16px">
        {layout_card("sCls", "setS", S["g_single"], S["g_single_tag"], S["g_single_help"], True)}
        {layout_card("dCls", "setD", S["g_double"], S["g_double_tag"], S["g_double_help"], False)}
      </div>
    </div>
    <div class="tpaper">
      <div class="ph"><h3>{S["g_uploaded"]}</h3></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:12px">
        <div class="tdrop">{mi("cloudUp", 22)}{S["g_drop"]}<span style="color:#757575;font-weight:400">{S["sep"]} {S["g_imp_drop_sub"]}</span></div>
        <div>{files}</div>
        <div style="display:grid;grid-template-columns:1fr 1fr 1.6fr;gap:16px;align-items:start;padding-top:8px;border-top:1px solid #EEEEEE">
          <div><span class="cell-muted" style="font-size:12px">{S["g_pages"]}</span><b style="display:block;font-size:24px;font-weight:500">30</b></div>
          <div><span class="cell-muted" style="font-size:12px">{S["g_expected"]}</span><b style="display:block;font-size:24px;font-weight:500">30</b><span class="helper" style="margin:0"><sc-if value="{{{{single}}}}" hint-placeholder-val="{{{{true}}}}">{S["g_single"]}: 1 {S["g_page"]} = 1</sc-if><sc-if value="{{{{dbl}}}}" hint-placeholder-val="{{{{false}}}}">{S["g_double"]}: 2 {S["g_page"]} = 1</sc-if></span></div>
          <div><span class="cell-muted" style="font-size:12px">{S["g_read_hint"]}</span><ul style="margin:4px 0 0;padding-left:18px;font-size:13px">{reads}</ul></div>
        </div>
      </div>
    </div>
    <div style="display:flex;justify-content:flex-end;gap:8px"><a class="tbtn" href="{tfn("G-LOs", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("G-Process", L)}">{mi("spark", 18)}{S["g_start"]}</a></div>
  </div>
</div>
</div>'''
    return tpage(S, "G-Import", S["g_titles"]["imp"], body, logic=G_IMP_LOGIC)

# ---------- G5 · processing → result table (US-6) ----------
G_PROC_LOGIC = """state = { stage: "proc", errOnly: false };
  renderVals() { return { proc: this.state.stage === "proc", res: this.state.stage === "result", finish: () => this.setState({ stage: "result" }),
    eo: this.state.errOnly ? "on" : "", hideOk: this.state.errOnly ? "hide" : "", toggleEo: () => this.setState({ errOnly: !this.state.errOnly }) }; }"""

def g_process(S, L):
    """Bulk import, after Start processing (US-6): the job runs in the background — pipeline stages with their
    counts, a stage the layout does not need greyed, Leave and notify me — then the editable result table:
    one row per detected submission (Username · Student · External LO ID · LO · Start Page, the page a link
    into the PDF), red rows with the reason (a username not detected; a question count that does not match
    the LO's), a filter to rows that need attention, the floating delete bar for the selected rows, and AI-mark
    for the clean ones. DEMO finishes the job; click the filter."""
    stages = "".join(f'<div class="gstage {st}"><span class="st">{mi("check", 14) if st == "done" else (mi("autorenew", 14) if st == "run" else "")}</span><span>{name}</span><span class="cnt">{cnt}</span></div>'
                     for name, cnt, st in S["g_stages"])
    rows = ""
    for i, (u, name, ext, pg, err) in enumerate(S["g_res_rows"]):
        bad = bool(err)
        cls = ' class="grow-err"' if bad else ' class="{{hideOk}}"'
        ucell = (f'<span class="cell-muted">—</span><span class="rerr">{S["g_err_user"]}</span>' if err == "user" else f'<span class="num">{u}</span>')
        ncell = (f'<span class="cell-muted">—</span>' if err == "user" else name)
        pcell = (f'<a class="cell-link num" href="#" title="{S["g_pageview"]}">{pg}</a>' + (f'<span class="rerr">{S["g_err_q"]}</span>' if err == "q" else f'<span class="cell-muted" style="display:block;font-size:11px">{S["g_q_detail"].format(f=8, n=8, p=1)}</span>'))
        rows += (f'<tr{cls}><td class="idx num">{i+1}</td><td class="cb"><span class="cbx-td{" on" if bad else ""}"></span></td><td title="{S["g_cell_hint"]}">{ucell}</td><td>{ncell}</td>'
                 f'<td><span class="num">{ext}</span></td><td><span style="display:flex;align-items:center;gap:6px"><span class="lm-type ppr" style="width:20px;height:20px">{g_icon(12)}</span>{S["g_lo"]}</span></td><td>{pcell}</td></tr>')
    rows += f'<tr class="{{{{hideOk}}}}"><td colspan="7" style="text-align:center;color:#9E9E9E;font-size:13px">{S["g_res_more"]}</td></tr>'
    head = "".join(f'<th{" class=idx" if i == 0 else (" class=cb" if i == 1 else "")}>{c}</th>' for i, c in enumerate(S["g_res_cols"]))
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {tcrumbs(S, "G-Process", [(S["t_course"], "#"), (S["t_toreview"], tfn("G-LOs", L)), (S["g_imp_h"], tfn("G-Import", L))])}
  <div class="tphead"><h1>{S["g_imp_h"]}</h1><div class="acts"><span class="tchip filled num">{S["g_job"]} {S["g_job_id"]}</span></div></div>
  <sc-if value="{{{{proc}}}}" hint-placeholder-val="{{{{true}}}}">
  <div style="display:flex;flex-direction:column;gap:16px;max-width:760px">
    <div class="tpaper">
      <div class="ph"><h3>{S["g_bg"]}</h3><span class="helper" style="margin:0">{S["g_job_note"]}</span></div>
      <div class="pb">
        <span class="progress" style="display:flex;margin-bottom:12px"><span class="pct">62%</span><span class="bar" style="flex:1"><i class="good" style="width:62%"></i></span></span>
        {stages}
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:16px"><a class="tbtn" href="{tfn("G-LOs", L)}">{mi("bell", 18)}{S["g_leave"]}</a><button class="tbtn outlined" onClick="{{{{finish}}}}">{S["g_demo"]}</button></div>
      </div>
    </div>
  </div>
  </sc-if>
  <sc-if value="{{{{res}}}}" hint-placeholder-val="{{{{false}}}}">
  <div style="display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px">
      <span style="display:flex;align-items:center;gap:12px"><b style="font-size:16px;font-weight:500">{S["g_res_h"]} 30</b><span class="tchip published">{mi("check", 14)}{S["g_stages"][3][0]} 30 / 30</span></span>
      <button class="check {{{{eo}}}}" onClick="{{{{toggleEo}}}}"><span class="cbx">{mi("check", 14, "#fff")}</span><span>{S["g_only_err"]}</span></button>
    </div>
    <div class="tpaper" style="overflow:hidden;position:relative">
      <div class="table-scroll"><table class="m"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
      <div class="gsel"><span>2 {S["t_selected"] if "t_selected" in S else ""}</span><a href="#">{S["g_unselect"] if "g_unselect" in S else "✕"}</a><a href="#" style="color:#EF9A9A">{mi("del", 16)} {S["t_delete"] if "t_delete" in S else "Delete"}</a></div>
    </div>
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="helper" style="margin:0">{S["g_res_hint"]}</span>
      <span style="display:flex;gap:8px"><a class="tbtn" href="{tfn("G-LOs", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("G-Overview", L)}">{mi("spark", 18)}{S["g_aimark"].format(n=28)}</a></span></div>
  </div>
  </sc-if>
</div>
</div>'''
    return tpage(S, "G-Process", S["g_titles"]["proc"], body, logic=G_PROC_LOGIC)

# ---------- G6 · Overview — the class results matrix (US-7) ----------
G_OV_LOGIC = """state = { apv: false, role: "t" };
  renderVals() { return { ap: this.state.apv ? "on" : "", apOn: this.state.apv, apOff: !this.state.apv, toggleAp: () => this.setState({ apv: !this.state.apv }),
    isT: this.state.role === "t", isA: this.state.role === "a", tCls: this.state.role === "t" ? "on" : "", aCls: this.state.role === "a" ? "on" : "",
    setT: () => this.setState({ role: "t" }), setA: () => this.setState({ role: "a" }) }; }"""

def g_mcell(v, mx):
    cls = "full" if v >= mx else ("zero" if v <= 0 else "part")
    return f'<td class="gmc {cls}">{v}<span class="of">/{mx}</span></td>'

def g_overview(S, L):
    """The paper LO's Overview under Submission Grading (US-7): Basic info (Book · Course · External LO ID ·
    Marker), the approval-workflow switch and the Teacher / Admin view switch — approval off: both see Bulk
    Return To Students; on: the teacher sees Bulk Finish Marking with Return disabled and its reason, the Admin
    sees Bulk Approve Marking — then the class matrix: only students with a submission, Status, Total Score,
    one column per question index (score / max, green full · red zero · amber partial) and the course average
    row. Student name → the marking review. Click the switches."""
    qs = S["g_questions"]; maxes = [m for _, _, m, _ in qs]; total_max = sum(maxes)
    heads = "".join(f'<th style="text-align:center;padding:10px 8px"><b style="font-weight:500">{idx}</b><span class="cell-muted" style="display:block;font-size:11px">{S["g_max"]}: {m}</span></th>' for idx, _, m, _ in qs)
    rows = ""
    n = len(S["g_students"]); col_sum = [0] * len(qs)
    for name, user, st, scores in S["g_students"]:
        tot = sum(scores); pct = int(tot / total_max * 100)
        for k, v in enumerate(scores): col_sum[k] += v
        stchip = {"nc": f'<span class="tchip st-default">{S["g_status"]["nc"]}</span>', "c": f'<span class="tchip st-success">{S["g_status"]["c"]}</span>', "rt": f'<span class="tchip" style="border-color:#BDBDBD">{S["g_status"]["rt"]}</span>'}[st]
        rows += (f'<tr><td class="cb"><span class="cbx-td"></span></td><td><a class="cell-link" href="{tfn("G-Mark", L)}">{name}</a><span class="cell-muted num" style="display:block;font-size:12px">{user}</span></td><td>{stchip}</td>'
                 f'<td><b style="font-weight:500">{tot}</b><span class="cell-muted">/{total_max}</span> <span class="cell-muted" style="font-size:12px">{pct}%</span></td>' + "".join(g_mcell(v, maxes[k]) for k, v in enumerate(scores)) + '</tr>')
    avg = [s / n for s in col_sum]; avg_t = sum(avg)
    foot = (f'<tr><td class="cb"></td><td><b style="font-weight:500">{S["g_avg"]}</b><span class="cell-muted" style="display:block;font-size:12px">{S["g_subs_n"].format(n=n)}</span></td><td></td>'
            f'<td><b style="font-weight:500">{avg_t:.1f}</b><span class="cell-muted">/{total_max}</span> <span class="cell-muted" style="font-size:12px">{int(avg_t / total_max * 100)}%</span></td>' + "".join(f'<td class="gmc avg">{a:.1f}</td>' for a in avg) + '</tr>')
    kv = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in ((S["g_b_book"], S["t_book"]), (S["g_b_course"], S["t_course_name"]), (S["g_b_ext"], f'<span class="num">{S["g_ext"]}</span>'), (S["g_b_marker"], f'{S["g_marker_v"]} <span class="cell-muted">+ 1</span>')))
    actions = f'''<sc-if value="{{{{apOff}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tbtn contained">{S["g_bulk_return"]}</span></sc-if>
        <sc-if value="{{{{apOn}}}}" hint-placeholder-val="{{{{false}}}}">
          <sc-if value="{{{{isT}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tbtn contained">{S["g_bulk_finish"]}</span><span class="tbtn dis" title="{S["g_return_dis"]}">{S["g_bulk_return"]}</span></sc-if>
          <sc-if value="{{{{isA}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tbtn contained">{S["g_bulk_approve"]}</span></sc-if>
        </sc-if>'''
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {g_head(S, L, "G-Overview", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["t_sg_tabs"][1], tfn("G-LOs", L)), (S["g_lo"], None)], S["g_lo"],
           acts=f'<a class="tbtn outlined" href="{tfn("G-Detail", L)}">{mi("edit", 18)}{S["t_edit_in_bm"]}</a><a class="tbtn contained" href="{tfn("G-Mark", L)}">{mi("edit", 18)}{S["g_start_mark"]}</a>')}
  <div class="tabs"><span class="tab on">{S["t_course_tabs"][0]}</span><span class="tab">{S["t_course_tabs"][1]}</span></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper"><div class="ph"><h3>{S["g_basic"]}</h3></div><div class="pb"><dl class="tkv" style="grid-template-columns:160px 1fr 160px 1fr;max-width:none">{kv}</dl></div></div>
    <div class="tpaper" style="overflow:hidden">
      <div class="ph" style="flex-wrap:wrap;gap:12px"><h3>{S["t_course_tabs"][1]}</h3>
        <span style="display:flex;align-items:center;gap:16px;flex-wrap:wrap">
          <button class="switch {{{{ap}}}}" onClick="{{{{toggleAp}}}}"><span class="track"></span><span>{S["g_apv_short"]}</span></button>
          <span class="toggle-group" title="{S["g_role_hint"]}"><button class="{{{{tCls}}}}" onClick="{{{{setT}}}}">{S["g_role_t"]}</button><button class="{{{{aCls}}}}" onClick="{{{{setA}}}}">{S["g_role_a"]}</button></span>
          {actions}
        </span></div>
      <div class="table-scroll"><table class="m tight"><thead><tr><th class="cb"><span class="cbx-th"></span></th><th>{S["g_ov_cols"][0]}</th><th>{S["g_ov_cols"][1]}</th><th>{S["g_ov_cols"][2]}</th>{heads}</tr></thead>
        <tbody>{rows}{foot}</tbody></table></div>
    </div>
  </div>
</div>
</div>'''
    return tpage(S, "G-Overview", S["g_titles"]["ov"], body, logic=G_OV_LOGIC)

# ---------- G7 · Student marking review (US-8) ----------
def g_mark_logic(S):
    """State: the current student, every student's scores (AI first pass) and the teacher's edits; ○ / △ / ✕ set a
    question's score (△ seeds half marks to the nearest 0.5); Confirm and Next confirms and moves to the next
    Not Confirmed student."""
    maxes = [m for _, _, m, _ in S["g_questions"]]
    stu = [{"n": n, "u": u, "st": st, "ai": sc} for n, u, st, sc in S["g_students"]]
    tri = {u: {"c": {"pass": "st-success", "review": "type", "fail": "st-error"}[tg_verdict(u, sum(ai))], "l": S["tg_" + tg_verdict(u, sum(ai))], "f": f"{TG_CONF[u]:.2f}", "n": 2 if u == "KU-2041" else 0} for _, u, _, ai in S["g_students"]}
    return f"""state = {{ cur: 2, mode: "tr", tri: {json.dumps(tri, ensure_ascii=False)}, maxes: {json.dumps(maxes)}, stu: {json.dumps(stu, ensure_ascii=False)}, edits: {{}}, fbs: {{}}, fbOk: {json.dumps(S["q_qfb"], ensure_ascii=False)}, fbNg: {json.dumps(S["q_qfb_ng"], ensure_ascii=False)} }};
  setFb(k, on) {{ const i = this.state.cur; const f = Object.assign({{}}, this.state.fbs); f[i] = Object.assign({{}}, f[i] || {{}}); f[i][k] = on; this.setState({{ fbs: f }}); }}
  scoresOf(i) {{ const e = this.state.edits[i] || {{}}; return this.state.maxes.map((m, k) => (k in e) ? e[k] : this.state.stu[i].ai[k]); }}
  setQ(k, mode) {{ const i = this.state.cur, m = this.state.maxes[k]; const v = mode === "o" ? m : (mode === "x" ? 0 : Math.max(0.5, Math.round(m / 2 * 2) / 2)); const e = Object.assign({{}}, this.state.edits); e[i] = Object.assign({{}}, e[i] || {{}}); e[i][k] = v; this.setState({{ edits: e }}); }}
  renderVals() {{
    const i = this.state.cur, s = this.state.stu[i], sc = this.scoresOf(i), tot = sc.reduce((a, b) => a + b, 0), max = this.state.maxes.reduce((a, b) => a + b, 0);
    const done = this.state.stu.filter(x => x.st !== "nc").length, edited = Object.keys(this.state.edits[i] || {{}}).filter(k => this.state.edits[i][k] !== s.ai[k]).length;
    const v = {{ name: s.n, user: s.u, pos: String(i + 1), n: String(this.state.stu.length), total: String(tot), max: String(max), done: String(done), todo: String(this.state.stu.length - done),
      edited: String(edited), hasEdit: edited > 0, status: s.st, isNc: s.st === "nc",
      next: () => {{ const st = this.state.stu.map((x, j) => j === i ? Object.assign({{}}, x, {{ st: "c" }}) : x); let j = st.findIndex((x, k) => k > i && x.st === "nc"); if (j < 0) j = st.findIndex(x => x.st === "nc"); this.setState({{ stu: st, cur: j < 0 ? i : j }}); }} }};
    this.state.stu.forEach((x, j) => {{ v["stu" + j] = (x.st === "nc" ? "" : "done") + (j === i ? " on" : ""); v["pick" + j] = () => this.setState({{ cur: j }}); v["tr" + j] = j === i; }});
    const tri = this.state.tri[s.u]; v.vcls = tri.c; v.vlab = tri.l; v.conf = tri.f; v.hasChat = tri.n > 0; v.chatN = String(tri.n);
    v.isScan = this.state.mode === "scan"; v.isTr = this.state.mode === "tr"; v.mScan = v.isScan ? "on" : ""; v.mTr = v.isTr ? "on" : ""; v.setScan = () => this.setState({{ mode: "scan" }}); v.setTr = () => this.setState({{ mode: "tr" }});
    sc.forEach((val, k) => {{ const m = this.state.maxes[k]; v["s" + k] = String(val); v["c" + k] = val >= m ? "full" : (val <= 0 ? "zero" : "part");
      v["o" + k] = val >= m ? "on" : ""; v["t" + k] = (val > 0 && val < m) ? "on" : ""; v["x" + k] = val <= 0 ? "on" : ""; v["h" + k] = (k in (this.state.edits[i] || {{}}) && this.state.edits[i][k] !== s.ai[k]) ? "hand" : "";
      v["so" + k] = () => this.setQ(k, "o"); v["st" + k] = () => this.setQ(k, "t"); v["sx" + k] = () => this.setQ(k, "x");
      const fb = (this.state.fbs[i] || {{}}); const has = (k in fb) ? fb[k] : true; v["fb" + k] = has; v["nofb" + k] = !has; v["f" + k] = s.ai[k] >= m ? this.state.fbOk[k] : this.state.fbNg[k]; v["rf" + k] = () => this.setFb(k, false); v["af" + k] = () => this.setFb(k, true); }});
    return v;
  }}"""

def g_mark(S, L):
    """The marking review, a full-screen overlay over the Overview (US-8): left, the students with a status
    dot and the Confirmed / Not Confirmed counts; middle, the scanned sheet with the AI's ○ / ✕ beside each
    answer, page and zoom controls; right, one row per question — Max, the score box, ○ / △ / ✕ (AI marks only
    ○ or ✕; △ is the teacher's partial credit, seeded at half marks), a blue tint on rows the teacher changed
    and an edit count in the header; the total; Close · Confirm and Next. Click ○ / △ / ✕, then Confirm and Next."""
    qs = S["g_questions"]
    stus = "".join(f'<button class="stu {{{{stu{j}}}}}" onClick="{{{{pick{j}}}}}" style="border-top:0;border-right:0;border-bottom:0;background:none;font-family:inherit;text-align:left;width:100%"><span class="dot"></span><span style="flex:1">{n}</span><span class="cell-muted num" style="font-size:11px">{u}</span></button>'
                   for j, (n, u, st, sc) in enumerate(S["g_students"]))
    qrows = "".join(f'''<div class="qrow {{{{h{k}}}}}"><div class="qh"><b>{idx}</b><span>{S["g_max"]}: {mx}</span></div>
        <div class="qc"><span class="cell-muted" style="font-size:12px;width:36px">{S["g_score"]}</span><span class="sbox {{{{c{k}}}}}">{{{{s{k}}}}}</span><span class="cell-muted">/ {mx}</span>
          <span style="display:flex;gap:6px;margin-left:auto"><button class="mkb o {{{{o{k}}}}}" onClick="{{{{so{k}}}}}" title="{S["g_mark_o"]}">○</button><button class="mkb t {{{{t{k}}}}}" onClick="{{{{st{k}}}}}" title="{S["g_mark_t"]}">△</button><button class="mkb x {{{{x{k}}}}}" onClick="{{{{sx{k}}}}}" title="{S["g_mark_x"]}">✕</button></span></div>
        <sc-if value="{{{{fb{k}}}}}" hint-placeholder-val="{{{{true}}}}"><div class="qfbx"><span class="cell-muted" style="font-size:11px;display:flex;justify-content:space-between;align-items:center">{S["g_fb_lbl"]}<button class="ticon sm" style="width:24px;height:24px" onClick="{{{{rf{k}}}}}" title="{S["g_fb_del"]}" aria-label="{S["g_fb_del"]}">{mi("close", 14)}</button></span><textarea class="tinput" style="height:auto;min-height:44px;padding:6px 10px;font-size:12px;line-height:1.5;resize:vertical;width:100%" defaultValue="{{{{f{k}}}}}">{{{{f{k}}}}}</textarea></div></sc-if>
        <sc-if value="{{{{nofb{k}}}}}" hint-placeholder-val="{{{{false}}}}"><button class="tbtn neutral sm" style="align-self:flex-start;height:26px;font-size:12px" onClick="{{{{af{k}}}}}">{S["g_fb_add"]}</button></sc-if></div>'''
                    for k, (idx, ans, mx, tag) in enumerate(qs))
    # the sheet shows the AI's first pass for the student on screen (drawn for the default student, 鈴木); the transcript is per student
    trs = "".join(f'<sc-if value="{{{{tr{j}}}}}" hint-placeholder-val="{{{{{"true" if j == 2 else "false"}}}}}">{tg_transcript(S, u, ai)}</sc-if>' for j, (n_, u, st_, ai) in enumerate(S["g_students"]))
    body = f'''<div class="tscrim" style="padding:0;align-items:stretch">
  <div style="background:#fff;width:100%;display:flex;flex-direction:column;min-height:0">
    <div class="dlg-head" style="padding:10px 20px"><div style="display:flex;align-items:center;gap:12px;min-width:0"><span class="lm-type ppr" style="width:28px;height:28px">{g_icon(16)}</span><h2 style="font-size:18px">{S["g_lo"]}</h2><span class="cell-muted">{S["g_mk_pos"].replace("{i}", "{{pos}}").replace("{n}", "{{n}}")}</span><span class="tchip {{{{vcls}}}}">{{{{vlab}}}}</span><span class="tchip filled">{S["tg_conf"]} <b style="font-weight:500;margin-left:4px">{{{{conf}}}}</b></span><sc-if value="{{{{hasChat}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip filled">{mi("aiTutor", 12)}{S["tg_chatlog"].replace("{n}", "{{chatN}}")}</span></sc-if>
        <sc-if value="{{{{hasEdit}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tchip type">{mi("edit", 12)}{S["g_edited"].replace("{n}", "{{edited}}")}</span></sc-if></div>
      <a class="ticon" href="{tfn("G-Overview", L)}" aria-label="{S["g_close"]}">{mi("close", 24)}</a></div>
    <div class="gmk" style="flex:1">
      <div class="rail">
        <div style="padding:14px 16px;border-bottom:1px solid #E0E0E0"><b style="font-weight:500">{S["g_summary"]} ({{{{n}}}})</b>
          <div style="display:flex;gap:14px;margin-top:6px;font-size:13px"><span style="display:flex;align-items:center;gap:6px"><span class="dot" style="width:10px;height:10px;border-radius:50%;background:#4CAF50;display:inline-block"></span>{S["g_confirmed"]} <b>{{{{done}}}}</b></span><span style="display:flex;align-items:center;gap:6px"><span style="width:10px;height:10px;border-radius:50%;background:#BDBDBD;display:inline-block"></span>{S["g_not_confirmed"]} <b>{{{{todo}}}}</b></span></div></div>
        <div style="overflow:auto;flex:1">{stus}</div>
        <div style="padding:10px 16px;border-top:1px solid #E0E0E0"><span class="helper" style="margin:0">{S["g_back_hint"]}</span></div>
      </div>
      <div class="viewer">
        <div style="display:flex;align-items:center;justify-content:space-between;padding:8px 16px;background:#fff;border-bottom:1px solid #E0E0E0;font-size:13px">
          <span style="display:flex;align-items:center;gap:8px;white-space:nowrap;min-width:0"><b style="font-weight:500">{{{{name}}}}</b><span class="cell-muted num">{{{{user}}}}</span><span class="tchip filled num" style="height:22px;font-size:11px;max-width:150px;overflow:hidden;text-overflow:ellipsis;display:inline-block;line-height:22px">{S["g_pdf_lbl"]}: scan_20261110_quiz07_A.pdf</span></span>
          <span style="display:flex;align-items:center;gap:8px;color:#616161"><span class="tseg" style="height:28px"><button class="{{{{mScan}}}}" style="height:28px;padding:0 10px" onClick="{{{{setScan}}}}">{S["tg_mode_scan"]}</button><button class="{{{{mTr}}}}" style="height:28px;padding:0 10px" onClick="{{{{setTr}}}}">{S["tg_mode_tr"]}</button></span><a class="tbtn outlined sm" style="white-space:nowrap" href="{tfn("G-Compare", L)}">{S["tg_compare_q"]}</a><span style="white-space:nowrap;display:inline-flex;align-items:center;gap:6px">{mi("back", 16)}<span class="num">1 / 1</span><span style="transform:rotate(180deg);display:inline-flex">{mi("back", 16)}</span><span style="margin-left:10px">− {S["g_zoom"]} +</span>{mi("fileDownload", 16)}</span></span>
        </div>
        <div style="flex:1;overflow:auto;padding:24px;display:flex;justify-content:center;align-items:flex-start">
          <sc-if value="{{{{isScan}}}}" hint-placeholder-val="{{{{false}}}}"><div style="width:560px">{g_sheet(S, S["g_students"][2][3], with_ai=True)}</div></sc-if>
          <sc-if value="{{{{isTr}}}}" hint-placeholder-val="{{{{true}}}}">{trs}</sc-if>
        </div>
        <div style="padding:6px 16px;background:#fff;border-top:1px solid #E0E0E0"><span class="helper" style="margin:0">{mi("spark", 14, "#757575")} {S["g_ai_line"]}</span></div>
      </div>
      <div class="panel">
        <div style="padding:12px 16px;border-bottom:1px solid #E0E0E0;display:flex;justify-content:space-between;align-items:center"><b style="font-weight:500">{S["g_total"]}</b><span><b style="font-size:20px;font-weight:500">{{{{total}}}}</b><span class="cell-muted"> / {{{{max}}}}</span></span></div>
        <div style="flex:1;overflow:auto">{qrows}</div>
        <div style="padding:12px 16px;border-top:1px solid #E0E0E0;display:flex;justify-content:space-between;align-items:center;gap:8px">
          <sc-if value="{{{{isNc}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tchip st-default">{S["g_status"]["nc"]}</span></sc-if><sc-if value="{{{{isNc}}}}" hint-placeholder-val="{{{{true}}}}"></sc-if>
          <span style="display:flex;gap:8px;margin-left:auto"><a class="tbtn outlined" href="{tfn("G-Overview", L)}">{S["g_close"]}</a><span class="tbtn outlined" style="color:#C62828;border-color:rgba(198,40,40,.5)" title="{S["g_return_resub_hint"]}">{mi("autorenew", 16)}{S["g_return_resub"]}</span><button class="tbtn contained" onClick="{{{{next}}}}">{S["g_confirm_next"]}{mi("chevron", 18)}</button></span></div>
      </div>
    </div>
  </div>
</div>'''
    # the overview stays underneath; drawn static so the overlay reads as a layer over it
    under = tnav(S, "course") + f'<div class="tmain"><div class="tscroll">{g_head(S, L, "G-Mark", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["g_lo"], None)], S["g_lo"])}</div></div>'
    return tpage(S, "G-Mark", S["g_titles"]["mark"], under + body, logic=g_mark_logic(S))

GSCREENS = ["G-Dialog", "G-Detail", "G-LOs", "G-Import", "G-Process", "G-Overview", "G-Mark"]
GBUILDERS = {"G-Dialog": g_dialog, "G-Detail": g_detail, "G-LOs": g_los, "G-Import": g_import, "G-Process": g_process, "G-Overview": g_overview, "G-Mark": g_mark}


# =====================================================================================
# AI GRADING — the student's side of the Paper Submission LO (the learner web and app).
# Source: jamessim-source/aigradingv1, apps/frontend/src/screens/student (deprecated SPA; the
# acceptance spec): ClassDetail → AssignmentDetails → HomeworkSubmission → HomeworkSubmissionPreview
# → SubmissionAnalysisResult → SubmissionConfirmation → SubmissionReview. Redrawn on this canvas's
# student components and fitted into the Kindai course: 山田 花子 photographs her completed Session 7
# check-up quiz, the AI marks it, she submits it to the teacher, and reads the returned result — the
# 9/10 the dashboards show. Only when the paper LO's Allow student to submit is ON (G1).
# =====================================================================================
Q_JA = dict(
    q_lo_sub="紙で解いて、写真で提出", q_lt="紙提出物", q_chip_todo="未提出", q_chip_ret="返却済み", q_chip_sent="先生の確認待ち",
    q_titles={"detail": "紙提出物 — 課題の詳細", "submit": "紙提出物 — 写真を撮る／アップロード", "preview": "紙提出物 — 確認して分析", "result": "紙提出物 — 分析結果",
              "done": "紙提出物 — 提出完了", "review": "紙提出物 — 提出物の確認"},
    q_mtitles={"detail": "モバイル — 紙提出物の詳細", "submit": "モバイル — 写真を撮る", "preview": "モバイル — 確認して分析", "result": "モバイル — 分析結果",
               "done": "モバイル — 提出完了", "review": "モバイル — 提出物の確認"},
    # assignment details
    q_details="詳細", q_instr="指示", q_instr_body="授業内で配布した確認クイズ（全8問・10点満点）を紙で解き、記入した用紙を写真に撮って提出してください。AIが一次採点し、先生が確認したうえで返却します。",
    q_sub_details="提出の詳細", q_n_questions="{n}問", q_points="{p}点満点", q_submit_work="課題を提出", q_already="提出済み",
    q_flow=[("写真を撮る", "記入した用紙を1ページずつ"), ("AIの採点", "設問ごとに ○ / ✕"), ("先生に提出", "先生が確認して返却")],
    # take / upload
    q_formats="写真 または PDF", q_take_or_upload="写真を撮るかアップロードする", q_capture_clear="記入した用紙の鮮明な写真を撮ってください",
    q_supported="対応フォーマット：画像またはPDF（最大10MB、PDFは1つまで、写真は5枚まで）", q_take_photo="写真を撮る", q_upload="アップロード",
    q_tips_h="写真のヒント", q_tips=["十分な明るさを確保し、影を避ける", "用紙を平らにしてまっすぐに", "すべての設問をフレームに収める", "手書きがはっきり見えるように"],
    q_err_h="提出エラー", q_err_wrong="誤った課題", q_err_wrong_d="この用紙は設問と一致しません。正しいページを撮影しているか確認してください。",
    q_err_unclear="写真が不鮮明です", q_err_unclear_d="回答全体が見えるように、明るい場所で撮り直してください。", q_got_it="了解",
    # preview / analyze
    q_add_more="さらに追加", q_pages_up="{n} / {m} ページ アップロード済み", q_confirm_analyze="確認して分析", q_page_of="{i} / {n} ページ",
    q_analyzing="課題を分析中…", q_analyzed="分析が完了しました", q_see_results="分析結果を見る", q_checking="回答を確認しています。少々お待ちください。", q_progress="進行状況",
    # analysis result
    q_results="分析結果", q_ai_marked="AIがあなたの解答を採点しました。提出すると先生が確認します。",
    q_breakdown="設問ごとの結果", q_ai_scores="AIの採点と、解答キー・採点基準にもとづくコメント", q_total="合計スコア",
    q_q_label="問{idx}", q_submit_teacher="先生に提出する",
    # confirmation
    q_success="提出が完了しました！", q_success_d="解答は先生に送られました。先生が確認すると返却されます。",
    q_sub_time="提出時間", q_sub_time_v="2026年11月10日 16:42", q_correct="正解した設問", q_back_class="コースに戻る", q_view_details="提出の詳細を表示",
    # review (returned)
    q_review="提出物の確認", q_submitted="提出済み", q_sub_date="提出日：", q_sub_date_v="2026年11月10日", q_ret_date_v="2026年11月12日",
    q_teacher_reviewed="先生があなたの結果を確認しました。", q_teacher_badge="先生の確認済み", q_teacher_fb="先生のフィードバック",
    q_fb_body="問5は考え方は合っています。相関係数が大きくても因果関係は言えない、という指摘に「第三の変数」の例（例：気温）を一つ添えると満点でした。次回は散布図の外れ値にも触れてみてください。",
    q_score_lbl="スコア", q_changed="先生が修正", q_ai_lbl="AI",
    q_fb_h="設問ごとのフィードバック", q_fb_sub="学習項目の解答キーと採点基準にもとづくAIのコメントです。",
    q_qfb=["相関係数 r = 0.82 が正しく求められています。", "正の相関と判断できています。", "右下がりの散布図から負の相関（r < 0）と読み取れています。",
           "外れ値が1点あることを正しく指摘しています。", "決定係数を正しく求められています。", "決定係数から相関の強さを「弱い」と判断できています。",
           "「相関≠因果」を第三の変数の例とともに述べられています。", "n = 30 で p < 0.05 となり、有意と判断できています。"],
    q_qfb_ng=["相関係数の値が解答キー（r = 0.82）と一致していません。計算を見直しましょう。", "この散布図は正の相関です。右上がりの分布から判断しましょう。", "右下がりの散布図は負の相関（r < 0）です。",
              "散布図に外れ値が1点あります。位置と根拠を示しましょう。", "決定係数は相関係数の二乗です。計算を見直しましょう。", "決定係数の大きさから相関の強さを判断しましょう。",
              "「相関≠因果」は書けています。採点基準では第三の変数（例：気温）への言及も求めています。", "n = 30 で p < 0.05 なので、有意と判断できます。"],
    q_total_colon="合計スコア：",
    # LO row / to-do
    q_todo_when="11月10日 授業内", q_ret_when="11月12日 返却",
)
Q_EN = dict(
    q_lo_sub="Answer on paper, submit a photo", q_lt="Paper", q_chip_todo="Not submitted", q_chip_ret="Returned", q_chip_sent="Awaiting teacher review",
    q_titles={"detail": "Paper Submission — Assignment details", "submit": "Paper Submission — Take or upload photo", "preview": "Paper Submission — Confirm & Analyze",
              "result": "Paper Submission — Analysis results", "done": "Paper Submission — Submitted", "review": "Paper Submission — Submission review"},
    q_mtitles={"detail": "Mobile — Paper LO details", "submit": "Mobile — Take photo", "preview": "Mobile — Confirm & Analyze", "result": "Mobile — Analysis results",
               "done": "Mobile — Submitted", "review": "Mobile — Submission review"},
    q_details="Details", q_instr="Instructions", q_instr_body="Answer the check-up quiz handed out in class (8 questions, 10 points) on paper, then photograph the completed sheet and submit it. AI marks it first; your teacher reviews the marks and returns the result.",
    q_sub_details="Submission details", q_n_questions="{n} questions", q_points="{p} points", q_submit_work="Submit Your Work", q_already="Already Submitted",
    q_flow=[("Take photos", "one page at a time"), ("AI marks", "○ / ✕ per question"), ("Submit to teacher", "reviewed and returned")],
    q_formats="Photos or a PDF", q_take_or_upload="Take or upload a photo", q_capture_clear="Capture a clear photo of your completed sheet",
    q_supported="Supported: images or PDF (max 10 MB, at most 1 PDF, up to 5 photos)", q_take_photo="Take Photo", q_upload="Upload",
    q_tips_h="Photo tips", q_tips=["Ensure good lighting and avoid shadows", "Keep the page flat and straight", "Include all questions in the frame", "Make sure the handwriting is clear"],
    q_err_h="Submission error", q_err_wrong="Wrong assessment", q_err_wrong_d="This sheet does not match the questions. Make sure you are photographing the right page.",
    q_err_unclear="Photo unclear", q_err_unclear_d="Retake your photo in good lighting with your full answer visible.", q_got_it="Got it",
    q_add_more="Add More", q_pages_up="{n} of {m} pages uploaded", q_confirm_analyze="Confirm & Analyze", q_page_of="Page {i} of {n}",
    q_analyzing="Analyzing Your Work…", q_analyzed="Analysis complete", q_see_results="See the results", q_checking="We are checking your answers. This will take a moment.", q_progress="Progress",
    q_results="Analysis Results", q_ai_marked="AI has marked your work. Submit it and your teacher will review the result.",
    q_breakdown="Question Breakdown", q_ai_scores="AI scores and comments against the LO's answer key and marking guide", q_total="Total Score",
    q_q_label="Q{idx}", q_submit_teacher="Submit to Teacher",
    q_success="Successfully Submitted!", q_success_d="Your work has been sent to your teacher. It comes back once they have reviewed it.",
    q_sub_time="Submission Time", q_sub_time_v="Nov 10, 2026 16:42", q_correct="Questions Correct", q_back_class="Back to the course", q_view_details="View Submission Details",
    q_review="Submission Review", q_submitted="Submitted", q_sub_date="Submitted:", q_sub_date_v="Nov 10, 2026", q_ret_date_v="Nov 12, 2026",
    q_teacher_reviewed="Your teacher has reviewed your results.", q_teacher_badge="Teacher reviewed", q_teacher_fb="Teacher Feedback",
    q_fb_body="Q5 — your reasoning is right. A large correlation coefficient still says nothing about causation; naming one third variable (temperature, for example) would have earned full marks. Next time, mention the outlier in the scatter plot as well.",
    q_score_lbl="Score", q_changed="Changed by teacher", q_ai_lbl="AI",
    q_fb_h="Feedback per question", q_fb_sub="AI comments against the LO's answer key and marking guide.",
    q_qfb=["Correlation coefficient worked out correctly as r = 0.82.", "Correctly judged a positive correlation.", "Read the downward-sloping scatter as a negative correlation (r < 0) — correct.",
           "Correctly spotted the single outlier.", "Coefficient of determination worked out correctly.", "Judged the correlation as weak from the coefficient — correct.",
           "States correlation ≠ causation with a third-variable example — correct.", "Significant at p < 0.05 with n = 30 — correct."],
    q_qfb_ng=["The coefficient differs from the key (r = 0.82). Check the calculation.", "This scatter shows a positive correlation — read the upward slope.", "A downward-sloping scatter means a negative correlation (r < 0).",
              "There is one outlier on the scatter plot — point it out with a reason.", "The coefficient of determination is r squared — recheck the calculation.", "Judge the strength of the correlation from the size of r squared.",
              "\"Correlation is not causation\" is there. The marking guide also asks for a third variable (temperature, for example).", "With n = 30 and p < 0.05 the result is significant."],
    q_total_colon="Total Score:",
    q_todo_when="Nov 10, in class", q_ret_when="Returned Nov 12",
)
JA.update(Q_JA); EN.update(Q_EN)

# The AI's first pass on 山田's sheet: ○ / ✕ only (a △ is the teacher's), so Q5 (2 points) is ✕ → 8/10.
# The teacher's review on G7 gives Q5 partial credit → the returned 9/10 that G-Mark, T14 and T15 show.
Q_AI = [1, 1, 1, 2, 1, 1, 0, 1]
Q_TEACHER = [1, 1, 1, 2, 1, 1, 1, 1]

def q_sheet_photo(w, h, scores=None, page=0, hand=None):
    """The student's completed quiz sheet as a photo: the drawn gsheet with handwritten-looking answers, tilted on a desk.
    The quiz is two pages (G2: 2ページ): page 1 carries Q1–4, page 2 Q5–8."""
    return f'''<span class="qphoto" style="width:{w}px;height:{h}px;flex:0 0 {w}px"><span class="desk"></span><span class="qsheet">{q_sheet(scores, page, hand)}</span></span>'''

def q_sheet(scores=None, page=0, hand=None):
    S = JA  # the sheet itself is in Japanese — it is the paper the class sat
    rows = ""
    hand = hand or ["0.82", "正", "負", "外れ値", "0.35", "弱い", "相関≠因果", "有意"]
    for k, (idx, ans, mx, tag) in enumerate(S["g_questions"]):
        if k // 4 != page:
            continue
        mark = ""
        if scores is not None:
            v = scores[k]
            mark = f'<span class="ai {"o" if v >= mx else "x"}">{"○" if v >= mx else "✕"}</span>'
        rows += f'<div class="q"><b>{idx}</b><span class="ln"></span><span class="ln" style="flex:.6"></span><span class="box">{hand[k]}</span>{mark}</div>'
    head = (f'<div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:14px;color:#212121">{S["g_sheet_title"]}</b><span style="font-family:monospace;font-size:10px;color:#757575">▣ {S["g_ext"]} ・ KU-2041</span></div>'
            f'<div style="font-size:10px;color:#757575">{S["g_sheet_sub"]} <span style="display:inline-block;width:120px;border-bottom:1px solid #9E9E9E;font-family:\'Noto Sans JP\';color:#1A237E;font-style:italic">山田 花子</span></div>'
            if page == 0 else f'<div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:12px;color:#757575">{S["g_sheet_title"]} ・ 2</b><span style="font-family:monospace;font-size:10px;color:#757575">▣ {S["g_ext"]} ・ KU-2041</span></div>')
    return f'''<div class="gsheet">
    {head}
    <div class="ln" style="width:70%"></div>
    {rows}
  </div>'''

def q_score_cls(v, mx):
    return "full" if v >= mx else ("zero" if v == 0 else "part")

def q_breakdown_rows(S, scores, changed=None, mobile=False, flags=None):
    """One row per question — index, score / max — coloured by full / partial / zero, as the source's getScoreColorClasses
    does for the student context, with the AI's one-line feedback per question against the LO's answer key / marking guide
    (PM, 30 Sep: per-question feedback based on the rubrics generated for the LO, instead of the question tag). Read-only:
    the student never edits a score (PM, 30 Sep) — the source's self-marking mode (allowSelfMarking) is not carried."""
    rows = ""
    for k, (idx, ans, mx, tag) in enumerate(S["g_questions"]):
        v = scores[k]
        box = f'<span class="qsc ro">{v}</span>'
        cls = q_score_cls(v, mx)
        chg = (f'<span class="chip hl" style="height:20px;font-size:11px">{S["q_changed"]} ・ {S["q_ai_lbl"]} {changed[k]}</span>'
               if changed is not None and changed[k] != v else "")
        rows += f'''<div class="qrow-s {cls}"><b>{S["q_q_label"].format(idx=idx)}</b>{chg}{flags.get(k, "") if flags else ""}<span class="qsv">{box}<span class="qmax">/{mx}</span></span><span class="qfb">{S["q_qfb"][k] if v >= mx else S["q_qfb_ng"][k]}</span></div>'''
    return rows

def q_total_badge(S, hole=None, total=None, mx=10, mobile=False):
    v = f"{{{{{hole}}}}}" if hole else str(total)
    return f'''<div class="qtotal"><span>{S["q_total"]}</span><b>{v}<i>/{mx}</i></b></div>'''


# ---------- shared logic ----------
Q_PREVIEW_LOGIC = """state = { i: 0, n: 2, busy: false, done: false, pct: 0, err: "" };
  renderVals() {
    const s = this.state;
    return {
      idx: String(s.i + 1), n: String(s.n), isFirst: s.i === 0, isLast: s.i === s.n - 1, on0: s.i === 0 ? "on" : "", on1: s.i === 1 ? "on" : "",
      ready: !s.busy, busy: s.busy && !s.done, done: s.done, pct: String(s.pct), pw: s.pct + "%", hasErr: s.err !== "", noErr: s.err === "",
      errWrong: s.err === "wrong", errUnclear: s.err === "unclear",
      prev: () => this.setState({ i: Math.max(0, s.i - 1) }), next: () => this.setState({ i: Math.min(s.n - 1, s.i + 1) }),
      go0: () => this.setState({ i: 0 }), go1: () => this.setState({ i: 1 }),
      analyze: () => { this.setState({ busy: true, pct: 8 }); let p = 8; const t = setInterval(() => { p = Math.min(100, p + 23); this.setState({ pct: p }); if (p >= 100) { clearInterval(t); setTimeout(() => this.setState({ done: true }), 350); } }, 380); },
      demoWrong: () => this.setState({ err: "wrong" }), demoUnclear: () => this.setState({ err: "unclear" }), closeErr: () => this.setState({ err: "" }),
    };
  }"""

Q_CAR_LOGIC = """state = { i: 0 };
  renderVals() { const st = this.state; return { idx: String(st.i + 1), isFirst: st.i === 0, isLast: st.i === 1, prev: () => this.setState({ i: 0 }), next: () => this.setState({ i: 1 }) }; }"""

# ---------- PC (1280 x 800) ----------
def q_crumb(S):
    return f'{S["course"]} › {S["wk7"]} › {S["t71"]}'

def q_flow_steps(S, cur=0):
    steps = ""
    for i, (l, s) in enumerate(S["q_flow"]):
        steps += f'<div class="step{" cur" if i == cur else (" done" if i < cur else "")}"><span class="line"></span><span class="dot">{i+1}</span><span class="l">{l}</span><span class="s">{s}</span></div>'
    return f'<div class="steps">{steps}</div>'

def q_detail(S, L):
    """AssignmentDetails (source): course, Instructions, Submission Details (#questions), the Submit Your Work button.
    Fitted: the LO header with the paper chip, the three-step flow the AI Feedback assignment also shows."""
    body = header(S, "Q-Detail", S["g_lo"], crumb=q_crumb(S), back_href=fn("Main", L),
                  right_extra=f'<span class="chip lt fb" style="height:26px">{ic("pencil", 12)}{S["q_lt"]}</span>') + f'''
<div class="body"><div class="col" style="width:760px">
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px">
      <div style="display:flex;flex-direction:column;gap:6px;min-width:0">
        <h2 class="h3">{S["g_lo"]}</h2>
        <p class="b2 muted">{S["course"]} {S["sep"]} {S["t71"]}</p>
      </div>
      <span class="chip wait" style="height:28px">{S["q_chip_todo"]}</span>
    </div>
    <div class="divider"></div>
    <p class="sub1">{S["q_instr"]}</p>
    <p class="b1" style="line-height:26px">{S["q_instr_body"]}</p>
    <div class="divider"></div>
    <p class="sub1">{S["q_sub_details"]}</p>
    <div style="display:flex;gap:10px">
      <span class="chip neutral" style="height:28px">{ic("filetext", 14)}{S["q_n_questions"].format(n=len(S["g_questions"]))}</span>
      <span class="chip neutral" style="height:28px">{ic("check", 14)}{S["q_points"].format(p=10)}</span>
      <span class="chip neutral" style="height:28px">{ic("camera", 14)}{S["q_formats"]}</span>
    </div>
  </div>
  <div class="card" style="padding:24px 24px 20px">{q_flow_steps(S, 0)}</div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">
    <a class="btn primary" href="{fn("Q-Submit", L)}">{ic("camera", 18, "#fff")}{S["q_submit_work"]}</a>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles"]["detail"], body)

def q_error_modal(S):
    return f'''<sc-if value="{{{{hasErr}}}}" hint-placeholder-val="{{{{false}}}}"><div class="qerr"><div class="bx">
    <span class="ic">{ic("alert", 28, "currentColor", 2.4)}</span>
    <p class="sub1">{S["q_err_h"]}</p>
    <sc-if value="{{{{errWrong}}}}" hint-placeholder-val="{{{{true}}}}"><p class="b2" style="font-weight:700">{S["q_err_wrong"]}</p><p class="b2 muted" style="line-height:20px">{S["q_err_wrong_d"]}</p></sc-if>
    <sc-if value="{{{{errUnclear}}}}" hint-placeholder-val="{{{{false}}}}"><p class="b2" style="font-weight:700">{S["q_err_unclear"]}</p><p class="b2 muted" style="line-height:20px">{S["q_err_unclear_d"]}</p></sc-if>
    <button class="btn primary" style="margin-top:6px;width:100%" onClick="{{{{closeErr}}}}">{S["q_got_it"]}</button>
  </div></div></sc-if>'''

def q_tips(S):
    return f'<div class="qtips"><b>{S["q_tips_h"]}</b><ul>{"".join(f"<li>{t}</li>" for t in S["q_tips"])}</ul></div>'

def q_submit(S, L):
    """HomeworkSubmission (source): Take Photo / Upload, the photo tips, the supported formats; the bottom error popup
    (Wrong assessment / Photo unclear) is what the analysis returns — DEMO pills raise it here."""
    body = header(S, "Q-Submit", S["q_submit_work"], crumb=f'{S["g_lo"]}', back_href=fn("Q-Detail", L)) + f'''
<div class="body"><div class="col" style="width:760px">
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;flex-direction:column;gap:4px">
      <p class="sub1">{S["q_take_or_upload"]}</p>
      <p class="b2 muted">{S["q_capture_clear"]}</p>
    </div>
    <div style="display:flex;gap:12px">
      <a class="qopt pri" href="{fn("Q-Preview", L)}">{ic("camera", 30)}{S["q_take_photo"]}</a>
      <a class="qopt" href="{fn("Q-Preview", L)}">{ic("upload", 30)}{S["q_upload"]}</a>
    </div>
    <p class="cap">{S["q_supported"]}</p>
    {q_tips(S)}
  </div>
  <div class="card" style="padding:24px 24px 20px">{q_flow_steps(S, 0)}</div>
  <div style="height:8px"></div>
</div></div>
<div class="demo" style="right:20px;bottom:20px;gap:6px"><span class="tag">DEMO</span><button class="btn" style="height:26px;padding:0 10px;background:rgba(255,255,255,.14);color:#fff;font-size:12px" onClick="{{{{demoWrong}}}}">{S["q_err_wrong"]}</button><button class="btn" style="height:26px;padding:0 10px;background:rgba(255,255,255,.14);color:#fff;font-size:12px" onClick="{{{{demoUnclear}}}}">{S["q_err_unclear"]}</button></div>
{q_error_modal(S)}'''
    logic = """state = { err: "" };
  renderVals() { const s = this.state; return { hasErr: s.err !== "", noErr: s.err === "", errWrong: s.err === "wrong", errUnclear: s.err === "unclear",
    demoWrong: () => this.setState({ err: "wrong" }), demoUnclear: () => this.setState({ err: "unclear" }), closeErr: () => this.setState({ err: "" }) }; }"""
    return page(S, S["q_titles"]["submit"], body, logic=logic)

def q_carousel(S, w, h, pages=2, del_btn=True, marks=None, hand=None):
    """The source's ImageCarousel: the current page, ‹ › arrows, the page pill, the delete button on the page."""
    pg1 = q_sheet_photo(w, h, marks, 0, hand)
    pg2 = q_sheet_photo(w, h, marks, 1, hand)
    dl = f'<button class="del" aria-label="delete">{ic("trash", 16)}</button>' if del_btn else ""
    return f'''<div class="qcar" style="height:{h}px">
    <sc-if value="{{{{isFirst}}}}" hint-placeholder-val="{{{{true}}}}">{pg1}</sc-if>
    <sc-if value="{{{{isLast}}}}" hint-placeholder-val="{{{{false}}}}">{pg2}</sc-if>
    <button class="nv l" onClick="{{{{prev}}}}" aria-label="prev">{ic("left", 18)}</button>
    <button class="nv r" onClick="{{{{next}}}}" aria-label="next">{ic("right", 18)}</button>
    {dl}
    <span class="pg">{S["q_page_of"].replace("{i}", "{{idx}}").replace("{n}", str(pages))}</span>
  </div>'''

def q_preview(S, L):
    """HomeworkSubmissionPreview (source): the carousel, Add More (up to 5 photos or 1 PDF), N of 5 pages uploaded, the tips,
    Confirm & Analyze → the Analyzing Your Work state with its progress bar, then the results."""
    body = header(S, "Q-Preview", S["q_submit_work"], crumb=f'{S["g_lo"]}', back_href=fn("Q-Submit", L)) + f'''
<div class="body"><div class="col" style="width:760px">
  <sc-if value="{{{{ready}}}}" hint-placeholder-val="{{{{true}}}}">
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;gap:20px;align-items:flex-start">
      <div style="flex:1 1 auto;min-width:0">{q_carousel(S, 420, 380)}</div>
      <div style="width:220px;flex:0 0 220px;display:flex;flex-direction:column;gap:12px">
        <div class="pstrip" style="flex-wrap:wrap">
          <button class="pth {{{{on0}}}}" onClick="{{{{go0}}}}"><span class="no">1</span>{paper_inline(56, 74, False)}</button>
          <button class="pth {{{{on1}}}}" onClick="{{{{go1}}}}"><span class="no">2</span>{paper_inline(56, 74, False)}</button>
          <a class="pth add" href="{fn("Q-Submit", L)}" aria-label="{S["q_add_more"]}">{ic("plus", 24)}</a>
        </div>
        <p class="b2" style="text-align:center"><b>{S["q_pages_up"].format(n=2, m=5)}</b></p>
        <a class="btn neutral" style="height:40px" href="{fn("Q-Submit", L)}">{ic("plus", 16)}{S["q_add_more"]}</a>
      </div>
    </div>
    {q_tips(S)}
  </div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">
    <button class="btn primary" onClick="{{{{analyze}}}}">{ic("sparkle", 18, "#fff")}{S["q_confirm_analyze"]}</button>
  </div>
  </sc-if>
  <sc-if value="{{{{busy}}}}" hint-placeholder-val="{{{{false}}}}">
  <div class="card" style="padding:56px 32px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">
    <span style="width:80px;height:80px;border-radius:16px;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2">{ic("sparkle", 36, "#395ad2", 1.8)}</span>
    <h2 class="h3" style="font-size:20px">{S["q_analyzing"]}</h2>
    <p class="b2 muted">{S["q_checking"]}</p>
    <div style="width:320px;display:flex;flex-direction:column;gap:8px;margin-top:16px">
      <div style="display:flex;justify-content:space-between" class="cap"><span>{S["q_progress"]}</span><b>{{{{pct}}}}%</b></div>
      <div class="qprog"><i style="width:{{{{pw}}}}"></i></div>
    </div>
  </div>
  </sc-if>
  <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{false}}}}">
  <div class="card" style="padding:56px 32px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">
    <span style="width:80px;height:80px;border-radius:16px;background:#e6f5ee;display:flex;align-items:center;justify-content:center;color:#1f7a4d">{ic("check", 36, "#1f7a4d", 2.6)}</span>
    <h2 class="h3" style="font-size:20px">{S["q_analyzed"]}</h2>
    <a class="btn primary" style="margin-top:8px" href="{fn("Q-Result", L)}">{S["q_see_results"]}{ic("right", 18, "#fff", 2.4)}</a>
  </div>
  </sc-if>
  <div style="height:8px"></div>
</div></div>
<a class="demo" href="{fn("Q-Result", L)}"><span class="tag">DEMO</span>{S["q_results"]} {ic("right", 16, "#fff", 2.4)}</a>'''
    return page(S, S["q_titles"]["preview"], body, logic=Q_PREVIEW_LOGIC)

def q_result(S, L):
    """SubmissionAnalysisResult (source): the AI-marked banner, the carousel with the AI's marks, the Question Breakdown
    with the Total Score badge, per-question score / max coloured full / partial / zero, Submit to Teacher. The source's
    self-marking mode is dropped: the student does not edit scores (PM, 30 Sep)."""
    rows = q_breakdown_rows(S, Q_AI)
    body = header(S, "Q-Result", S["q_results"], crumb=f'{S["g_lo"]}', back_href=fn("Q-Preview", L)) + f'''
<div class="body"><div class="col" style="width:880px">
  <div class="qbanner ai">{ic("sparkle", 18)}<span>{S["q_ai_marked"]}</span></div>
  <div style="display:flex;gap:16px;align-items:flex-start">
    <div style="flex:0 0 400px;display:flex;flex-direction:column;gap:16px">{q_summary(S, L)}<div class="card" style="padding:16px">{q_carousel(S, 368, 400, del_btn=False, marks=Q_AI)}</div></div>
    <div class="card" style="padding:20px 24px;flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px">
        <div><p class="sub1">{S["q_breakdown"]}</p><p class="cap">{S["q_ai_scores"]}</p></div>
      </div>
      {q_total_badge(S, total=sum(Q_AI))}
      <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
    </div>
  </div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">
    <a class="btn primary" href="{fn("Q-Done", L)}">{ic("upload", 18, "#fff")}{S["q_submit_teacher"]}</a>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles"]["result"], body, logic=Q_CAR_LOGIC)

def q_done(S, L):
    """SubmissionConfirmation (source): the green check, Successfully Submitted!, the details card (course, Instructions,
    Submission Time, Questions Correct), Back to Class Homework / View Submission Details. The score shown is the AI's
    first pass (8/10); the teacher's review may change it."""
    body = header(S, "Q-Done", S["g_lo"], crumb=q_crumb(S), back_href=fn("Main", L)) + f'''
<div class="body"><div class="col" style="width:640px">
  <div class="card" style="padding:40px 32px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center">
    <span class="qcheck">{ic("check", 36, "#fff", 3)}</span>
    <h2 class="h3" style="font-size:22px">{S["q_success"]}</h2>
    <p class="b2 muted" style="line-height:22px;max-width:420px">{S["q_success_d"]}</p>
    <span class="chip review" style="margin-top:4px">{ic("clock", 14)}{S["q_chip_sent"]}</span>
  </div>
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:14px">
    <p class="sub1">{S["g_lo"]}</p>
    <p class="cap">{S["course"]} {S["sep"]} {S["t71"]}</p>
    <div class="divider"></div>
    <div class="qkv"><span class="k">{S["q_instr"]}</span><span class="b2" style="line-height:20px">{S["q_instr_body"]}</span></div>
    <div style="display:flex;gap:32px">
      <div class="qkv"><span class="k">{S["q_sub_time"]}</span><span class="v">{S["q_sub_time_v"]}</span></div>
      <div class="qkv"><span class="k">{S["q_correct"]}</span><span class="v" style="color:#395ad2">{sum(Q_AI)}/10 <span class="cap">({S["q_ai_lbl"]})</span></span></div>
    </div>
  </div>
  <div style="display:flex;gap:12px;justify-content:flex-end">
    <a class="btn neutral" href="{fn("Main", L)}">{S["q_back_class"]}</a>
    <a class="btn primary" href="{fn("Q-Review", L)}">{ic("eye", 18, "#fff")}{S["q_view_details"]}</a>
  </div>
  <div style="height:8px"></div>
</div></div>
<a class="demo" style="right:200px" href="{fn("Q-Resub1", L)}"><span class="tag">DEMO</span>{S["q_demo_resub"]} {ic("right", 16, "#fff", 2.4)}</a>
<a class="demo" href="{fn("Q-Review", L)}"><span class="tag">DEMO</span>{S["q_chip_ret"]} {ic("right", 16, "#fff", 2.4)}</a>'''
    return page(S, S["q_titles"]["done"], body)

def q_review(S, L):
    """SubmissionReview (source): title with the Submitted badge, class, Submitted Date, Instructions, the carousel, Question
    Breakdown with the Teacher reviewed badge and Score, Teacher Feedback, the read-only scores. Drawn AFTER the return:
    the teacher's △ on Q5 (G7) turned the AI's 8/10 into 9/10; the rows the teacher changed say so."""
    rows = q_breakdown_rows(S, Q_TEACHER, changed=Q_AI)
    body = header(S, "Q-Review", S["q_review"], crumb=f'{S["g_lo"]}', back_href=fn("Main", L),
                  right_extra=f'<span class="chip done" style="height:28px">{ic("check", 14)}{S["q_chip_ret"]}</span>') + f'''
<div class="body"><div class="col" style="width:880px">
  <div class="qbanner ok">{ic("check", 18, "currentColor", 2.6)}<span>{S["q_teacher_reviewed"]} {S["q_ret_date_v"]}</span></div>
  <div style="display:flex;gap:16px;align-items:flex-start">
    <div style="flex:0 0 400px;display:flex;flex-direction:column;gap:16px">
      <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:8px">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1">{S["g_lo"]}</p><span class="chip done">{S["q_submitted"]}</span></div>
        <p class="cap">{S["course"]} {S["sep"]} {S["t71"]}</p>
        <p class="cap">{S["q_sub_date"]} {S["q_sub_date_v"]}</p>
        <div class="divider"></div>
        <p class="cap" style="font-weight:700">{S["q_sub_details"]}</p>
        <p class="b2">{S["q_n_questions"].format(n=len(S["g_questions"]))} {S["sep"]} {S["q_total_colon"]} <b>{sum(Q_TEACHER)}/10</b></p>
      </div>
      {q_summary(S, L, returned=True)}
      <div class="card" style="padding:16px">{q_carousel(S, 368, 380, del_btn=False, marks=Q_TEACHER)}</div>
    </div>
    <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:16px">
      <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><p class="sub1">{S["q_breakdown"]}</p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
        {q_total_badge(S, total=sum(Q_TEACHER))}
        <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
      </div>
    </div>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    logic = """state = { i: 0 };
  renderVals() { const st = this.state; return { idx: String(st.i + 1), isFirst: st.i === 0, isLast: st.i === 1, prev: () => this.setState({ i: 0 }), next: () => this.setState({ i: 1 }) }; }"""
    return page(S, S["q_titles"]["review"], body, logic=logic)

# ---------- mobile (375 x 812) ----------
def mq_detail(S, L):
    body = mheader(S, "MQ-Detail", S["g_lo"], back_href=fn("M-Main", L)) + f'''
<div class="mbody">
  <div class="mcard">
    <div style="display:flex;flex-direction:column;gap:6px">
      <h2 class="mh">{S["g_lo"]}</h2>
      <p class="cap">{S["course"]} {S["sep"]} {S["t71"]}</p>
      <span class="chip wait" style="align-self:flex-start">{S["q_chip_todo"]}</span>
    </div>
    <div class="divider"></div>
    <p class="sub1" style="font-size:14px">{S["q_instr"]}</p>
    <p class="b2" style="line-height:22px">{S["q_instr_body"]}</p>
    <div class="divider"></div>
    <p class="sub1" style="font-size:14px">{S["q_sub_details"]}</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <span class="chip neutral">{ic("filetext", 14)}{S["q_n_questions"].format(n=len(S["g_questions"]))}</span>
      <span class="chip neutral">{ic("check", 14)}{S["q_points"].format(p=10)}</span>
    </div>
  </div>
  <div class="mcard">
    <div class="vsteps">{"".join(f'<div class="vstep{" cur" if i == 0 else ""}"><span class="line"></span><span class="dot">{i+1}</span><span class="tt"><b>{l}</b><span>{s}</span></span></div>' for i, (l, s) in enumerate(S["q_flow"]))}</div>
  </div>
  <a class="mbtn primary" href="{fn("MQ-Submit", L)}">{ic("camera", 18, "#fff")}{S["q_submit_work"]}</a>
</div>'''
    return mpage(S, "MQ-Detail", S["q_mtitles"]["detail"], body)

def mq_submit(S, L):
    body = mheader(S, "MQ-Submit", S["q_submit_work"], back_href=fn("MQ-Detail", L)) + f'''
<div class="mbody">
  <div class="mcard">
    <p class="sub1" style="font-size:14px">{S["q_take_or_upload"]}</p>
    <p class="cap">{S["q_capture_clear"]}</p>
    <div style="display:flex;gap:10px">
      <a class="qopt pri" href="{fn("MQ-Preview", L)}">{ic("camera", 28)}{S["q_take_photo"]}</a>
      <a class="qopt" href="{fn("MQ-Preview", L)}">{ic("upload", 28)}{S["q_upload"]}</a>
    </div>
    <p class="cap">{S["q_supported"]}</p>
  </div>
  {q_tips(S)}
</div>
<div class="demo" style="right:12px;bottom:14px;gap:6px;padding:6px 6px 6px 10px"><span class="tag">DEMO</span><button class="btn" style="height:24px;padding:0 8px;background:rgba(255,255,255,.14);color:#fff;font-size:11px" onClick="{{{{demoWrong}}}}">{S["q_err_wrong"]}</button><button class="btn" style="height:24px;padding:0 8px;background:rgba(255,255,255,.14);color:#fff;font-size:11px" onClick="{{{{demoUnclear}}}}">{S["q_err_unclear"]}</button></div>
{q_error_modal(S)}'''
    logic = """state = { err: "" };
  renderVals() { const s = this.state; return { hasErr: s.err !== "", noErr: s.err === "", errWrong: s.err === "wrong", errUnclear: s.err === "unclear",
    demoWrong: () => this.setState({ err: "wrong" }), demoUnclear: () => this.setState({ err: "unclear" }), closeErr: () => this.setState({ err: "" }) }; }"""
    return mpage(S, "MQ-Submit", S["q_mtitles"]["submit"], body, logic=logic)

def mq_preview(S, L):
    body = mheader(S, "MQ-Preview", S["q_submit_work"], back_href=fn("MQ-Submit", L)) + f'''
<div class="mbody" style="padding-bottom:120px">
  <sc-if value="{{{{ready}}}}" hint-placeholder-val="{{{{true}}}}">
  <div class="mcard" style="gap:10px">
    {q_carousel(S, 311, 340)}
    <div class="pstrip">
      <button class="pth {{{{on0}}}}" onClick="{{{{go0}}}}"><span class="no">1</span>{paper_inline(56, 74, False)}</button>
      <button class="pth {{{{on1}}}}" onClick="{{{{go1}}}}"><span class="no">2</span>{paper_inline(56, 74, False)}</button>
      <a class="pth add" href="{fn("MQ-Submit", L)}" aria-label="{S["q_add_more"]}">{ic("plus", 24)}</a>
    </div>
    <p class="b2" style="text-align:center"><b>{S["q_pages_up"].format(n=2, m=5)}</b></p>
  </div>
  {q_tips(S)}
  </sc-if>
  <sc-if value="{{{{busy}}}}" hint-placeholder-val="{{{{false}}}}">
  <div class="mcard" style="align-items:center;text-align:center;gap:10px;padding:40px 16px">
    <span style="width:72px;height:72px;border-radius:16px;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2">{ic("sparkle", 32, "#395ad2", 1.8)}</span>
    <h2 class="mh">{S["q_analyzing"]}</h2>
    <p class="cap" style="line-height:18px">{S["q_checking"]}</p>
    <div style="width:100%;display:flex;flex-direction:column;gap:8px;margin-top:12px">
      <div style="display:flex;justify-content:space-between" class="cap"><span>{S["q_progress"]}</span><b>{{{{pct}}}}%</b></div>
      <div class="qprog"><i style="width:{{{{pw}}}}"></i></div>
    </div>
  </div>
  </sc-if>
  <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{false}}}}">
  <div class="mcard" style="align-items:center;text-align:center;gap:10px;padding:40px 16px">
    <span style="width:72px;height:72px;border-radius:16px;background:#e6f5ee;display:flex;align-items:center;justify-content:center;color:#1f7a4d">{ic("check", 32, "#1f7a4d", 2.6)}</span>
    <h2 class="mh">{S["q_analyzed"]}</h2>
  </div>
  </sc-if>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20;display:flex;flex-direction:column;gap:8px">
  <sc-if value="{{{{ready}}}}" hint-placeholder-val="{{{{true}}}}"><a class="mbtn neutral" href="{fn("MQ-Submit", L)}">{ic("plus", 18)}{S["q_add_more"]}</a>
  <button class="mbtn primary" onClick="{{{{analyze}}}}">{ic("sparkle", 18, "#fff")}{S["q_confirm_analyze"]}</button></sc-if>
  <sc-if value="{{{{busy}}}}" hint-placeholder-val="{{{{false}}}}"><span class="mbtn dis">{S["q_analyzing"]}</span></sc-if>
  <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{false}}}}"><a class="mbtn primary" href="{fn("MQ-Result", L)}">{S["q_see_results"]}{ic("right", 18, "#fff", 2.4)}</a></sc-if>
</div>
<a class="demo" style="right:12px;bottom:150px;padding:8px 10px 8px 12px" href="{fn("MQ-Result", L)}" aria-label="{S["q_results"]}"><span class="tag">DEMO</span>{ic("right", 16, "#fff", 2.4)}</a>'''
    return mpage(S, "MQ-Preview", S["q_mtitles"]["preview"], body, logic=Q_PREVIEW_LOGIC)

def mq_result(S, L):
    rows = q_breakdown_rows(S, Q_AI, mobile=True)
    body = mheader(S, "MQ-Result", S["q_results"], back_href=fn("MQ-Preview", L)) + f'''
<div class="mbody" style="padding-bottom:110px">
  <div class="qbanner ai" style="font-size:13px">{ic("sparkle", 18)}<span>{S["q_ai_marked"]}</span></div>
  {q_summary(S, L, mobile=True)}
  <div class="mcard" style="padding:12px">{q_carousel(S, 319, 300, del_btn=False, marks=Q_AI)}</div>
  <div class="mcard" style="gap:10px">
    <div><p class="sub1" style="font-size:14px">{S["q_breakdown"]}</p><p class="cap">{S["q_ai_scores"]}</p></div>
    {q_total_badge(S, total=sum(Q_AI))}
    <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
  </div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">
  <a class="mbtn primary" href="{fn("MQ-Done", L)}">{ic("upload", 18, "#fff")}{S["q_submit_teacher"]}</a>
</div>'''
    return mpage(S, "MQ-Result", S["q_mtitles"]["result"], body, logic=Q_CAR_LOGIC)

def mq_done(S, L):
    body = mheader(S, "MQ-Done", S["g_lo"], back_href=fn("M-Main", L)) + f'''
<div class="mbody">
  <div class="mcard" style="align-items:center;text-align:center;gap:8px;padding:28px 16px">
    <span class="qcheck" style="width:64px;height:64px">{ic("check", 32, "#fff", 3)}</span>
    <h2 class="mh">{S["q_success"]}</h2>
    <p class="cap" style="line-height:18px">{S["q_success_d"]}</p>
    <span class="chip review">{ic("clock", 14)}{S["q_chip_sent"]}</span>
  </div>
  <div class="mcard" style="gap:10px">
    <p class="sub1" style="font-size:14px">{S["g_lo"]}</p>
    <p class="cap">{S["course"]} {S["sep"]} {S["t71"]}</p>
    <div class="divider"></div>
    <div class="qkv"><span class="k">{S["q_instr"]}</span><span class="b2" style="line-height:20px">{S["q_instr_body"]}</span></div>
    <div style="display:flex;gap:24px">
      <div class="qkv"><span class="k">{S["q_sub_time"]}</span><span class="v">{S["q_sub_time_v"]}</span></div>
      <div class="qkv"><span class="k">{S["q_correct"]}</span><span class="v" style="color:#395ad2">{sum(Q_AI)}/10 <span class="cap">({S["q_ai_lbl"]})</span></span></div>
    </div>
  </div>
  <a class="mbtn primary" href="{fn("MQ-Review", L)}">{ic("eye", 18, "#fff")}{S["q_view_details"]}</a>
  <a class="mbtn neutral" href="{fn("M-Main", L)}">{S["q_back_class"]}</a>
  <div style="height:24px"></div>
</div>
<a class="demo" style="right:12px;bottom:60px;padding:8px 10px 8px 12px" href="{fn("MQ-Resub1", L)}" aria-label="{S["q_demo_resub"]}"><span class="tag">DEMO</span>{ic("refresh", 16, "#fff", 2.4)}</a>
<a class="demo" style="right:12px;bottom:14px;padding:8px 10px 8px 12px" href="{fn("MQ-Review", L)}" aria-label="{S["q_chip_ret"]}"><span class="tag">DEMO</span>{ic("right", 16, "#fff", 2.4)}</a>'''
    return mpage(S, "MQ-Done", S["q_mtitles"]["done"], body)

def mq_review(S, L):
    rows = q_breakdown_rows(S, Q_TEACHER, changed=Q_AI, mobile=True)
    body = mheader(S, "MQ-Review", S["q_review"], back_href=fn("M-Main", L)) + f'''
<div class="mbody">
  <div class="qbanner ok" style="font-size:13px">{ic("check", 18, "currentColor", 2.6)}<span>{S["q_teacher_reviewed"]} {S["q_ret_date_v"]}</span></div>
  <div class="mcard" style="gap:6px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1" style="font-size:14px">{S["g_lo"]}</p><span class="chip done">{S["q_submitted"]}</span></div>
    <p class="cap">{S["course"]} {S["sep"]} {S["t71"]}</p>
    <p class="cap">{S["q_sub_date"]} {S["q_sub_date_v"]}</p>
    <p class="b2">{S["q_n_questions"].format(n=len(S["g_questions"]))} {S["sep"]} {S["q_total_colon"]} <b>{sum(Q_TEACHER)}/10</b></p>
  </div>
  {q_summary(S, L, returned=True, mobile=True)}
  <div class="mcard" style="padding:12px">{q_carousel(S, 319, 300, del_btn=False, marks=Q_TEACHER)}</div>
  <div class="mcard" style="gap:10px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1" style="font-size:14px">{S["q_breakdown"]}</p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
    {q_total_badge(S, total=sum(Q_TEACHER))}
    <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
  </div>
  <div style="height:24px"></div>
</div>'''
    logic = """state = { i: 0 };
  renderVals() { const st = this.state; return { idx: String(st.i + 1), isFirst: st.i === 0, isLast: st.i === 1, prev: () => this.setState({ i: 0 }), next: () => this.setState({ i: 1 }) }; }"""
    return mpage(S, "MQ-Review", S["q_mtitles"]["review"], body, logic=logic)

QSCREENS_W = ["Q-Detail", "Q-Submit", "Q-Preview", "Q-Result", "Q-Done", "Q-Review"]
QSCREENS_M = ["MQ-Detail", "MQ-Submit", "MQ-Preview", "MQ-Result", "MQ-Done", "MQ-Review"]
QSCREENS_ALL = QSCREENS_W + QSCREENS_M
QBUILDERS = {"Q-Detail": q_detail, "Q-Submit": q_submit, "Q-Preview": q_preview, "Q-Result": q_result, "Q-Done": q_done, "Q-Review": q_review,
             "MQ-Detail": mq_detail, "MQ-Submit": mq_submit, "MQ-Preview": mq_preview, "MQ-Result": mq_result, "MQ-Done": mq_done, "MQ-Review": mq_review}
TO_MOBILE.update({w: m for w, m in zip(QSCREENS_W, QSCREENS_M)})
TO_PC.update({m: w for w, m in zip(QSCREENS_W, QSCREENS_M)})

# =====================================================================================
# GRADING OPERATIONS for the paper LO — from the Kindai Correspondence proposal deck (S27, slides
# 10, 13, 15, 23, 27–30): confidence-based triage on the submission list (G6), evidence highlighting
# on the marking review (G7), a side-by-side view per question (G8), and the student's feedback
# display with Ask AI (Q4 / Q6 and a chat board). Confidence, thresholds and evidence highlighting are
# "in development" on the deck's p.42; drawn here as the control and the rule, not as measured values.
# =====================================================================================
TG_JA = dict(
    tg_pass="合格見込み", tg_review="要確認", tg_fail="不合格見込み", tg_verdict="AI判定", tg_reason="根拠", tg_conf="信頼度",
    tg_box_pass_sub="抜き取り確認 {n}件を含む", tg_box_review_sub="判断が必要", tg_box_fail_sub="理由とコメントの下書きあり",
    tg_bulk="合格見込みを一括確認 ({n})", tg_spot="抜き取り確認を開く ({n})", tg_spot_chip="抜き取り", tg_spot_hint="抜き取りは無作為に選ばれ、一括確認から除かれます。",
    tg_thr="しきい値", tg_thr_zero="ゼロミス", tg_thr_care="慎重", tg_thr_std="標準", tg_thr_hint="コースごとの設定（コース管理）。ここでは動作確認用に切り替えられます。",
    tg_sort="要判断順", tg_all="すべて", tg_showing="{n}件を表示 ・ 要判断順 ・ 抜き取りは無作為", tg_toast="{n}件を確認済にしました。抜き取り {s}件は未確認のままです。",
    tg_falsepass="抜き取りで見つかった誤合格：0件（上限 2件）", tg_compare="設問ごとに比較", tg_pass_line="合格点 6点",
    tg_reasons={"KU-2041": "全問読み取り良好 ・ 解答キーと一致", "KU-2042": "問2(2)・問4(2) 解答キーと不一致 ・ 読み取り良好", "KU-2043": "問2(1) 手書きが不鮮明 ・ モデル間で判定が分かれた",
                "KU-2044": "全問一致", "KU-2045": "合格点未満（4/10）・ 問1・問3 解答キーと不一致", "KU-2046": "問5 類似解答 2件（渡辺）", "KU-2047": "問5 類似解答 2件（伊藤）・ 問2(2) 読み取り不確か"},
    # evidence (G7)
    tg_mode_scan="スキャン", tg_mode_tr="読み取りテキスト", tg_ev_ok="解答キーと一致", tg_ev_rv="要確認", tg_ev_ng="不足・不一致", tg_ev_key="正答", tg_ev_rub="採点基準",
    tg_ai_note="AIメモ", tg_chatlog="AIとの対話 {n}件", tg_compare_q="並べて比較",
    tg_notes={"KU-2043": "問2(1) はモデル間で判定が分かれました。手書きが「正」か「負」か不鮮明です。ご判断ください。",
              "KU-2046": "問5 の解答は 渡辺 さんの解答と類似しています（2件）。「設問ごとに比較」で並べて確認できます。",
              "KU-2047": "問5 の解答は 伊藤 さんの解答と類似しています（2件）。「設問ごとに比較」で並べて確認できます。"},
    tg_tr={"KU-2041": {6: ("相関≠因果", "rv")}, "KU-2042": {2: ("正", "ng"), 5: ("強い", "ng")},
           "KU-2043": {1: ("負（不鮮明）", "rv"), 3: ("外れ値", "rv"), 6: ("因果あり", "ng")}, "KU-2044": {},
           "KU-2045": {0: ("0.28", "ng"), 3: ("なし", "ng"), 5: ("強い", "ng"), 6: ("相関≠因果", "rv"), 7: ("有意でない", "ng")},
           "KU-2046": {3: ("外れ値", "rv"), 4: ("0.53", "ng"), 7: ("n=30", "ng")}, "KU-2047": {1: ("負", "ng"), 2: ("正", "ng"), 6: ("相関≠因果", "rv")}},
    # side by side (G8)
    tg_cmp_title="設問ごとに比較", tg_cmp_sub="同じ設問の解答を並べて見る — 同じ内容には同じ判定を。", tg_cmp_q="設問", tg_similar="類似", tg_cmp_read="読み取り",
    tg_cmp_cols=["✕ 不一致", "△ 要確認", "○ 一致"], tg_cmp_hint="判定を変えると、その生徒の添削画面に反映されます。",
    tg_titles={"cmp": "添削 — 設問ごとに比較"},
    # student feedback display + Ask AI
    q_sum_head="もう一歩", q_sum_sub="8問中7問正解 ・ 8/10点", q_sum_head_ret="よくできました", q_sum_sub_ret="8問中7問正解 ・ 9/10点（先生が確認済み）",
    q_strengths="強み", q_improve="改善点", q_fix="提案する修正", q_ask="AIに質問する", q_ask_short="質問する",
    q_strengths_body="相関係数の計算と符号の解釈、散布図の読み取り、有意性の判断は正確です。",
    q_improve_body="問5：「相関≠因果」は書けていますが、採点基準が求める第三の変数への言及がありません。",
    q_fix_old="相関≠因果", q_fix_new="相関≠因果（例：気温という第三の変数が両方に影響している可能性）",
    q_chat_title="AIに質問する", q_chat_sub="フィードバックについての質問", q_chat_ctx="質問中の設問", q_chat_note="この対話は先生も見ることができます。",
    q_chat_ph="質問を入力…", q_chat_send="送信", q_chat_src="教科書 第7回 §3 擬似相関",
    q_chat_u1="なぜ第三の変数への言及が必要なの？",
    q_chat_a1="2つの変数の相関が、どちらにも影響する別の変数（第三の変数）から生まれることがあるからです。たとえばアイスの売上と水難事故は相関しますが、原因は気温です。第7回の教科書 §3 では、これを「擬似相関」として説明しています。",
    q_chat_a1b="自分の言葉で、一文にまとめてみてください。",
    q_chat_chips=["例をもう一つ見せて", "擬似相関とは？", "相関係数はいくつ以上で「強い」？"],
    q_chat_u2="例をもう一つ見せて", q_chat_a2="都道府県別の「コンビニ数」と「交通事故件数」も相関します。どちらも人口という第三の変数に影響されています。あなたの解答の県別データでは、何が第三の変数になりそうですか？",
    q_chat_generic="教科書 第7回 §3 に、この点の説明があります。まず該当箇所を読み、自分の言葉でまとめてみてください。",
    q_chat_titles={"pc": "紙提出物 — AIに質問する", "m": "モバイル — AIに質問する"},
)
TG_EN = dict(
    tg_pass="Likely pass", tg_review="Needs review", tg_fail="Likely fail", tg_verdict="AI verdict", tg_reason="Reason", tg_conf="Confidence",
    tg_box_pass_sub="incl. {n} spot check", tg_box_review_sub="Judgment needed", tg_box_fail_sub="Reasons and comments drafted",
    tg_bulk="Confirm likely passes ({n})", tg_spot="Open {n} spot check", tg_spot_chip="Spot check", tg_spot_hint="Spot checks are chosen at random and held out of the bulk action.",
    tg_thr="Threshold", tg_thr_zero="Zero misses", tg_thr_care="Cautious", tg_thr_std="Standard", tg_thr_hint="A per-course setting (Course Management). Switchable here to see the effect.",
    tg_sort="Needs judgment first", tg_all="All", tg_showing="Showing {n} · needs judgment first · spot checks are chosen at random", tg_toast="{n} confirmed. {s} spot check stays Not Confirmed.",
    tg_falsepass="False passes found by spot checks: 0 (limit 2)", tg_compare="Compare by question", tg_pass_line="Pass mark 6",
    tg_reasons={"KU-2041": "All answers read cleanly · match the key", "KU-2042": "Q2(2), Q4(2) differ from the key · read cleanly", "KU-2043": "Q2(1) handwriting unclear · models split",
                "KU-2044": "All match", "KU-2045": "Below pass mark (4/10) · Q1, Q3 differ from the key", "KU-2046": "Q5: 2 similar answers (Watanabe)", "KU-2047": "Q5: 2 similar answers (Ito) · Q2(2) uncertain read"},
    tg_mode_scan="Scan", tg_mode_tr="Transcript", tg_ev_ok="Matches key", tg_ev_rv="Needs review", tg_ev_ng="Missing / differs", tg_ev_key="Key", tg_ev_rub="Rubric",
    tg_ai_note="AI note", tg_chatlog="AI dialogue · {n}", tg_compare_q="Side by side",
    tg_notes={"KU-2043": "The models split on Q2(1): the handwriting could read 正 or 負. Please decide.",
              "KU-2046": "The Q5 answer is similar to Watanabe's (2 found). Compare by question shows them side by side.",
              "KU-2047": "The Q5 answer is similar to Ito's (2 found). Compare by question shows them side by side."},
    tg_tr={"KU-2041": {6: ("相関≠因果", "rv")}, "KU-2042": {2: ("正", "ng"), 5: ("強い", "ng")},
           "KU-2043": {1: ("負 (unclear)", "rv"), 3: ("外れ値", "rv"), 6: ("因果あり", "ng")}, "KU-2044": {},
           "KU-2045": {0: ("0.28", "ng"), 3: ("なし", "ng"), 5: ("強い", "ng"), 6: ("相関≠因果", "rv"), 7: ("有意でない", "ng")},
           "KU-2046": {3: ("外れ値", "rv"), 4: ("0.53", "ng"), 7: ("n=30", "ng")}, "KU-2047": {1: ("負", "ng"), 2: ("正", "ng"), 6: ("相関≠因果", "rv")}},
    tg_cmp_title="Compare by question", tg_cmp_sub="Every answer to one question side by side — equal content gets an equal verdict.", tg_cmp_q="Question", tg_similar="Similar", tg_cmp_read="Read as",
    tg_cmp_cols=["✕ Differs", "△ Needs review", "○ Matches"], tg_cmp_hint="Changing a mark here updates that student's marking review.",
    tg_titles={"cmp": "Marking — compare by question"},
    q_sum_head="Almost there", q_sum_sub="7 of 8 correct · 8/10", q_sum_head_ret="Well done", q_sum_sub_ret="7 of 8 correct · 9/10 (teacher reviewed)",
    q_strengths="Strengths", q_improve="To improve", q_fix="Suggested fix", q_ask="Ask AI", q_ask_short="Ask",
    q_strengths_body="Computing r and reading its sign, reading the scatter plot, and judging significance are all accurate.",
    q_improve_body="Q5: \"correlation ≠ causation\" is there, but the marking guide also asks you to name a third variable.",
    q_fix_old="correlation ≠ causation", q_fix_new="correlation ≠ causation (e.g. temperature, a third variable, may drive both)",
    q_chat_title="Ask AI", q_chat_sub="A question about your feedback", q_chat_ctx="Question being discussed", q_chat_note="Your teacher can see this dialogue.",
    q_chat_ph="Type a question…", q_chat_send="Send", q_chat_src="Textbook, Session 7 §3 Spurious correlation",
    q_chat_u1="Why do I need to mention a third variable?",
    q_chat_a1="Because a correlation between two variables can come from a third variable that drives both. Ice-cream sales and drownings correlate, but the cause is temperature. Session 7 §3 of the textbook calls this a spurious correlation.",
    q_chat_a1b="Try summarising it in one sentence in your own words.",
    q_chat_chips=["Show me another example", "What is a spurious correlation?", "How large is a \"strong\" r?"],
    q_chat_u2="Show me another example", q_chat_a2="Convenience stores and traffic accidents per prefecture also correlate — both follow population, the third variable. In the prefectural data you analysed, what could the third variable be?",
    q_chat_generic="Session 7 §3 of the textbook covers this point. Read that section first, then summarise it in your own words.",
    q_chat_titles={"pc": "Paper Submission — Ask AI", "m": "Mobile — Ask AI"},
)
JA.update(TG_JA); EN.update(TG_EN)

# confidence and the spot-check flag per submission (the deck's p.27 columns); the verdict follows the threshold at run time
TG_CONF = {"KU-2041": 0.96, "KU-2042": 0.91, "KU-2043": 0.58, "KU-2044": 0.97, "KU-2045": 0.86, "KU-2046": 0.63, "KU-2047": 0.71}
TG_SPOT = {"KU-2042"}
TG_PASS_MARK = 6
TG_THR = {"zero": 1.01, "care": 0.92, "std": 0.85}
TG_HAND = ["0.82", "正", "負", "外れ値", "0.35", "弱い", "相関≠因果", "有意"]
TG_RUB_OF = [0, 0, 1, 1, 2, 2, 3, 3]   # question → rubric row on G2

def tg_verdict(user, tot, thr="std"):
    c = TG_CONF[user]; t = TG_THR[thr]
    return "pass" if (c >= t and tot >= TG_PASS_MARK) else ("fail" if (c >= t and tot < TG_PASS_MARK) else "review")

def tg_chip(S, v, extra=""):
    cls = {"pass": "st-success", "review": "type", "fail": "st-error"}[v]
    return f'<span class="tchip {cls}"{extra}>{S["tg_" + v]}</span>'

def tg_bar(c):
    tone = "#4CAF50" if c >= 0.85 else ("#2196F3" if c >= 0.6 else "#1A237E")
    return f'<span class="conf"><span class="bar"><i style="width:{int(c * 100)}%;background:{tone}"></i></span><span class="num">{c:.2f}</span></span>'

def tg_transcript(S, user, ai):
    """One student's transcript: the AI's reading of each answer box, coloured against the key (ok / rv / ng),
    the key and the rubric beside it, the reason line."""
    rows = ""
    ov = S["tg_tr"].get(user, {})
    for k, (idx, ans, mx, tag) in enumerate(S["g_questions"]):
        if k in ov:
            text, cls = ov[k]
        else:
            text = TG_HAND[k]; cls = "ok" if ai[k] >= mx else ("rv" if ai[k] > 0 else "ng")
        why = S["q_qfb"][k] if cls == "ok" else S["q_qfb_ng"][k]
        rub = S["g_rubrics"][TG_RUB_OF[k]][0]
        rows += f'''<div class="evrow"><b>{idx}</b><div style="flex:1;min-width:0"><span class="ev {cls}">{text}</span><span class="cell-muted" style="display:block;font-size:12px;margin-top:4px">{why}</span></div>
          <div class="evside"><span>{S["tg_ev_key"]}: <b>{ans or "—"}</b></span><span>{S["tg_ev_rub"]}: {rub}</span></div></div>'''
    note = S["tg_notes"].get(user)
    note_html = f'<div class="ainote"><b>{S["tg_ai_note"]}</b>{note}</div>' if note else ""
    return f'''<div class="evwrap">
      <div class="evlegend"><span class="ev ok">{S["tg_ev_ok"]}</span><span class="ev rv">{S["tg_ev_rv"]}</span><span class="ev ng">{S["tg_ev_ng"]}</span></div>
      {rows}{note_html}</div>'''


# ---------- G6 · the submission list with triage ----------
G_OV_LOGIC2 = """state = { apv: false, role: "t", thr: "std", seg: "all", st: %s, toast: 0 };
  renderVals() {
    const st = this.state, T = { zero: 1.01, care: 0.92, std: 0.85 }[st.thr], conf = %s, tot = %s, spot = %s, users = %s;
    const v = users.map((u, j) => (conf[j] >= T && tot[j] >= 6) ? "pass" : ((conf[j] >= T && tot[j] < 6) ? "fail" : "review"));
    const nPass = v.filter(x => x === "pass").length, nRev = v.filter(x => x === "review").length, nFail = v.filter(x => x === "fail").length;
    const nSpot = users.filter((u, j) => v[j] === "pass" && spot.includes(u)).length;
    const bulk = users.map((u, j) => j).filter(j => v[j] === "pass" && !spot.includes(users[j]) && st.st[j] === "nc");
    const out = { ap: st.apv ? "on" : "", apOn: st.apv, apOff: !st.apv, toggleAp: () => this.setState({ apv: !st.apv }),
      isT: st.role === "t", isA: st.role === "a", tCls: st.role === "t" ? "on" : "", aCls: st.role === "a" ? "on" : "",
      setT: () => this.setState({ role: "t" }), setA: () => this.setState({ role: "a" }),
      nPass: String(nPass), nRev: String(nRev), nFail: String(nFail), nSpot: String(nSpot), nBulk: String(bulk.length), canBulk: bulk.length > 0, noBulk: bulk.length === 0,
      segAll: st.seg === "all" ? "on" : "", segPass: st.seg === "pass" ? "on" : "", segRev: st.seg === "review" ? "on" : "", segFail: st.seg === "fail" ? "on" : "",
      pickAll: () => this.setState({ seg: "all" }), pickPass: () => this.setState({ seg: st.seg === "pass" ? "all" : "pass" }), pickRev: () => this.setState({ seg: st.seg === "review" ? "all" : "review" }), pickFail: () => this.setState({ seg: st.seg === "fail" ? "all" : "fail" }),
      thrZero: st.thr === "zero" ? "on" : "", thrCare: st.thr === "care" ? "on" : "", thrStd: st.thr === "std" ? "on" : "",
      setZero: () => this.setState({ thr: "zero" }), setCare: () => this.setState({ thr: "care" }), setStd: () => this.setState({ thr: "std" }),
      bulkOk: () => { const s = st.st.slice(); bulk.forEach(j => { s[j] = "c"; }); this.setState({ st: s, toast: bulk.length }); }, toastN: String(st.toast), toastS: String(nSpot), hasToast: st.toast > 0, closeToast: () => this.setState({ toast: 0 }),
      nShown: String(v.filter(x => st.seg === "all" || x === st.seg).length) };
    users.forEach((u, j) => { out["v" + j] = v[j]; out["vc" + j] = { pass: "st-success", review: "type", fail: "st-error" }[v[j]]; out["vl" + j] = { pass: "%s", review: "%s", fail: "%s" }[v[j]];
      out["hid" + j] = (st.seg === "all" || v[j] === st.seg) ? "" : "hide"; out["ord" + j] = String(({ review: 0, fail: 1, pass: 2 }[v[j]]) * 10 + Math.round(conf[j] * 9));
      out["stNc" + j] = st.st[j] === "nc"; out["stC" + j] = st.st[j] === "c"; });
    return out;
  }"""

def g_overview2(S, L):
    """The paper LO's submission list with confidence-based triage (deck p.27): the three boxes 要確認 / 不合格見込み /
    合格見込み with counts (click to filter), the threshold preset (zero misses / cautious / standard — the per-course
    setting, switchable here to see rows re-bucket), 合格見込みを一括確認 with the spot checks held out, and per row the
    AI verdict, the reason, the confidence bar, then the existing status, total and per-question scores. Rows are
    ordered needs-judgment first. The approval-workflow and Teacher / Admin switches stay."""
    qs = S["g_questions"]; maxes = [m for _, _, m, _ in qs]; total_max = sum(maxes)
    heads = "".join(f'<th style="text-align:center;padding:10px 6px"><b style="font-weight:500">{idx}</b><span class="cell-muted" style="display:block;font-size:11px">{S["g_max"]}: {m}</span></th>' for idx, _, m, _ in qs)
    stu = S["g_students"]; n = len(stu); col_sum = [0] * len(qs)
    users = [u for _, u, _, _ in stu]; tots = [sum(sc) for _, _, _, sc in stu]
    order = sorted(range(n), key=lambda j: ({"review": 0, "fail": 1, "pass": 2}[tg_verdict(users[j], tots[j])], TG_CONF[users[j]]))
    rows = ""
    for j in order:
        name, user, st, scores = stu[j]; tot = tots[j]; pct = int(tot / total_max * 100)
        for k, val in enumerate(scores): col_sum[k] += val
        spot = f'<span class="tchip wait" style="height:20px;font-size:11px;margin-left:6px" title="{S["tg_spot_hint"]}">{S["tg_spot_chip"]}</span>' if user in TG_SPOT else ""
        stchip = (f'<sc-if value="{{{{stNc{j}}}}}" hint-placeholder-val="{{{{{"true" if st == "nc" else "false"}}}}}"><span class="tchip st-default">{S["g_status"]["nc"]}</span></sc-if>'
                  f'<sc-if value="{{{{stC{j}}}}}" hint-placeholder-val="{{{{{"true" if st == "c" else "false"}}}}}"><span class="tchip st-success">{S["g_status"]["c"]}</span></sc-if>')
        rows += (f'<tr class="{{{{hid{j}}}}}"><td class="cb"><span class="cbx-td"></span></td><td><a class="cell-link" href="{tfn("G-Mark", L)}">{name}</a>{spot}<span class="cell-muted num" style="display:block;font-size:12px">{user}</span></td>'
                 f'<td><span class="tchip {{{{vc{j}}}}}">{{{{vl{j}}}}}</span><span class="trreason">{S["tg_reasons"][user]}</span></td><td>{tg_bar(TG_CONF[user])}</td><td>{stchip}</td>'
                 f'<td><b style="font-weight:500">{tot}</b><span class="cell-muted">/{total_max}</span> <span class="cell-muted" style="font-size:12px">{pct}%</span></td>' + "".join(g_mcell(val, maxes[k]) for k, val in enumerate(scores)) + '</tr>')
    avg = [s / n for s in col_sum]; avg_t = sum(avg)
    foot = (f'<tr><td class="cb"></td><td><b style="font-weight:500">{S["g_avg"]}</b><span class="cell-muted" style="display:block;font-size:12px">{S["g_subs_n"].format(n=n)}</span></td><td colspan="3"><span class="cell-muted" style="font-size:12px">{S["tg_pass_line"]}</span></td>'
            f'<td><b style="font-weight:500">{avg_t:.1f}</b><span class="cell-muted">/{total_max}</span> <span class="cell-muted" style="font-size:12px">{int(avg_t / total_max * 100)}%</span></td>' + "".join(f'<td class="gmc avg">{a:.1f}</td>' for a in avg) + '</tr>')
    kv = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in ((S["g_b_book"], S["t_book"]), (S["g_b_course"], S["t_course_name"]), (S["g_b_ext"], f'<span class="num">{S["g_ext"]}</span>'), (S["g_b_marker"], f'{S["g_marker_v"]}')))
    actions = f'''<sc-if value="{{{{apOff}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tbtn contained">{S["g_bulk_return"]}</span></sc-if>
        <sc-if value="{{{{apOn}}}}" hint-placeholder-val="{{{{false}}}}">
          <sc-if value="{{{{isT}}}}" hint-placeholder-val="{{{{true}}}}"><span class="tbtn contained">{S["g_bulk_finish"]}</span><span class="tbtn dis" title="{S["g_return_dis"]}">{S["g_bulk_return"]}</span></sc-if>
          <sc-if value="{{{{isA}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tbtn contained">{S["g_bulk_approve"]}</span></sc-if>
        </sc-if>'''
    boxes = f'''<div style="display:flex;gap:12px;align-items:stretch">
      <button class="trbox {{{{segRev}}}}" onClick="{{{{pickRev}}}}"><span class="lb">{S["tg_review"]}</span><b>{{{{nRev}}}}</b><span class="trsub">{S["tg_box_review_sub"]}</span></button>
      <button class="trbox fail {{{{segFail}}}}" onClick="{{{{pickFail}}}}"><span class="lb">{S["tg_fail"]}</span><b>{{{{nFail}}}}</b><span class="trsub">{S["tg_box_fail_sub"]}</span></button>
      <button class="trbox pass {{{{segPass}}}}" onClick="{{{{pickPass}}}}"><span class="lb">{S["tg_pass"]}</span><b>{{{{nPass}}}}</b><span class="trsub">{S["tg_box_pass_sub"].replace("{n}", "{{nSpot}}")}</span></button>
      <div style="display:flex;flex-direction:column;gap:8px;justify-content:center;flex:0 0 300px">
        <sc-if value="{{{{canBulk}}}}" hint-placeholder-val="{{{{true}}}}"><button class="tbtn contained" style="background:#43A047" onClick="{{{{bulkOk}}}}">{mi("checks", 18)}{S["tg_bulk"].replace("{n}", "{{nBulk}}")}</button></sc-if>
        <sc-if value="{{{{noBulk}}}}" hint-placeholder-val="{{{{false}}}}"><span class="tbtn dis">{mi("checks", 18)}{S["tg_bulk"].replace("{n}", "{{nBulk}}")}</span></sc-if>
        <a class="tbtn outlined" href="{tfn("G-Mark", L)}">{S["tg_spot"].replace("{n}", "{{nSpot}}")}</a>
      </div>
    </div>
    <sc-if value="{{{{hasToast}}}}" hint-placeholder-val="{{{{false}}}}"><div class="alert info" style="background:rgba(76,175,80,.12);color:#2E7D32;align-items:center">{mi("checkCircle", 20, "#2E7D32")}<span style="flex:1">{S["tg_toast"].replace("{n}", "{{toastN}}").replace("{s}", "{{toastS}}")}</span><button class="ticon sm" onClick="{{{{closeToast}}}}">{mi("close", 16)}</button></div></sc-if>'''
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {g_head(S, L, "G-Overview", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["t_sg_tabs"][1], tfn("G-LOs", L)), (S["g_lo"], None)], S["g_lo"],
           acts=f'<a class="tbtn outlined" href="{tfn("G-Detail", L)}">{mi("edit", 18)}{S["t_edit_in_bm"]}</a><a class="tbtn outlined" href="{tfn("G-Compare", L)}">{mi("dashboard", 18)}{S["tg_compare"]}</a><a class="tbtn contained" href="{tfn("G-Mark", L)}">{mi("edit", 18)}{S["g_start_mark"]}</a>')}
  <div class="tabs"><span class="tab on">{S["t_course_tabs"][0]}</span><span class="tab">{S["t_course_tabs"][1]}</span></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper"><div class="ph"><h3>{S["g_basic"]}</h3></div><div class="pb"><dl class="tkv" style="grid-template-columns:160px 1fr 160px 1fr;max-width:none">{kv}</dl></div></div>
    <div class="tpaper" style="overflow:hidden">
      <div class="ph" style="flex-wrap:wrap;gap:12px"><h3>{S["t_course_tabs"][1]}</h3>
        <span style="display:flex;align-items:center;gap:16px;flex-wrap:wrap">
          <span style="display:flex;align-items:center;gap:8px;font-size:13px;color:#616161" title="{S["tg_thr_hint"]}">{S["tg_thr"]}<span class="toggle-group"><button class="{{{{thrZero}}}}" onClick="{{{{setZero}}}}">{S["tg_thr_zero"]}</button><button class="{{{{thrCare}}}}" onClick="{{{{setCare}}}}">{S["tg_thr_care"]}</button><button class="{{{{thrStd}}}}" onClick="{{{{setStd}}}}">{S["tg_thr_std"]}</button></span></span>
          <button class="switch {{{{ap}}}}" onClick="{{{{toggleAp}}}}"><span class="track"></span><span>{S["g_apv_short"]}</span></button>
          <span class="toggle-group" title="{S["g_role_hint"]}"><button class="{{{{tCls}}}}" onClick="{{{{setT}}}}">{S["g_role_t"]}</button><button class="{{{{aCls}}}}" onClick="{{{{setA}}}}">{S["g_role_a"]}</button></span>
          {actions}
        </span></div>
      <div class="pb" style="display:flex;flex-direction:column;gap:12px;padding-bottom:12px">{boxes}</div>
      <div class="table-scroll"><table class="m tight"><thead><tr><th class="cb"><span class="cbx-th"></span></th><th>{S["g_ov_cols"][0]}</th><th>{S["tg_verdict"]} ・ {S["tg_reason"]}</th><th>{S["tg_conf"]}</th><th>{S["g_ov_cols"][1]}</th><th>{S["g_ov_cols"][2]}</th>{heads}</tr></thead>
        <tbody>{rows}{foot}</tbody></table></div>
      <div style="padding:10px 20px;border-top:1px solid #E0E0E0;display:flex;justify-content:space-between;font-size:12px;color:#757575"><span>{S["tg_showing"].replace("{n}", "{{nShown}}")}</span><span>{S["tg_falsepass"]}</span></div>
    </div>
  </div>
</div>
</div>'''
    logic = G_OV_LOGIC2 % (json.dumps([st for _, _, st, _ in stu]), json.dumps([TG_CONF[u] for u in users]), json.dumps(tots), json.dumps(sorted(TG_SPOT)), json.dumps(users),
                           S["tg_pass"], S["tg_review"], S["tg_fail"])
    return tpage(S, "G-Overview", S["g_titles"]["ov"], body, logic=logic)

GBUILDERS["G-Overview"] = g_overview2

# ---------- G8 · side by side, one question at a time ----------
def g_compare(S, L):
    """Every student's answer to one question in three columns — ✕ differs, △ needs review, ○ matches — each card
    with the handwritten box as read, the AI mark and confidence, a 類似 chip where two answers match each other, and
    the ○ △ ✕ buttons (deck p.26 'Side-by-side', slide 10 'Consistent side by side'). The key and the rubric for the
    question sit above the columns."""
    qs = S["g_questions"]
    tabs = "".join(f'<button class="{{{{q{k}}}}}" onClick="{{{{pick{k}}}}}">{idx}</button>' for k, (idx, _, _, _) in enumerate(qs))
    blocks = ""
    for k, (idx, ans, mx, tag) in enumerate(qs):
        cols = {"ng": [], "rv": [], "ok": []}
        for name, user, st, ai in S["g_students"]:
            ov = S["tg_tr"].get(user, {})
            if k in ov: text, cls = ov[k]
            else: text = TG_HAND[k]; cls = "ok" if ai[k] >= mx else ("rv" if ai[k] > 0 else "ng")
            sim = f'<span class="tchip wait" style="height:18px;font-size:10px">{S["tg_similar"]}</span>' if (k == 6 and user in ("KU-2046", "KU-2047")) else ""
            mark = "o" if ai[k] >= mx else "x"
            cols[cls].append(f'''<div class="cmpcard {cls}"><div class="who"><span><b style="font-weight:500">{name}</b> <span class="cell-muted num" style="font-size:11px">{user}</span></span>{sim}</div>
              <div class="box"><span>{text}</span><span class="ai {mark}">{"○" if mark == "o" else "✕"}</span></div>
              <div style="display:flex;justify-content:space-between;align-items:center">{tg_bar(TG_CONF[user])}<span style="display:flex;gap:4px"><button class="mkb o {"on" if ai[k] >= mx else ""}">○</button><button class="mkb t {"on" if 0 < ai[k] < mx else ""}">△</button><button class="mkb x {"on" if ai[k] <= 0 else ""}">✕</button></span></div></div>''')
        rub = S["g_rubrics"][TG_RUB_OF[k]]
        colhtml = "".join(f'<div class="cmpcol"><h4>{S["tg_cmp_cols"][i]}<span>{len(cols[key])}</span></h4>{"".join(cols[key]) or f"<span class=helper style=margin:0>—</span>"}</div>' for i, key in enumerate(("ng", "rv", "ok")))
        blocks += f'''<sc-if value="{{{{is{k}}}}}" hint-placeholder-val="{{{{{"true" if k == 6 else "false"}}}}}">
      <div class="alert info" style="align-items:center;gap:20px"><span><b style="font-weight:500">{S["tg_cmp_q"]} {idx}</b> ・ {S["tg_ev_key"]}: <b>{ans or "—"}</b> ・ {S["g_max"]} {mx}</span><span class="cell-muted">{S["tg_ev_rub"]}: {rub[0]} — {rub[1]}</span></div>
      <div class="cmp">{colhtml}</div></sc-if>'''
    body = tnav(S, "course") + f'''<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {g_head(S, L, "G-Compare", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["g_lo"], tfn("G-Overview", L)), (S["tg_cmp_title"], None)], S["tg_cmp_title"],
           acts=f'<a class="tbtn outlined" href="{tfn("G-Overview", L)}">{S["g_close"]}</a><a class="tbtn contained" href="{tfn("G-Mark", L)}">{mi("edit", 18)}{S["g_start_mark"]}</a>')}
  <span class="helper" style="margin:-16px 0 16px">{S["tg_cmp_sub"]} {S["tg_cmp_hint"]}</span>
  <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px"><span style="font-size:13px;color:#616161">{S["tg_cmp_q"]}</span><span class="tseg">{tabs}</span></div>
  <div style="display:flex;flex-direction:column;gap:16px">{blocks}</div>
</div>
</div>'''
    logic = """state = { q: 6 };
  renderVals() { const o = {}; for (let k = 0; k < 8; k++) { o["is" + k] = this.state.q === k; o["q" + k] = this.state.q === k ? "on" : ""; o["pick" + k] = () => this.setState({ q: k }); } return o; }"""
    return tpage(S, "G-Compare", S["tg_titles"]["cmp"], body, logic=logic)

GSCREENS.append("G-Compare"); GBUILDERS["G-Compare"] = g_compare

# ---------- student: the feedback summary (strengths / to improve / suggested fix) and Ask AI ----------
def q_summary(S, L, returned=False, mobile=False):
    head = S["q_sum_head_ret"] if returned else S["q_sum_head"]; sub = S["q_sum_sub_ret"] if returned else S["q_sum_sub"]
    chat = fn("MQ-Chat" if mobile else "Q-Chat", L)
    card = "mcard" if mobile else "card"
    return f'''<div class="{card}" style="padding:{"16px" if mobile else "20px 24px"};display:flex;flex-direction:column;gap:12px">
    <div class="qhead"><b>{head}</b><span>{sub}</span></div>
    <div class="qsum s"><b>{S["q_strengths"]}</b><span>{S["q_strengths_body"]}</span></div>
    <div class="qsum i"><b>{S["q_improve"]}</b><span>{S["q_improve_body"]}</span></div>
    <div class="qsum f"><b>{S["q_fix"]}</b><span><s>{S["q_fix_old"]}</s> → <mark>{S["q_fix_new"]}</mark></span></div>
    <a class="{"mbtn" if mobile else "btn"} neutral" href="{chat}">{ic("message", 18)}{S["q_ask"]}</a>
  </div>'''


Q_CHAT_LOGIC = """state = { extra: [], draft: "" };
  renderVals() {
    const st = this.state, canned = %s, generic = %s, chips = %s;
    const ask = (q) => { const i = chips.indexOf(q); this.setState({ extra: st.extra.concat([[q, i === 0 ? canned : generic]]), draft: "" }); };
    const o = { draft: st.draft, onType: (e) => this.setState({ draft: e.target.value || "" }), send: () => { if (st.draft.trim()) ask(st.draft.trim()); }, hasDraft: st.draft.trim() !== "" };
    chips.forEach((c, i) => { o["chip" + i] = () => ask(c); });
    for (let i = 0; i < 3; i++) { o["x" + i] = i < st.extra.length; o["xu" + i] = st.extra[i] ? st.extra[i][0] : ""; o["xa" + i] = st.extra[i] ? st.extra[i][1] : ""; }
    return o;
  }"""

def q_chat_body(S, L, mobile=False):
    chips = "".join(f'<button class="chipq" onClick="{{{{chip{i}}}}}">{c}</button>' for i, c in enumerate(S["q_chat_chips"]))
    extra = "".join(f'<sc-if value="{{{{x{i}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="bub u">{{{{xu{i}}}}}</div><div class="bub a">{{{{xa{i}}}}}</div></sc-if>' for i in range(3))
    ctx = f'''<div class="{"mcard" if mobile else "card"}" style="padding:{"12px 14px" if mobile else "16px 20px"};gap:6px;display:flex;flex-direction:column">
      <span class="cap">{S["q_chat_ctx"]}</span><b class="b2">{S["q_q_label"].format(idx="5")} {S["sep"]} {S["q_improve_body"]}</b>
      <span class="cap">{S["q_chat_note"]}</span></div>'''
    thread = f'''<div style="display:flex;flex-direction:column;gap:10px">
      <div class="bub u">{S["q_chat_u1"]}</div>
      <div class="bub a">{S["q_chat_a1"]}<span class="src">{S["q_chat_src"]}</span></div>
      <div class="bub n">{S["q_chat_a1b"]}</div>
      {extra}
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px">{chips}</div>
    </div>'''
    inp = f'''<div class="chatin"><input placeholder="{S["q_chat_ph"]}" defaultValue="{{{{draft}}}}" onInput="{{{{onType}}}}"><button class="btn primary" style="height:38px;padding:0 16px" onClick="{{{{send}}}}">{ic("right", 18, "#fff", 2.4)}</button></div>'''
    return ctx, thread, inp

def q_chat(S, L):
    ctx, thread, inp = q_chat_body(S, L)
    body = header(S, "Q-Chat", S["q_chat_title"], crumb=f'{S["g_lo"]} › {S["q_results"]}', back_href=fn("Q-Result", L)) + f'''
<div class="body"><div class="col" style="width:760px">
  {ctx}
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:16px;background:#f7f8fc">
    {thread}
    {inp}
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_chat_titles"]["pc"], body, logic=Q_CHAT_LOGIC % (json.dumps(S["q_chat_a2"], ensure_ascii=False), json.dumps(S["q_chat_generic"], ensure_ascii=False), json.dumps(S["q_chat_chips"], ensure_ascii=False)))

def mq_chat(S, L):
    ctx, thread, inp = q_chat_body(S, L, mobile=True)
    body = mheader(S, "MQ-Chat", S["q_chat_title"], back_href=fn("MQ-Result", L)) + f'''
<div class="mbody" style="padding-bottom:96px;background:#f7f8fc">
  {ctx}
  {thread}
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:10px 12px 22px;z-index:20">{inp}</div>'''
    return mpage(S, "MQ-Chat", S["q_chat_titles"]["m"], body, logic=Q_CHAT_LOGIC % (json.dumps(S["q_chat_a2"], ensure_ascii=False), json.dumps(S["q_chat_generic"], ensure_ascii=False), json.dumps(S["q_chat_chips"], ensure_ascii=False)))

def f_chat_body(S, L, mobile=False):
    """Ask AI from a feedback card (PM, 3 Nov: 'the chat icon should be in the feedback cards as a way to allow
    students to interact with the AI on ask back only interaction' — Okayama's requirement). Ask-back only:
    every AI turn is a question; 'just tell me the answer' gets a question about the missing condition."""
    kind, crit, quote, body, ref = S["cards"][1]
    chips = "".join(f'<button class="chipq" onClick="{{{{chip{i}}}}}">{c}</button>' for i, c in enumerate(S["f_chat_chips"]))
    extra = "".join(f'<sc-if value="{{{{x{i}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="bub u">{{{{xu{i}}}}}</div><div class="bub a">{{{{xa{i}}}}}</div></sc-if>' for i in range(3))
    ctx = f'''<div class="{"mcard" if mobile else "card"}" style="padding:{"12px 14px" if mobile else "16px 20px"};gap:8px;display:flex;flex-direction:column">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px"><span class="cap">{S["f_chat_ctx"]}</span><span class="chip neutral" style="height:24px;font-size:12px">{ic("sparkle",12)}{S["f_chat_lvl"]}</span></div>
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><span class="badge {kind}"><i class="n">2</i>{S["labels"][kind]}</span><span class="ctag">{crit}</span></div>
      <blockquote class="quote {kind}" style="margin:0">“{quote}”</blockquote>
      <span class="cap">{S["f_chat_note"]}</span></div>'''
    thread = f'''<div style="display:flex;flex-direction:column;gap:10px">
      <div class="bub u">{S["f_chat_u1"]}</div>
      <div class="bub a">{S["f_chat_a1"]}<span class="src">{S["f_chat_src"]}</span></div>
      <div class="bub n">{S["f_chat_a1b"]}</div>
      {extra}
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px">{chips}</div>
    </div>'''
    inp = f'''<div class="chatin"><input placeholder="{S["f_chat_ph"]}" defaultValue="{{{{draft}}}}" onInput="{{{{onType}}}}"><button class="btn primary" style="height:38px;padding:0 16px" onClick="{{{{send}}}}">{ic("right", 18, "#fff", 2.4)}</button></div>'''
    logic = Q_CHAT_LOGIC % (json.dumps(S["f_chat_a2"], ensure_ascii=False), json.dumps(S["f_chat_generic"], ensure_ascii=False), json.dumps(S["f_chat_chips"], ensure_ascii=False))
    return ctx, thread, inp, logic

def f_chat(S, L):
    ctx, thread, inp, logic = f_chat_body(S, L)
    body = header(S, "F-Chat", S["f_chat_title"], crumb=f'{S["a_crumb"]} › {S["lo_fb7"]}', back_href=fn("04-Feedback", L)) + f'''
<div class="body"><div class="col" style="width:760px">
  {ctx}
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:16px;background:#f7f8fc">
    {thread}
    {inp}
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["f_chat_titles"]["pc"], body, logic=logic)

def mf_chat(S, L):
    ctx, thread, inp, logic = f_chat_body(S, L, mobile=True)
    body = mheader(S, "MF-Chat", S["f_chat_title"], back_href=fn("M-Feedback", L)) + f'''
<div class="mbody" style="padding-bottom:96px;background:#f7f8fc">
  {ctx}
  {thread}
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:10px 12px 22px;z-index:20">{inp}</div>'''
    return mpage(S, "MF-Chat", S["f_chat_titles"]["m"], body, logic=logic)

BUILDERS["F-Chat"] = f_chat
MBUILDERS["MF-Chat"] = mf_chat
TO_MOBILE["F-Chat"] = "MF-Chat"; TO_PC["MF-Chat"] = "F-Chat"

QSCREENS_W.append("Q-Chat"); QSCREENS_M.append("MQ-Chat"); QSCREENS_ALL = QSCREENS_W + QSCREENS_M
QBUILDERS["Q-Chat"] = q_chat; QBUILDERS["MQ-Chat"] = mq_chat
TO_MOBILE["Q-Chat"] = "MQ-Chat"; TO_PC["MQ-Chat"] = "Q-Chat"

# =====================================================================================
# RETURNED FOR RESUBMISSION, and the student's second version — the paper LO's other branch (deck S27
# slide 16 'revise and resubmit', p.30 third phone 'Check your revision'). Alternative to Q6: instead of
# △ on Q5, the teacher returns the sheet asking for Q5 to be redone. The student rewrites Q5 on paper,
# photographs it, checks what changed against the criteria, submits version 2, and gets it returned.
# =====================================================================================
RS_JA = dict(
    q_rs_chip="要再提出", q_rs_title="返却 — 再提出が必要", q_rs_banner="先生が確認しました。問5 を書き直して再提出してください。", q_rs_due="再提出期限：11月19日",
    q_rs_head="再提出が必要", q_rs_sub="8/10点 ・ 問5 を書き直す", q_rs_flag="再提出", q_rs_note_h="先生からの依頼",
    q_rs_note="「相関≠因果」は合っています。第三の変数の例（気温など）を一つ書き足して、問5 だけ再提出してください。", q_rs_btn="問5 を書き直して再提出する",
    q_rs_v1="1回目", q_rs_v2="2回目",
    q_rs2_title="再提出 — 写真を撮る", q_rs2_h="書き直した用紙を撮影", q_rs2_sub="問5 だけで構いません。前回のコメントに沿って書き直したら、そのページを撮影してください。",
    q_rs2_check_h="前回のコメント", q_rs2_check_sub="直したものにチェックを入れてください", q_rs2_items=["問5：第三の変数の例を一つ添える（例：気温）", "問5：「相関≠因果」の一文は残す"],
    q_rs3_title="修正の確認 — 2回目", q_rs3_h="修正の確認", q_rs3_changed="変わった点", q_rs3_old="相関≠因果", q_rs3_new="相関≠因果（気温が第三の変数として両方に影響）",
    q_rs3_crit="基準チェック（AI）", q_rs3_items=[("問5 相関と因果の区別・第三の変数：改善", "ok"), ("問1〜4・問6：前回どおり", "same")],
    q_rs3_hist="履歴", q_rs3_h1="11/10 16:42 提出 → 11/12 返却（再提出）", q_rs3_h2="11/14 20:03 撮影 ・ AIチェック済み",
    q_rs3_note="先生は回ごとの変更点と、AIとの対話も見ることができます。", q_rs3_submit="先生に提出する（2回目）", q_rs3_ai="AIが2回目を採点しました：10/10点。提出すると先生が確認します。",
    q_rs4_title="返却（2回目）— 合格", q_rs4_banner="先生が2回目を確認しました。", q_rs4_head="合格", q_rs4_sub="8問中8問正解 ・ 10/10点", q_rs4_hist_h="提出の履歴",
    q_rs4_rows=[("1回目", "11/10", "8/10", "返却（再提出）"), ("2回目", "11/14", "10/10", "合格")], q_rs4_strengths="問5 に第三の変数の例（気温）を添え、相関と因果の区別が明確になりました。前回の強みはそのままです。",
    q_titles_rs={"rs1": "紙提出物 — 返却（再提出が必要）", "rs2": "紙提出物 — 再提出の撮影", "rs3": "紙提出物 — 修正の確認", "rs4": "紙提出物 — 返却（2回目）"},
    q_mtitles_rs={"rs1": "モバイル — 返却（再提出）", "rs2": "モバイル — 再提出の撮影", "rs3": "モバイル — 修正の確認", "rs4": "モバイル — 返却（2回目）"},
    g_return_resub="再提出を求めて返却", g_return_resub_hint="この生徒にだけ返却し、指定した設問の書き直しを求めます。生徒は該当ページを撮り直して2回目を提出できます。",
    q_demo_resub="返却（再提出）",
)
RS_EN = dict(
    q_rs_chip="Resubmit", q_rs_title="Returned — resubmission needed", q_rs_banner="Your teacher has reviewed it. Redo Q5 and resubmit.", q_rs_due="Resubmit by Nov 19",
    q_rs_head="Resubmission needed", q_rs_sub="8/10 · redo Q5", q_rs_flag="Resubmit", q_rs_note_h="From your teacher",
    q_rs_note="\"Correlation ≠ causation\" is right. Add one example of a third variable (temperature, say) and resubmit Q5 only.", q_rs_btn="Redo Q5 and resubmit",
    q_rs_v1="Version 1", q_rs_v2="Version 2",
    q_rs2_title="Resubmit — take a photo", q_rs2_h="Photograph the rewritten sheet", q_rs2_sub="Q5 only is fine. Rewrite it along last time's comments, then photograph that page.",
    q_rs2_check_h="Last time's comments", q_rs2_check_sub="Tick what you've addressed", q_rs2_items=["Q5: add one example of a third variable (e.g. temperature)", "Q5: keep the \"correlation ≠ causation\" sentence"],
    q_rs3_title="Check your revision — version 2", q_rs3_h="Check your revision", q_rs3_changed="What changed", q_rs3_old="correlation ≠ causation", q_rs3_new="correlation ≠ causation (temperature, a third variable, drives both)",
    q_rs3_crit="Criteria check (AI)", q_rs3_items=[("Q5 correlation vs causation, third variable: improved", "ok"), ("Q1–4, Q6: still met", "same")],
    q_rs3_hist="History", q_rs3_h1="Nov 10 16:42 submitted → Nov 12 returned (resubmit)", q_rs3_h2="Nov 14 20:03 photographed · AI checked",
    q_rs3_note="Your teacher can also see the changes between versions and your AI dialogue.", q_rs3_submit="Submit to Teacher (version 2)", q_rs3_ai="AI has marked version 2: 10/10. Submit it and your teacher will review it.",
    q_rs4_title="Returned (version 2) — pass", q_rs4_banner="Your teacher has reviewed version 2.", q_rs4_head="Pass", q_rs4_sub="8 of 8 correct · 10/10", q_rs4_hist_h="Submission history",
    q_rs4_rows=[("Version 1", "Nov 10", "8/10", "Returned (resubmit)"), ("Version 2", "Nov 14", "10/10", "Pass")], q_rs4_strengths="Q5 now names a third variable (temperature), so correlation and causation are clearly separated. Last time's strengths stand.",
    q_titles_rs={"rs1": "Paper Submission — Returned (resubmit)", "rs2": "Paper Submission — Resubmit, take a photo", "rs3": "Paper Submission — Check your revision", "rs4": "Paper Submission — Returned (version 2)"},
    q_mtitles_rs={"rs1": "Mobile — Returned (resubmit)", "rs2": "Mobile — Resubmit photo", "rs3": "Mobile — Check your revision", "rs4": "Mobile — Returned (version 2)"},
    g_return_resub="Return for resubmission", g_return_resub_hint="Returns to this student only and asks for the named questions to be redone; the student re-photographs that page and submits version 2.",
    q_demo_resub="Returned (resubmit)",
)
JA.update(RS_JA); EN.update(RS_EN)

Q_V2 = [1, 1, 1, 2, 1, 1, 2, 1]              # version 2: Q5 rewritten with the third variable → 10/10
Q_HAND_V2 = ["0.82", "正", "負", "外れ値", "0.35", "弱い", "相関≠因果 気温", "有意"]

def rs_flags(S):
    return {6: f'<span class="chip late" style="height:20px;font-size:11px">{S["q_rs_flag"]}</span>'}

def rs_hist_rows(S, mobile=False):
    return "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 0;border-top:1px solid rgba(28,30,44,.08);font-size:13px"><span><b>{v}</b> <span class="muted">{d}</span></span><span style="display:flex;gap:10px;align-items:center"><b>{sc}</b><span class="chip {"done" if st in ("合格", "Pass") else "late"}" style="height:20px;font-size:11px">{st}</span></span></div>'
                   for v, d, sc, st in S["q_rs4_rows"])

# ---------- PC ----------
def q_resub1(S, L):
    """Returned for resubmission (the alternative to Q6): the banner with the teacher's request and the resubmission
    deadline, the headline, the teacher's note, the breakdown with Q5 flagged 再提出, the summary cards, the CTA."""
    rows = q_breakdown_rows(S, Q_AI, flags=rs_flags(S))
    body = header(S, "Q-Resub1", S["q_rs_title"], crumb=f'{S["g_lo"]}', back_href=fn("Main", L),
                  right_extra=f'<span class="chip late" style="height:28px">{S["q_rs_chip"]}</span>') + f'''
<div class="body"><div class="col" style="width:880px">
  <div class="qbanner" style="background:#fbe7e9;color:#8a1f2a">{ic("alert", 18, "currentColor", 2.4)}<span>{S["q_rs_banner"]} <b>{S["q_rs_due"]}</b></span></div>
  <div style="display:flex;gap:16px;align-items:flex-start">
    <div style="flex:0 0 400px;display:flex;flex-direction:column;gap:16px">
      <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
        <div class="qhead" style="background:#8a1f2a"><b>{S["q_rs_head"]}</b><span>{S["q_rs_sub"]}</span></div>
        <div style="display:flex;gap:12px;align-items:flex-start"><span class="tav">{ic("person", 20)}</span><div style="display:flex;flex-direction:column;gap:4px"><p class="sub1" style="font-size:14px">{S["q_rs_note_h"]}</p><p class="b2" style="line-height:22px">{S["q_rs_note"]}</p></div></div>
        <div class="qsum i"><b>{S["q_improve"]}</b><span>{S["q_improve_body"]}</span></div>
        <div class="qsum f"><b>{S["q_fix"]}</b><span><s>{S["q_fix_old"]}</s> → <mark>{S["q_fix_new"]}</mark></span></div>
        <a class="btn primary" href="{fn("Q-Resub2", L)}">{ic("camera", 18, "#fff")}{S["q_rs_btn"]}</a>
        <a class="btn neutral" href="{fn("Q-Chat", L)}">{ic("message", 18)}{S["q_ask"]}</a>
      </div>
      <div class="card" style="padding:16px">{q_carousel(S, 368, 380, del_btn=False, marks=Q_AI)}</div>
    </div>
    <div class="card" style="padding:20px 24px;flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><p class="sub1">{S["q_breakdown"]}</p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
      {q_total_badge(S, total=sum(Q_AI))}
      <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
    </div>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles_rs"]["rs1"], body, logic=Q_CAR_LOGIC)

def rs_checklist(S, mobile=False):
    items = "".join(f'<button class="chk {{{{c{i}}}}}" onClick="{{{{t{i}}}}}"><span class="box">{ic("check", 14, "#fff", 3)}</span><span class="tt"><b>{t}</b></span></button>' for i, t in enumerate(S["q_rs2_items"]))
    return f'''<div class="{"mcard" if mobile else "card"}" style="padding:{"12px 16px" if mobile else "16px 24px"};display:flex;flex-direction:column;gap:4px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1" style="font-size:14px">{S["q_rs2_check_h"]}</p><span class="cap">{S["q_rs2_check_sub"]}</span></div>{items}</div>'''

RS2_LOGIC = """state = { c: [false, false] };
  renderVals() { const c = this.state.c; const o = {}; c.forEach((v, i) => { o["c" + i] = v ? "on" : ""; o["t" + i] = () => { const d = c.slice(); d[i] = !d[i]; this.setState({ c: d }); }; }); return o; }"""

def q_resub2(S, L):
    """Resubmit: last time's comments as a checklist (the AI Feedback 06 pattern), then Take Photo / Upload for the
    rewritten page only."""
    body = header(S, "Q-Resub2", S["q_rs2_title"], crumb=f'{S["g_lo"]} › {S["q_rs_v2"]}', back_href=fn("Q-Resub1", L)) + f'''
<div class="body"><div class="col" style="width:760px">
  {rs_checklist(S)}
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;flex-direction:column;gap:4px"><p class="sub1">{S["q_rs2_h"]}</p><p class="b2 muted">{S["q_rs2_sub"]}</p></div>
    <div style="display:flex;gap:12px">
      <a class="qopt pri" href="{fn("Q-Resub3", L)}">{ic("camera", 30)}{S["q_take_photo"]}</a>
      <a class="qopt" href="{fn("Q-Resub3", L)}">{ic("upload", 30)}{S["q_upload"]}</a>
    </div>
    <p class="cap">{S["q_supported"]}</p>
    {q_tips(S)}
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles_rs"]["rs2"], body, logic=RS2_LOGIC)

def rs_revision(S, mobile=False):
    crit = "".join(f'<div style="display:flex;gap:8px;align-items:center;font-size:14px"><span style="width:22px;height:22px;border-radius:50%;background:{"#e6f5ee" if k == "ok" else "#ececef"};color:{"#1f7a4d" if k == "ok" else "rgba(28,30,44,.5)"};display:inline-flex;align-items:center;justify-content:center;flex:0 0 22px">{ic("check", 12, "currentColor", 3) if k == "ok" else ic("minus", 12, "currentColor", 3)}</span>{t}</div>' for t, k in S["q_rs3_items"])
    card = "mcard" if mobile else "card"; pad = "14px 16px" if mobile else "20px 24px"
    return f'''<div class="{card}" style="padding:{pad};display:flex;flex-direction:column;gap:10px;border-left:4px solid #395ad2">
    <p class="sub1" style="font-size:14px">{S["q_rs3_changed"]} <span class="cap">{S["q_rs_v1"]} → {S["q_rs_v2"]}</span></p>
    <p class="b2" style="line-height:22px">{S["q_q_label"].format(idx="5")}: <s style="background:#fbe7e9;color:#8a1f2a;padding:0 3px;border-radius:3px">{S["q_rs3_old"]}</s> → <mark style="background:#e6f5ee;color:#1f7a4d;padding:0 3px;border-radius:3px;font-weight:700">{S["q_rs3_new"]}</mark></p>
  </div>
  <div class="{card}" style="padding:{pad};display:flex;flex-direction:column;gap:8px;border-left:4px solid #1f7a4d">
    <p class="sub1" style="font-size:14px">{S["q_rs3_crit"]}</p>{crit}
  </div>
  <div class="{card}" style="padding:{pad};display:flex;flex-direction:column;gap:6px;border-left:4px solid #1c1e2c">
    <p class="sub1" style="font-size:14px">{S["q_rs3_hist"]}</p>
    <p class="b2"><b>{S["q_rs_v1"]}</b> <span class="muted">{S["q_rs3_h1"]}</span></p>
    <p class="b2"><b>{S["q_rs_v2"]}</b> <span class="muted">{S["q_rs3_h2"]}</span></p>
    <p class="cap">{S["q_rs3_note"]}</p>
  </div>'''

def q_resub3(S, L):
    """Check your revision (deck p.30, third phone): what changed, the AI's criteria check, the history, and the
    breakdown of version 2 — Q5 now ○ — then Submit to Teacher (version 2)."""
    rows = q_breakdown_rows(S, Q_V2, changed=Q_AI)
    body = header(S, "Q-Resub3", S["q_rs3_h"], crumb=f'{S["g_lo"]} › {S["q_rs_v2"]}', back_href=fn("Q-Resub2", L)) + f'''
<div class="body"><div class="col" style="width:880px">
  <div class="qbanner ai">{ic("sparkle", 18)}<span>{S["q_rs3_ai"]}</span></div>
  <div style="display:flex;gap:16px;align-items:flex-start">
    <div style="flex:0 0 400px;display:flex;flex-direction:column;gap:16px">
      {rs_revision(S)}
      <div class="card" style="padding:16px">{q_carousel(S, 368, 380, del_btn=False, marks=Q_V2, hand=Q_HAND_V2)}</div>
    </div>
    <div class="card" style="padding:20px 24px;flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div><p class="sub1">{S["q_breakdown"]} <span class="cap">{S["q_rs_v2"]}</span></p><p class="cap">{S["q_ai_scores"]}</p></div>
      {q_total_badge(S, total=sum(Q_V2))}
      <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
    </div>
  </div>
  <div class="card" style="padding:16px 24px;display:flex;justify-content:flex-end">
    <a class="btn primary" href="{fn("Q-Resub4", L)}">{ic("upload", 18, "#fff")}{S["q_rs3_submit"]}</a>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles_rs"]["rs3"], body, logic=Q_CAR_LOGIC)

def q_resub4(S, L):
    """Returned, version 2: pass, the history of both versions, the breakdown with the row that changed labelled."""
    rows = q_breakdown_rows(S, Q_V2, changed=Q_AI)
    body = header(S, "Q-Resub4", S["q_rs4_title"], crumb=f'{S["g_lo"]}', back_href=fn("Main", L),
                  right_extra=f'<span class="chip done" style="height:28px">{ic("check", 14)}{S["q_chip_ret"]}</span>') + f'''
<div class="body"><div class="col" style="width:880px">
  <div class="qbanner ok">{ic("check", 18, "currentColor", 2.6)}<span>{S["q_rs4_banner"]}</span></div>
  <div style="display:flex;gap:16px;align-items:flex-start">
    <div style="flex:0 0 400px;display:flex;flex-direction:column;gap:16px">
      <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
        <div class="qhead" style="background:#1f7a4d"><b>{S["q_rs4_head"]}</b><span>{S["q_rs4_sub"]}</span></div>
        <div class="qsum s"><b>{S["q_strengths"]}</b><span>{S["q_rs4_strengths"]}</span></div>
        <div><p class="sub1" style="font-size:14px;margin-bottom:4px">{S["q_rs4_hist_h"]}</p>{rs_hist_rows(S)}</div>
        <a class="btn neutral" href="{fn("Q-Chat", L)}">{ic("message", 18)}{S["q_ask"]}</a>
      </div>
      <div class="card" style="padding:16px">{q_carousel(S, 368, 380, del_btn=False, marks=Q_V2, hand=Q_HAND_V2)}</div>
    </div>
    <div class="card" style="padding:20px 24px;flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><p class="sub1">{S["q_breakdown"]} <span class="cap">{S["q_rs_v2"]}</span></p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
      {q_total_badge(S, total=sum(Q_V2))}
      <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
    </div>
  </div>
  <div style="height:8px"></div>
</div></div>'''
    return page(S, S["q_titles_rs"]["rs4"], body, logic=Q_CAR_LOGIC)

# ---------- mobile ----------
def mq_resub1(S, L):
    rows = q_breakdown_rows(S, Q_AI, flags=rs_flags(S), mobile=True)
    body = mheader(S, "MQ-Resub1", S["q_rs_title"], back_href=fn("M-Main", L)) + f'''
<div class="mbody" style="padding-bottom:110px">
  <div class="qbanner" style="background:#fbe7e9;color:#8a1f2a;font-size:13px">{ic("alert", 18, "currentColor", 2.4)}<span>{S["q_rs_banner"]} <b>{S["q_rs_due"]}</b></span></div>
  <div class="mcard" style="gap:10px">
    <div class="qhead" style="background:#8a1f2a"><b>{S["q_rs_head"]}</b><span>{S["q_rs_sub"]}</span></div>
    <div style="display:flex;gap:10px;align-items:flex-start"><span class="tav">{ic("person", 20)}</span><div style="display:flex;flex-direction:column;gap:4px"><p class="sub1" style="font-size:14px">{S["q_rs_note_h"]}</p><p class="b2" style="line-height:20px">{S["q_rs_note"]}</p></div></div>
    <div class="qsum f"><b>{S["q_fix"]}</b><span><s>{S["q_fix_old"]}</s> → <mark>{S["q_fix_new"]}</mark></span></div>
    <a class="mbtn neutral" href="{fn("MQ-Chat", L)}">{ic("message", 18)}{S["q_ask"]}</a>
  </div>
  <div class="mcard" style="gap:10px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1" style="font-size:14px">{S["q_breakdown"]}</p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
    {q_total_badge(S, total=sum(Q_AI))}
    <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
  </div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">
  <a class="mbtn primary" href="{fn("MQ-Resub2", L)}">{ic("camera", 18, "#fff")}{S["q_rs_btn"]}</a>
</div>'''
    return mpage(S, "MQ-Resub1", S["q_mtitles_rs"]["rs1"], body)

def mq_resub2(S, L):
    body = mheader(S, "MQ-Resub2", S["q_rs2_title"], back_href=fn("MQ-Resub1", L)) + f'''
<div class="mbody">
  {rs_checklist(S, mobile=True)}
  <div class="mcard">
    <p class="sub1" style="font-size:14px">{S["q_rs2_h"]}</p>
    <p class="cap" style="line-height:18px">{S["q_rs2_sub"]}</p>
    <div style="display:flex;gap:10px">
      <a class="qopt pri" href="{fn("MQ-Resub3", L)}">{ic("camera", 28)}{S["q_take_photo"]}</a>
      <a class="qopt" href="{fn("MQ-Resub3", L)}">{ic("upload", 28)}{S["q_upload"]}</a>
    </div>
  </div>
  {q_tips(S)}
</div>'''
    return mpage(S, "MQ-Resub2", S["q_mtitles_rs"]["rs2"], body, logic=RS2_LOGIC)

def mq_resub3(S, L):
    rows = q_breakdown_rows(S, Q_V2, changed=Q_AI, mobile=True)
    body = mheader(S, "MQ-Resub3", S["q_rs3_h"], back_href=fn("MQ-Resub2", L)) + f'''
<div class="mbody" style="padding-bottom:110px">
  <div class="qbanner ai" style="font-size:13px">{ic("sparkle", 18)}<span>{S["q_rs3_ai"]}</span></div>
  {rs_revision(S, mobile=True)}
  <div class="mcard" style="padding:12px">{q_carousel(S, 319, 300, del_btn=False, marks=Q_V2, hand=Q_HAND_V2)}</div>
  <div class="mcard" style="gap:10px">
    <div><p class="sub1" style="font-size:14px">{S["q_breakdown"]} <span class="cap">{S["q_rs_v2"]}</span></p></div>
    {q_total_badge(S, total=sum(Q_V2))}
    <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
  </div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">
  <a class="mbtn primary" href="{fn("MQ-Resub4", L)}">{ic("upload", 18, "#fff")}{S["q_rs3_submit"]}</a>
</div>'''
    return mpage(S, "MQ-Resub3", S["q_mtitles_rs"]["rs3"], body, logic=Q_CAR_LOGIC)

def mq_resub4(S, L):
    rows = q_breakdown_rows(S, Q_V2, changed=Q_AI, mobile=True)
    body = mheader(S, "MQ-Resub4", S["q_rs4_title"], back_href=fn("M-Main", L)) + f'''
<div class="mbody">
  <div class="qbanner ok" style="font-size:13px">{ic("check", 18, "currentColor", 2.6)}<span>{S["q_rs4_banner"]}</span></div>
  <div class="mcard" style="gap:10px">
    <div class="qhead" style="background:#1f7a4d"><b>{S["q_rs4_head"]}</b><span>{S["q_rs4_sub"]}</span></div>
    <div class="qsum s"><b>{S["q_strengths"]}</b><span>{S["q_rs4_strengths"]}</span></div>
    <div><p class="sub1" style="font-size:14px;margin-bottom:4px">{S["q_rs4_hist_h"]}</p>{rs_hist_rows(S, mobile=True)}</div>
  </div>
  <div class="mcard" style="padding:12px">{q_carousel(S, 319, 300, del_btn=False, marks=Q_V2, hand=Q_HAND_V2)}</div>
  <div class="mcard" style="gap:10px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><p class="sub1" style="font-size:14px">{S["q_breakdown"]} <span class="cap">{S["q_rs_v2"]}</span></p><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12)}{S["q_teacher_badge"]}</span></div>
    {q_total_badge(S, total=sum(Q_V2))}
    <div style="display:flex;flex-direction:column;gap:6px">{rows}</div>
  </div>
  <div style="height:24px"></div>
</div>'''
    return mpage(S, "MQ-Resub4", S["q_mtitles_rs"]["rs4"], body, logic=Q_CAR_LOGIC)

for _w, _m, _fw, _fm in (("Q-Resub1", "MQ-Resub1", q_resub1, mq_resub1), ("Q-Resub2", "MQ-Resub2", q_resub2, mq_resub2), ("Q-Resub3", "MQ-Resub3", q_resub3, mq_resub3), ("Q-Resub4", "MQ-Resub4", q_resub4, mq_resub4)):
    QSCREENS_W.append(_w); QSCREENS_M.append(_m); QBUILDERS[_w] = _fw; QBUILDERS[_m] = _fm; TO_MOBILE[_w] = _m; TO_PC[_m] = _w
QSCREENS_ALL = QSCREENS_W + QSCREENS_M


# ===== AI DASHBOARD (6 Oct): production's AI Tutor Dashboard (school-portal-admin, syllabus squad,
# Dashboard/modules/ai-dashboard: AIDashboardContainer → AIDashboardForm, AIDashboardOverview,
# AIDashboardTable with AIInteractionHistoryTable in the expanded row) with the AI FEEDBACK DATA AS THE
# BACK OFFICE CODE HAS IT (PM comment on T16, 6 Oct: the AI feedback code is not linked to the LO —
# replace with what is actually available): AI Feedback there is the AI Tutor's feedback SNAP
# (AITutorgraphType FEEDBACK beside TUTOR = Snap-to-ask), optionally tied to an AI TUTOR ASSIGNMENT
# (title, subject, overall question, acceptance criteria / rubric content, publish + due date; the
# analysis Started / Snaps / Completed — AssignmentReportProgress), counted by GetStudentUsageAnalytics
# .total_feedback_generated, each snap a tutoring-session thread (ListTutoringSessionsByStudent) whose
# detail is the thread page (AIDashboardDetailGeneralInfo + QuestionTabPanel: overview, the student's
# comment on a dislike, the AI response). A viewer drawer shows that thread here. =====
MI["thumbUp"] = "M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.95 7 8.45 7 9v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2zm-2 0v2l-3 7H9V9l4.34-4.34L12 10h9zM1 9h4v12H1z"
MI["thumbDown"] = "M15 3H6c-.83 0-1.54.5-1.84 1.22l-3.02 7.05c-.09.23-.14.47-.14.73v2c0 1.1.9 2 2 2h6.31l-.95 4.57-.03.32c0 .41.17.79.44 1.06L9.83 23l6.59-6.59c.36-.36.58-.86.58-1.41V5c0-1.1-.9-2-2-2zm0 12l-4.34 4.34L12 14H3v-2l3-7h9v10zm4-12h4v12h-4z"
MI["snap"] = "M5 15H3v4c0 1.1.9 2 2 2h4v-2H5v-4zM5 5h4V3H5c-1.1 0-2 .9-2 2v4h2V5zm14-2h-4v2h4v4h2V5c0-1.1-.9-2-2-2zm0 16h-4v2h4c1.1 0 2-.9 2-2v-4h-2v4zM12 8c-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4-1.79-4-4-4zm0 6c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2z"
MI["flag"] = "M12.36 6l.4 2H18v6h-3.36l-.4-2H7V6h5.36M14 4H5v17h2v-7h5.6l.4 2h7V6h-5.6L14 4z"

AD_JA = dict(
    ad_h="AIチューターダッシュボード", ad_add="生徒の追加",
    ad_lens="レンズ", ad_lens_v=["何でも", "数学", "理科", "英語"], ad_start="開始日", ad_end="終了日",
    ad_start_v="2026/11/01", ad_end_v="2026/11/30",
    ad_ov_h="概要", ad_period="期間: 2026/11/01 00:00 – 2026/11/30 23:59",
    ad_grp=["AIチューター", "AIフィードバック", "類題演習"],
    ad_cards_tutor=[("people", "blue", "生徒数", "10", "", ""), ("aiTutor", "", "スナップした質問数", "1,284", "", "")],
    # production's AI Feedback card (totalFeedbacksGenerated) then the assignment's analysis (Started / Snaps / Completed)
    ad_cards_fb=[("rateReview", "blue", "生成されたフィードバック数", "22", "", "フィードバック用スナップ ・ 10人"),
                 ("flag", "", "開始済み", "24", "/ 30", "スナップが1件以上ある生徒"), ("snap", "", "スナップ", "63", "", "Snap-to-ask と AIフィードバックの合計"),
                 ("checks", "green", "完了", "18", "/ 30", "「完了にする」を押した生徒")],
    ad_assign="AIチューター課題: 第7回 相関分析レポート", ad_assign_due="期限 2026/11/13 23:59",
    ad_cards_prac=[("spark", "", "生成された類似問題数", "28", "", "7セット ・ 5人"), ("checks", "", "試行済み", "22", "", ""),
                   ("checkCircle", "green", "正解", "16", "", ""), ("close", "orange", "不正解", "6", "", "")],
    ad_usage_h="生徒の利用状況", ad_updated="最終更新: 2026/11/16 09:00", ad_search="生徒名で検索",
    ad_cols_grp=["AIチューター", "AIフィードバック"],
    ad_cols=["生徒名", "ユーザー名", "スナップした質問数", "フィードバック数"],
    ad_extra=["中村 葵", "小林 蓮", "加藤 結衣"],
    # (user, questions, likes, dislikes, assignment status: done / started / none)
    ad_rows=[("hanako.yamada", "142", "38", "4", "done"), ("taro.sato", "96", "21", "9", "started"), ("ichiro.suzuki", "210", "61", "3", "done"),
             ("misaki.tanaka", "173", "52", "2", "done"), ("ken.takahashi", "64", "12", "7", "started"), ("sakura.ito", "88", "19", "5", "started"),
             ("daiki.watanabe", "51", "8", "6", "none"), ("aoi.nakamura", "203", "47", "1", "done"), ("ren.kobayashi", "139", "30", "3", "done"), ("yui.kato", "118", "24", "1", "started")],
    ad_asg_st={"done": ("完了", "published"), "started": ("開始済み", "wait"), "none": ("未開始", "unpublished")},
    ad_hist_h="AIチューター ヒント／解答", ad_hist_cols=["作成日時", "レンズ", "アイテムの概要", "質問数"],
    ad_hist=[[("2026/11/13 21:08", 1, "相関係数 r の意味と、外れ値があるときの解釈について", "6", "up", "1"), ("2026/11/10 19:42", 1, "T.TEST と相関係数の検定の違い", "4", "", "--")],
             [("2026/11/11 17:30", 1, "散布図の作り方（Excel）と近似曲線の追加", "9", "down", "1")],
             [("2026/11/14 08:02", 1, "p値が 0.05 より小さいときの結論の書き方", "5", "up", "--"), ("2026/11/09 22:15", 1, "帰無仮説と対立仮説の立て方", "7", "up", "--")],
             [("2026/11/12 20:50", 1, "相関と因果の違いを説明する例", "3", "up", "1")],
             [("2026/11/08 23:11", 1, "度数分布表の階級幅の決め方", "8", "down", "--")],
             [("2026/11/13 18:24", 1, "中央値と平均値のどちらを使うべきか", "5", "", "--")],
             [("2026/11/07 21:36", 1, "四分位範囲の求め方（Excel の QUARTILE.INC）", "6", "up", "--")],
             [("2026/11/15 10:12", 1, "回帰直線の傾きの読み方", "12", "up", "2")],
             [("2026/11/14 16:40", 1, "ヒストグラムと棒グラフの違い", "7", "", "--")],
             [("2026/11/12 09:05", 1, "標準偏差を手計算で求める手順", "10", "up", "--")]],
    # the feedback snaps (AITutorgraphType FEEDBACK): (created, lens, assignment key or "", item overview, like/dislike, comments)
    ad_fb_h="AIフィードバック（答案のスナップ）", ad_fb_cols=["作成日時", "科目", "課題", "課題の状況", "質問概要", ""],
    ad_asg={"a7": "第7回 相関分析レポート", "a6": "第6回 度数分布とヒストグラム"}, ad_asg_none="課題なし（自由スナップ）",
    ad_fb=[[("2026/11/12 19:40", 1, "a7", "相関係数の計算と散布図 — 手書きノート2ページ", "up", "--"), ("2026/11/09 21:15", 1, "", "仮説検定の答案 — p値の解釈", "down", "1"), ("2026/11/05 20:14", 1, "a6", "度数分布表とヒストグラム — 階級幅 100万人", "up", "--")],
           [("2026/11/11 18:05", 1, "a7", "散布図と相関係数の下書き", "", "--"), ("2026/11/04 17:20", 1, "a6", "度数分布表（1回目）", "down", "1")],
           [("2026/11/12 08:12", 1, "a7", "相関係数 r = 0.62 の計算過程", "up", "--"), ("2026/11/10 22:30", 1, "", "検定統計量の計算", "up", "--"), ("2026/11/06 19:50", 1, "a6", "ヒストグラムの作図", "up", "--")],
           [("2026/11/12 21:40", 1, "a7", "外れ値を除いた再計算のメモ", "up", "--"), ("2026/11/08 20:05", 1, "", "相関と因果の整理ノート", "up", "--"), ("2026/11/05 18:30", 1, "a6", "代表値と散布度の計算", "up", "--")],
           [("2026/11/13 23:10", 1, "a7", "散布図の作図（途中）", "", "--"), ("2026/11/06 21:00", 1, "a6", "度数分布表", "up", "--")],
           [("2026/11/13 22:58", 1, "a7", "相関係数の計算", "down", "1"), ("2026/11/07 19:15", 1, "a6", "ヒストグラムの階級幅", "up", "--")],
           [("2026/11/04 22:40", 1, "a6", "度数分布表 — 階級幅 50万人", "down", "1")],
           [("2026/11/15 10:40", 1, "a7", "回帰直線を含む散布図", "up", "--"), ("2026/11/11 20:20", 1, "", "分散の計算練習", "up", "--"), ("2026/11/06 18:00", 1, "a6", "ヒストグラムと度数分布表", "up", "--")],
           [("2026/11/14 17:05", 1, "a7", "相関係数の計算メモ", "up", "--"), ("2026/11/07 20:30", 1, "a6", "度数分布表", "", "--")],
           [("2026/11/12 09:30", 1, "a7", "散布図の下書き", "", "--")]],
    ad_view="見る", ad_none_fb="この期間にAIフィードバックのスナップはありません",
    ad_v_h="スナップとAIフィードバック", ad_v_snap="スナップ（生徒の答案）", ad_v_resp="AIチューター解説", ad_v_ov="質問概要",
    ad_v_meta=("生徒", "作成日時", "科目", "課題"), ad_v_open="AIチューターダッシュボードで開く", ad_v_close="閉じる",
    ad_v_ocr="読み取ったテキスト", ad_v_photo="写真 1枚", ad_v_fbl="フィードバック", ad_v_like="高評価", ad_v_dislike="低評価", ad_v_nofb="評価なし",
    ad_v_cmt="生徒コメント", ad_v_cmt_txt="解説が分かりにくかった",
    # the three thread variants: assignment 7 (like), a free snap (dislike + comment), assignment 6 (like)
    ad_v_seg=("読み取ったテキスト", "フィードバック"), ad_v_summary="まとめ", ad_v_asklbl="AIに質問",
    ad_vA=dict(summary="計算の手順と途中の値がそろっていて、散布図で関係の向きを確かめてから数値を出す順番も正しい、しっかりした分析です。残っているのは外れ値の扱いだけです。東京都を除いた r を並べて示せば、結論は見違えるほど強くなります。",
               text=["人口密度 x と県民所得 y の関係を調べた。",
                     (1, "t", "偏差の積和 Σ(x−x̄)(y−ȳ) = 1,842,300、Sx = 1,120、Sy = 2,641 より、r = 1,842,300 ÷ (1,120 × 2,641) ≈ 0.62 となった。"),
                     (2, "t", "散布図は右上がりで、正の相関がみられる。"),
                     (3, "r", "東京都が右上に大きく離れているが、r = 0.62 を結論とする。"),
                     "よって人口密度と県民所得には中程度の正の相関があるといえる。"],
               cards=[("t", "統計処理", "偏差の積和 Σ(x−x̄)(y−ȳ) = 1,842,300、Sx = 1,120、Sy = 2,641 より、r = 1,842,300 ÷ (1,120 × 2,641) ≈ 0.62 となった。",
                       "計算の途中の値（偏差の積和、標準偏差）を書き残しているので、どこで r = 0.62 になったかを追うことができます。式と値がそろった、再現できる計算です。"),
                      ("t", "図表", "散布図は右上がりで、正の相関がみられる。",
                       "散布図で関係の向きを確かめてから相関係数を出している順番が正しいです。数値だけに頼らず、図で形を見る習慣ができています。"),
                      ("r", "解釈", "東京都が右上に大きく離れているが、r = 0.62 を結論とする。",
                       "東京都が離れていると気づいているのに、そのまま r を結論にしています。外れ値が相関係数を押し上げている可能性があります。東京都を除いた46都道府県で r を計算し直し、二つの値を並べて「どちらを根拠にするか」を一行で書いてみましょう。")]),
    ad_vB=dict(summary="帰無仮説と対立仮説の立て方、検定統計量の計算はどちらも正しく、t ≈ 5.28 も合っています。最後の一文だけが検定から言えることを越えています。相関が有意であることと、因果があることは別です。",
               text=[(1, "t", "H0: ρ = 0、H1: ρ ≠ 0 とする。"),
                     (2, "t", "t = r√(n−2) / √(1−r²) = 0.62 × √45 / √(1−0.38) ≈ 5.28。"),
                     "自由度 45 の t 分布で p < 0.05 となる。",
                     (3, "r", "したがって H0 を棄却し、人口密度が所得を上げているといえる。")],
               cards=[("t", "仮説の設定", "H0: ρ = 0、H1: ρ ≠ 0 とする。",
                       "母相関係数についての帰無仮説と対立仮説を正しく書けています。両側検定にしている判断も、向きを決めつけていないので適切です。"),
                      ("t", "統計処理", "t = r√(n−2) / √(1−r²) = 0.62 × √45 / √(1−0.38) ≈ 5.28。",
                       "相関係数の検定統計量を正しい式で計算しています。T.TEST ではなくこの式を選べているのは、第7回の内容が身についている証拠です。"),
                      ("r", "結論", "したがって H0 を棄却し、人口密度が所得を上げているといえる。",
                       "p < 0.05 から言えるのは「相関がゼロではない」ことまでです。「密度が所得を上げる」という因果は検定からは出てきません。結論を「人口密度と県民所得には統計的に有意な相関がある（r = 0.62, p < 0.05）」と書き直してみましょう。")]),
    ad_vC=dict(summary="階級幅をそろえて度数を数え、平均と中央値を両方出し、分布の形と結びつけて説明できています。直すところは一か所、最後の階級の幅と、図の縦軸の単位です。",
               text=["47都道府県の人口（2025年）を階級幅 100万人で整理した。",
                     (1, "t", "0–100万人: 17、100–200: 13、200–300: 7、300–500: 6、500以上: 4。"),
                     (2, "t", "平均は 262万人、中央値は 160万人で、右に裾が長いため平均が中央値を上回る。"),
                     (3, "r", "ヒストグラムの最後の階級は 500万人以上とし、縦軸は度数とした。")],
               cards=[("t", "統計処理", "0–100万人: 17、100–200: 13、200–300: 7、300–500: 6、500以上: 4。",
                       "階級幅をそろえて度数を数え、合計が 47 になることも確認できます。度数分布表としての手順は正しいです。"),
                      ("t", "代表値", "平均は 262万人、中央値は 160万人で、右に裾が長いため平均が中央値を上回る。",
                       "平均と中央値の差を分布の歪みと結びつけて説明できています。数値を出すだけでなく、なぜそうなるかまで書けているのが良い点です。"),
                      ("r", "図表", "ヒストグラムの最後の階級は 500万人以上とし、縦軸は度数とした。",
                       "最後の階級だけ幅が違うので、棒の高さをそのまま比べられません。「500–1500」のように閉じるか、幅が違う旨を注記しましょう。縦軸には単位（都道府県数）を書き加えてください。")]),
    ad_x_btn="チャットをエクスポート", ad_x_h="AIフィードバックのチャットをエクスポート", ad_x_sub="クラスごとに、期間内のフィードバック用スナップとそのチャットを CSV に書き出します。",
    ad_x_class="クラス", ad_x_class_v="地域環境統計学 ・ 3年A組（30人）", ad_x_classes=["地域環境統計学 ・ 3年A組（30人）", "地域環境統計学 ・ 3年B組（28人）", "データ分析入門 ・ 2年（41人）"],
    ad_x_asg="課題", ad_x_asg_v="すべての課題", ad_x_period="期間", ad_x_cols_h="列",
    ad_x_cols=["ユーザーID", "生徒名", "クラス", "タイトル", "科目", "質問", "チャット"],
    ad_x_cols_help="1行 = 1スナップ。「質問」は質問概要、「フィードバック」はまとめと観点ごとのコメント、「チャット」はそのスレッドで生徒とAIが交わしたメッセージ（生徒: / AI: の順）。",
    ad_x_preview="プレビュー（先頭3行 ・ 全22行）", ad_x_nrows="22行", ad_x_info="クラス・課題・期間はダッシュボードの絞り込みに従います。変えるにはダイアログを閉じて絞り込みを変更してください。", ad_x_file="ai_feedback_3A_2026-11.csv", ad_x_cancel="キャンセル", ad_x_go="CSVをエクスポート", ad_x_done="エクスポートしました: ai_feedback_3A_2026-11.csv ・ 22行",
    ad_x_rows=[("hanako.yamada", "山田 花子", "数学", "相関係数の計算と散布図 — 手書きノート2ページ", "計算の手順と途中の値がそろっていて… ／ 1 統計処理: 計算の途中の値を… ／ 2 図表: 散布図で… ／ 3 解釈: 東京都が離れていると…", "生徒: 東京を除くとrはどれくらい下がりますか？ ／ AI: 自分で計算してみましょう。46都道府県で同じ手順を…"),
               ("hanako.yamada", "山田 花子", "数学", "仮説検定の答案 — p値の解釈", "帰無仮説と対立仮説の立て方、検定統計量の計算は… ／ 1 仮説の設定: … ／ 2 統計処理: … ／ 3 結論: …", "生徒: 相関があるのに因果とは言えないのはなぜ？ ／ AI: 第三の変数の例を考えてみましょう…"),
               ("taro.sato", "佐藤 太郎", "数学", "散布図と相関係数の下書き", "散布図の軸ラベルがそろっていて… ／ 1 図表: … ／ 2 統計処理: …", "—")],
    ad_help="本番の AI チューターダッシュボード（生徒の追加、レンズ・期間で絞り込み、概要カード、生徒の利用状況）に、AIフィードバックをバックオフィスのコードにある形で加えたものです（PM, 10月6日: AIフィードバックのコードはLOに紐づいていないので、実際にあるものに置き換える）。コード上のAIフィードバックは AIチューターの「フィードバック用スナップ」（Snap-to-ask と並ぶもう一つのスナップ）で、AIチューター課題（タイトル・科目・全体的な質問・受け入れ基準、公開と期限）に紐づけることができます。概要の2行目は本番の「生成されたフィードバック数」カードと課題の分析（開始済み・スナップ・完了）、表の右2列は生徒ごとのフィードバック数と課題の状態、行を開くと Snap-to-ask の質問履歴の下にフィードバック用スナップが並び、「見る」でそのスレッドを学習者アプリの AIフィードバック画面と同じ形で確認できます — 左に「読み取ったテキスト」（番号付きの印と点線で指摘箇所を示す）、右に「フィードバック」（まとめ、観点ごとの番号付きカード：引用・コメント）を並べて表示。高評価・低評価と生徒コメントは、このダッシュボードのどこにも表示しません（PM, 11月27日）。",
    ad_title="BO — AIダッシュボード",
)
AD_EN = dict(
    ad_h="AI Tutor Dashboard", ad_add="Add Student",
    ad_lens="Lens", ad_lens_v=["Any", "Math", "Science", "English"], ad_start="Start Date", ad_end="End Date",
    ad_start_v="2026/11/01", ad_end_v="2026/11/30",
    ad_ov_h="AI Tutor Overview", ad_period="Period: 2026/11/01 00:00 – 2026/11/30 23:59",
    ad_grp=["AI Tutor", "AI Feedback", "Similar questions practice"],
    ad_cards_tutor=[("people", "blue", "Number of Students", "10", "", ""), ("aiTutor", "", "Snapped Questions", "1,284", "", "")],
    ad_cards_fb=[("rateReview", "blue", "Feedbacks generated", "22", "", "feedback snaps · 10 students"),
                 ("flag", "", "Started", "24", "/ 30", "students with at least one snap"), ("snap", "", "Snaps", "63", "", "Snap-to-ask and AI feedback together"),
                 ("checks", "green", "Completed", "18", "/ 30", "students who tapped Mark as Complete")],
    ad_assign="AI Tutor Assignment: Session 7 correlation analysis report", ad_assign_due="due 2026/11/13, 23:59",
    ad_cards_prac=[("spark", "", "Similar questions generated", "28", "", "7 sets · 5 students"), ("checks", "", "Attempted", "22", "", ""),
                   ("checkCircle", "green", "Correct", "16", "", ""), ("close", "orange", "Wrong", "6", "", "")],
    ad_usage_h="Student Usages", ad_updated="Last Updated: 2026/11/16, 09:00", ad_search="Search by Student Name",
    ad_cols_grp=["AI Tutor", "AI Feedback"],
    ad_cols=["Student Name", "User Name", "Snapped Questions", "Feedbacks"],
    ad_extra=["Aoi Nakamura", "Ren Kobayashi", "Yui Kato"],
    ad_rows=[("hanako.yamada", "142", "38", "4", "done"), ("taro.sato", "96", "21", "9", "started"), ("ichiro.suzuki", "210", "61", "3", "done"),
             ("misaki.tanaka", "173", "52", "2", "done"), ("ken.takahashi", "64", "12", "7", "started"), ("sakura.ito", "88", "19", "5", "started"),
             ("daiki.watanabe", "51", "8", "6", "none"), ("aoi.nakamura", "203", "47", "1", "done"), ("ren.kobayashi", "139", "30", "3", "done"), ("yui.kato", "118", "24", "1", "started")],
    ad_asg_st={"done": ("Completed", "published"), "started": ("Started", "wait"), "none": ("Not started", "unpublished")},
    ad_hist_h="AI Tutor Hints / Solution", ad_hist_cols=["Created At", "Lens", "Item Overview", "No. of Questions"],
    ad_hist=[[("2026/11/13, 21:08", 1, "What the correlation coefficient r means, and how to read it when there is an outlier", "6", "up", "1"), ("2026/11/10, 19:42", 1, "The difference between T.TEST and the test for a correlation coefficient", "4", "", "--")],
             [("2026/11/11, 17:30", 1, "Drawing a scatter plot in Excel and adding a trend line", "9", "down", "1")],
             [("2026/11/14, 08:02", 1, "How to word the conclusion when p is below 0.05", "5", "up", "--"), ("2026/11/09, 22:15", 1, "Setting up the null and alternative hypotheses", "7", "up", "--")],
             [("2026/11/12, 20:50", 1, "Examples that separate correlation from causation", "3", "up", "1")],
             [("2026/11/08, 23:11", 1, "Choosing the class width of a frequency table", "8", "down", "--")],
             [("2026/11/13, 18:24", 1, "Median or mean — which to use", "5", "", "--")],
             [("2026/11/07, 21:36", 1, "Finding the interquartile range (QUARTILE.INC in Excel)", "6", "up", "--")],
             [("2026/11/15, 10:12", 1, "Reading the slope of a regression line", "12", "up", "2")],
             [("2026/11/14, 16:40", 1, "Histogram versus bar chart", "7", "", "--")],
             [("2026/11/12, 09:05", 1, "Computing a standard deviation by hand", "10", "up", "--")]],
    ad_fb_h="AI Feedback (snaps of the student's work)", ad_fb_cols=["Created At", "Subject", "Assignment", "Assignment status", "Question Overview", ""],
    ad_asg={"a7": "Session 7 correlation analysis report", "a6": "Session 6 frequency table and histogram"}, ad_asg_none="No assignment (free snap)",
    ad_fb=[[("2026/11/12, 19:40", 1, "a7", "Correlation coefficient and scatter plot — two handwritten pages", "up", "--"), ("2026/11/09, 21:15", 1, "", "Hypothesis test answer — reading the p-value", "down", "1"), ("2026/11/05, 20:14", 1, "a6", "Frequency table and histogram — class width 1 million", "up", "--")],
           [("2026/11/11, 18:05", 1, "a7", "Draft scatter plot and correlation coefficient", "", "--"), ("2026/11/04, 17:20", 1, "a6", "Frequency table (first try)", "down", "1")],
           [("2026/11/12, 08:12", 1, "a7", "Working for r = 0.62", "up", "--"), ("2026/11/10, 22:30", 1, "", "Computing the test statistic", "up", "--"), ("2026/11/06, 19:50", 1, "a6", "Drawing the histogram", "up", "--")],
           [("2026/11/12, 21:40", 1, "a7", "Notes on recomputing without the outlier", "up", "--"), ("2026/11/08, 20:05", 1, "", "Notes sorting correlation from causation", "up", "--"), ("2026/11/05, 18:30", 1, "a6", "Measures of centre and spread", "up", "--")],
           [("2026/11/13, 23:10", 1, "a7", "Scatter plot (in progress)", "", "--"), ("2026/11/06, 21:00", 1, "a6", "Frequency table", "up", "--")],
           [("2026/11/13, 22:58", 1, "a7", "Computing the correlation coefficient", "down", "1"), ("2026/11/07, 19:15", 1, "a6", "Class width of the histogram", "up", "--")],
           [("2026/11/04, 22:40", 1, "a6", "Frequency table — class width 500,000", "down", "1")],
           [("2026/11/15, 10:40", 1, "a7", "Scatter plot with a regression line", "up", "--"), ("2026/11/11, 20:20", 1, "", "Variance practice", "up", "--"), ("2026/11/06, 18:00", 1, "a6", "Histogram and frequency table", "up", "--")],
           [("2026/11/14, 17:05", 1, "a7", "Working for the correlation coefficient", "up", "--"), ("2026/11/07, 20:30", 1, "a6", "Frequency table", "", "--")],
           [("2026/11/12, 09:30", 1, "a7", "Draft scatter plot", "", "--")]],
    ad_view="View", ad_none_fb="No AI Feedback snaps in this period",
    ad_v_h="Snap and AI feedback", ad_v_snap="Snap (the student's work)", ad_v_resp="AI Response", ad_v_ov="Item Overview",
    ad_v_meta=("Student", "Created At", "Subject", "Assignment"), ad_v_open="Open in the AI Tutor Dashboard", ad_v_close="Close",
    ad_v_ocr="Recognised text", ad_v_photo="1 photo", ad_v_fbl="Feedback", ad_v_like="Like", ad_v_dislike="Dislike", ad_v_nofb="No rating",
    ad_v_cmt="Student's Comment", ad_v_cmt_txt="Solution was not clear enough",
    ad_v_seg=("Extracted text", "Feedback"), ad_v_summary="Summary", ad_v_asklbl="Ask AI",
    ad_vA=dict(summary="A solid analysis: the working and the intermediate values are all there, and you checked the direction on the scatter plot before computing, which is the right order. Only the outlier is left. Put r without Tokyo next to r with it and the conclusion becomes much stronger.",
               text=["I examined the relationship between population density x and prefectural income y.",
                     (1, "t", "From the sum of deviation products Σ(x−x̄)(y−ȳ) = 1,842,300, Sx = 1,120 and Sy = 2,641, r = 1,842,300 ÷ (1,120 × 2,641) ≈ 0.62."),
                     (2, "t", "The scatter plot rises to the right, showing a positive correlation."),
                     (3, "r", "Tokyo sits far apart at the top right, but I take r = 0.62 as the conclusion."),
                     "Therefore population density and prefectural income have a moderate positive correlation."],
               cards=[("t", "Statistics", "From the sum of deviation products Σ(x−x̄)(y−ȳ) = 1,842,300, Sx = 1,120 and Sy = 2,641, r = 1,842,300 ÷ (1,120 × 2,641) ≈ 0.62.",
                       "You kept the intermediate values (the sum of deviation products, the standard deviations), so a reader can follow how r = 0.62 came about. Formula and values together make a reproducible calculation."),
                      ("t", "Charts", "The scatter plot rises to the right, showing a positive correlation.",
                       "Checking the direction on the scatter plot before computing the coefficient is the right order. You are reading the shape in the figure rather than relying on the number alone."),
                      ("r", "Interpretation", "Tokyo sits far apart at the top right, but I take r = 0.62 as the conclusion.",
                       "You noticed Tokyo sits apart, yet r is taken as the conclusion as it stands. The outlier may be pulling the coefficient up. Recompute r for the 46 prefectures without Tokyo, put the two values side by side, and write one line on which one you rely on and why.")]),
    ad_vB=dict(summary="The hypotheses and the test statistic are both right, and t ≈ 5.28 is correct. Only the last sentence goes beyond what the test can say: a significant correlation is not the same as a cause.",
               text=[(1, "t", "Let H0: ρ = 0 and H1: ρ ≠ 0."),
                     (2, "t", "t = r√(n−2) / √(1−r²) = 0.62 × √45 / √(1−0.38) ≈ 5.28."),
                     "With 45 degrees of freedom, p < 0.05.",
                     (3, "r", "Therefore H0 is rejected and population density raises income.")],
               cards=[("t", "Hypotheses", "Let H0: ρ = 0 and H1: ρ ≠ 0.",
                       "The null and alternative hypotheses about the population correlation are stated correctly. Choosing a two-sided test is appropriate, since you do not presume the direction."),
                      ("t", "Statistics", "t = r√(n−2) / √(1−r²) = 0.62 × √45 / √(1−0.38) ≈ 5.28.",
                       "The test statistic for a correlation coefficient is computed with the right formula. Picking this over T.TEST shows Session 7 has landed."),
                      ("r", "Conclusion", "Therefore H0 is rejected and population density raises income.",
                       "p < 0.05 lets you say the correlation is not zero. It says nothing about density causing income. Rewrite the conclusion as “there is a statistically significant correlation between population density and prefectural income (r = 0.62, p < 0.05)”.")]),
    ad_vC=dict(summary="Equal class widths, counts per class, both the mean and the median, and the link to the shape of the distribution — all in place. One thing to fix: the width of the last class, and the unit on the vertical axis.",
               text=["I organised the 47 prefectures' populations (2025) with a class width of 1 million.",
                     (1, "t", "0–1M: 17, 1–2M: 13, 2–3M: 7, 3–5M: 6, 5M and above: 4."),
                     (2, "t", "The mean is 2.62 million and the median 1.60 million; the long right tail puts the mean above the median."),
                     (3, "r", "The last class of the histogram is 5 million and above, and the vertical axis is the frequency.")],
               cards=[("t", "Statistics", "0–1M: 17, 1–2M: 13, 2–3M: 7, 3–5M: 6, 5M and above: 4.",
                       "Equal class widths and counts per class, and the total comes to 47. The frequency table is built correctly."),
                      ("t", "Measures of centre", "The mean is 2.62 million and the median 1.60 million; the long right tail puts the mean above the median.",
                       "You tie the gap between mean and median to the skew of the distribution — not just the numbers, but why they come out that way."),
                      ("r", "Charts", "The last class of the histogram is 5 million and above, and the vertical axis is the frequency.",
                       "The last class has a different width, so the bars cannot be compared directly. Close it (for example 5–15M) or note that its width differs, and add the unit (number of prefectures) to the vertical axis.")]),
    ad_x_btn="Export Chat", ad_x_h="Export AI Feedback chats", ad_x_sub="Per class: the feedback snaps in the period and their chats, as one CSV.",
    ad_x_class="Class", ad_x_class_v="Regional & Environmental Statistics · Year 3 A (30)", ad_x_classes=["Regional & Environmental Statistics · Year 3 A (30)", "Regional & Environmental Statistics · Year 3 B (28)", "Intro to Data Analysis · Year 2 (41)"],
    ad_x_asg="Assignment", ad_x_asg_v="All assignments", ad_x_period="Period", ad_x_cols_h="Columns",
    ad_x_cols=["User ID", "Student Name", "Class", "Title", "Subject", "Question", "Chat"],
    ad_x_cols_help="One row per snap. Question = the question overview; Feedback = the summary and the per-criterion comments; Chat = the messages the student and the AI exchanged in that thread (Student: / AI: in order).",
    ad_x_preview="Preview (first 3 of 22 rows)", ad_x_nrows="22 rows", ad_x_info="Class, assignment and period follow the dashboard's filters. To change them, close this dialog and change the filters.", ad_x_file="ai_feedback_3A_2026-11.csv", ad_x_cancel="Cancel", ad_x_go="Export CSV", ad_x_done="Exported ai_feedback_3A_2026-11.csv · 22 rows",
    ad_x_rows=[("hanako.yamada", "Hanako Yamada", "Math", "Correlation coefficient and scatter plot — two handwritten pages", "A solid analysis: the working and… / 1 Statistics: You kept the intermediate values… / 2 Charts: … / 3 Interpretation: You noticed Tokyo sits apart…", "Student: How much does r drop without Tokyo? / AI: Try it yourself — the same steps for the 46 prefectures…"),
               ("hanako.yamada", "Hanako Yamada", "Math", "Hypothesis test answer — reading the p-value", "The hypotheses and the test statistic are both right… / 1 Hypotheses: … / 2 Statistics: … / 3 Conclusion: …", "Student: Why can't I say it is causal if there is a correlation? / AI: Think of a third variable that…"),
               ("taro.sato", "Taro Sato", "Math", "Draft scatter plot and correlation coefficient", "The axis labels are in place… / 1 Charts: … / 2 Statistics: …", "—")],
    ad_help="Production's AI Tutor Dashboard (Add Student, the lens and period filter, the overview cards, Student Usages) with AI Feedback added in the shape the Back Office code has it (PM, 6 Oct: the AI feedback code is not linked to the LO, so replace with what is actually available). In the code, AI Feedback is the AI Tutor's feedback snap — the second snap type beside Snap-to-ask — which can be tied to an AI Tutor Assignment (title, subject, overall question, acceptance criteria, publish and due date). The overview's second row carries production's Feedbacks generated card and the assignment's analysis (Started / Snaps / Completed); the table's two right-hand columns carry each student's feedback count and assignment status; expanding a row lists the feedback snaps under the Snap-to-ask chat history, and View opens that thread here in the learner app's AI Feedback format, side by side: the extracted text on the left with numbered markers and dashed underlines on the passages, the feedback on the right — a Summary card and one numbered card per point (criterion, quote, comment). Likes, dislikes and student comments are not shown anywhere on this dashboard (PM, 27 Nov).",
    ad_title="BO — AI Dashboard",
)
JA.update(AD_JA); EN.update(AD_EN)
JA["t_titles"]["dai"] = AD_JA["ad_title"]; EN["t_titles"]["dai"] = AD_EN["ad_title"]

# AI Feedback examples for the Waseda demo (PM, 27 Nov: change the AI Feedback examples to demo for Waseda; make the
# feedback more positive than negative). Junior-high work: a congruence proof (assignment), a 40-word English opinion
# (assignment) and a science experiment write-up (free snap). Each thread has three strengths and one point to improve.
_W_OV = {
    "ja": {"a7": ["三角形の合同の証明 — 手書きノート1ページ", "合同の証明（下書き）", "合同条件を使った証明の清書"],
           "a6": ["40語の意見文「学校に制服は必要か」", "意見文の下書き（1回目）", "意見文の書き直し"],
           "": ["理科の実験レポート — 電流と電圧の関係", "実験レポートの考察", "グラフと表のまとめ"]},
    "en": {"a7": ["Proof of congruent triangles — one handwritten page", "Congruence proof (draft)", "Fair copy of the congruence proof"],
           "a6": ["40-word opinion: do schools need uniforms?", "Opinion writing, first draft", "Opinion writing, rewritten"],
           "": ["Science experiment report — current and voltage", "Discussion section of the experiment report", "Graph and table write-up"]},
}
_W_LENS = {"a7": 1, "a6": 3, "": 2}
for _lang, _D in (("ja", AD_JA), ("en", AD_EN)):
    _cnt = {"a7": 0, "a6": 0, "": 0}
    _new = []
    for _rows in _D["ad_fb"]:
        _r2 = []
        for _at, _lens, _asg, _ov, _fbk, _cmt in _rows:
            _ovs = _W_OV[_lang][_asg]
            _r2.append((_at, _W_LENS[_asg], _asg or "a5", _ovs[_cnt[_asg] % len(_ovs)], _fbk, _cmt))
            _cnt[_asg] += 1
        _new.append(_r2)
    _D["ad_fb"] = _new

W_JA = dict(
    ad_fb=AD_JA["ad_fb"],
    ad_asg={"a7": "数学：三角形の合同の証明", "a6": "英語：40語の意見文", "a5": "理科：実験レポート（電流と電圧）"},
    ad_assign="AIチューター課題: 数学：三角形の合同の証明",
    ad_vA=dict(summary="仮定の整理から結論まで、筋道の通ったとてもよい証明です。使う辺と角を図に対応させて書き出し、合同条件も正しく選べています。あと一歩は結論の書き方だけです。対応する頂点の順をそろえると、満点の答案になります。",
               text=["△ABC と △DCB において、",
                     (1, "t", "仮定より AB = DC ……① ∠ABC = ∠DCB ……②"),
                     (2, "t", "BC は共通 ……③"),
                     (3, "t", "①、②、③より、2組の辺とその間の角がそれぞれ等しいから、"),
                     (4, "r", "△ABC ≡ △DBC")],
               cards=[("t", "仮定の整理", "仮定より AB = DC ……① ∠ABC = ∠DCB ……②",
                       "問題文の条件をもれなく取り出し、番号をつけて整理できています。あとで根拠として使いやすい、よい書き方です。"),
                      ("t", "根拠の示し方", "BC は共通 ……③",
                       "共通な辺に自分で気づき、理由（共通）を添えて書けています。見落としやすいところなので、とてもよく見ています。"),
                      ("t", "合同条件", "①、②、③より、2組の辺とその間の角がそれぞれ等しいから、",
                       "3つの根拠から正しい合同条件を選び、省略せずに言葉で書けています。証明の中心がしっかりしています。"),
                      ("r", "結論の書き方", "△ABC ≡ △DBC",
                       "証明の内容は正しいです。最後に、対応する頂点の順をそろえてみましょう。A に対応するのは D、B に対応するのは C です。どう書き直せばよいでしょうか。")]),
    ad_vB=dict(summary="目的・方法・結果がそろった、読みやすい実験レポートです。条件をそろえて測定し、表とグラフの両方で結果を示せています。考察にあと一文、グラフの形から言えることを足すと、さらによくなります。",
               text=[(1, "t", "目的：電熱線に加える電圧を変えたとき、流れる電流がどう変わるかを調べる。"),
                     (2, "t", "方法：同じ電熱線を使い、電圧を 1.0 V ずつ 5.0 V まで上げて、そのつど電流を測った。"),
                     (3, "t", "結果：1.0 V で 0.20 A、2.0 V で 0.41 A、3.0 V で 0.60 A、4.0 V で 0.79 A、5.0 V で 1.00 A。グラフは原点を通る直線になった。"),
                     (4, "r", "考察：電圧を上げると電流が大きくなった。")],
               cards=[("t", "目的", "目的：電熱線に加える電圧を変えたとき、流れる電流がどう変わるかを調べる。",
                       "何を変えて何を調べるのかが一文ではっきり書けています。読む人が実験のねらいをすぐにつかめます。"),
                      ("t", "方法", "方法：同じ電熱線を使い、電圧を 1.0 V ずつ 5.0 V まで上げて、そのつど電流を測った。",
                       "同じ電熱線を使い、電圧を一定の幅で変えています。条件をそろえた、信頼できる測り方です。"),
                      ("t", "結果の示し方", "結果：1.0 V で 0.20 A、2.0 V で 0.41 A、3.0 V で 0.60 A、4.0 V で 0.79 A、5.0 V で 1.00 A。グラフは原点を通る直線になった。",
                       "測定値を単位つきで並べ、グラフの形まで言葉で書けています。結果の読み取りがていねいです。"),
                      ("r", "考察", "考察：電圧を上げると電流が大きくなった。",
                       "書いてあることは正しいです。もう一歩進めましょう。グラフが原点を通る直線になったことから、電圧と電流の間にどんな関係があると言えますか。")]),
    ad_vC=dict(summary="自分の意見と理由が2つ、はっきり伝わる意見文です。First, Second を使った組み立てもわかりやすく、語数も条件どおりです。直すところは動詞の形が1か所だけです。",
               text=[(1, "t", "I think schools need uniforms."),
                     (2, "t", "First, students do not have to choose clothes every morning. Second, uniforms make us feel like one team."),
                     (3, "r", "My sister say she can save time."),
                     (4, "t", "So I like wearing my uniform.")],
               cards=[("t", "意見の示し方", "I think schools need uniforms.",
                       "最初の文で自分の立場をはっきり書けています。読む人が、何について書くのかをすぐに理解できます。"),
                      ("t", "理由と構成", "First, students do not have to choose clothes every morning. Second, uniforms make us feel like one team.",
                       "理由を2つ、First と Second で順序よく示せています。feel like one team という表現も自然で、とてもよいです。"),
                      ("r", "文法", "My sister say she can save time.",
                       "身近な例を入れたのはよい工夫です。主語は My sister です。動詞の形はこのままでよいでしょうか。"),
                      ("t", "まとめ", "So I like wearing my uniform.",
                       "最後に自分の気持ちでまとめられています。like のあとの wearing の形も正しく使えています。")]),
    ad_x_class_v="中3 数学 Aクラス（30）", ad_x_classes=["中3 数学 Aクラス（30）", "中3 数学 Bクラス（28）", "中2 英語（41）"],
    ad_x_rows=[("hanako.yamada", "山田 花子", "数学", "三角形の合同の証明 — 手書きノート1ページ", "仮定の整理から結論まで、筋道の通った… / 1 仮定の整理：問題文の条件を… / 2 根拠の示し方：… / 3 合同条件：… / 4 結論の書き方：…", "生徒：頂点の順番はなぜそろえるんですか？ / AI：対応する辺や角がどれかを、読む人が…"),
               ("hanako.yamada", "山田 花子", "理科", "理科の実験レポート — 電流と電圧の関係", "目的・方法・結果がそろった… / 1 目的：… / 2 方法：… / 3 結果の示し方：… / 4 考察：…", "生徒：直線になると何が言えるんですか？ / AI：電圧を2倍にしたとき、電流は…"),
               ("taro.sato", "佐藤 太郎", "数学", "合同の証明（下書き）", "合同条件を正しく選べています… / 1 仮定の整理：… / 2 合同条件：…", "—")],
)
W_EN = dict(
    ad_fb=AD_EN["ad_fb"],
    ad_asg={"a7": "Math: proof of congruent triangles", "a6": "English: 40-word opinion writing", "a5": "Science: experiment report (current and voltage)"},
    ad_assign="AI Tutor Assignment: Math: proof of congruent triangles",
    ad_vA=dict(summary="A very good proof that runs cleanly from the givens to the conclusion. You wrote out the sides and angles you use, matched them to the figure, and chose the right congruence condition. One small step is left: the way the conclusion is written. Put the vertices in matching order and this is a full-mark answer.",
               text=["In △ABC and △DCB,",
                     (1, "t", "from the givens, AB = DC … ①  ∠ABC = ∠DCB … ②"),
                     (2, "t", "BC is common … ③"),
                     (3, "t", "From ①, ② and ③, two pairs of sides and the angle between them are equal, so"),
                     (4, "r", "△ABC ≡ △DBC")],
               cards=[("t", "Using the givens", "from the givens, AB = DC … ①  ∠ABC = ∠DCB … ②",
                       "You picked out every condition in the question and numbered them. That makes them easy to cite later. A good habit."),
                      ("t", "Giving reasons", "BC is common … ③",
                       "You spotted the shared side yourself and gave the reason for it. This is the step most often missed, so well noticed."),
                      ("t", "Congruence condition", "From ①, ② and ③, two pairs of sides and the angle between them are equal, so",
                       "You chose the right condition from your three facts and wrote it out in words. The core of the proof is sound."),
                      ("r", "Writing the conclusion", "△ABC ≡ △DBC",
                       "The proof itself is correct. For the last line, check the order of the vertices: A matches D, and B matches C. How would you rewrite it?")]),
    ad_vB=dict(summary="A clear report with aim, method and results all in place. You kept the conditions the same while measuring and showed the results in both a table and a graph. One more sentence in the discussion, on what the shape of the graph tells you, would make it even better.",
               text=[(1, "t", "Aim: to find out how the current changes when the voltage across a heating wire is changed."),
                     (2, "t", "Method: using the same wire, I raised the voltage by 1.0 V at a time up to 5.0 V and measured the current each time."),
                     (3, "t", "Results: 0.20 A at 1.0 V, 0.41 A at 2.0 V, 0.60 A at 3.0 V, 0.79 A at 4.0 V and 1.00 A at 5.0 V. The graph was a straight line through the origin."),
                     (4, "r", "Discussion: when the voltage went up, the current got bigger.")],
               cards=[("t", "Aim", "Aim: to find out how the current changes when the voltage across a heating wire is changed.",
                       "One sentence says what you change and what you measure. A reader knows the purpose of the experiment at once."),
                      ("t", "Method", "Method: using the same wire, I raised the voltage by 1.0 V at a time up to 5.0 V and measured the current each time.",
                       "You used the same wire and changed the voltage in equal steps. Keeping the conditions the same is what makes the measurements trustworthy."),
                      ("t", "Presenting results", "Results: 0.20 A at 1.0 V, 0.41 A at 2.0 V, 0.60 A at 3.0 V, 0.79 A at 4.0 V and 1.00 A at 5.0 V. The graph was a straight line through the origin.",
                       "Every value has its unit, and you described the shape of the graph in words. Careful reading of your own results."),
                      ("r", "Discussion", "Discussion: when the voltage went up, the current got bigger.",
                       "What you wrote is correct. Take it one step further: the graph is a straight line through the origin. What does that tell you about the relationship between voltage and current?")]),
    ad_vC=dict(summary="Your opinion and two reasons come across clearly. Using First and Second makes the structure easy to follow, and the length fits the task. There is just one verb form to fix.",
               text=[(1, "t", "I think schools need uniforms."),
                     (2, "t", "First, students do not have to choose clothes every morning. Second, uniforms make us feel like one team."),
                     (3, "r", "My sister say she can save time."),
                     (4, "t", "So I like wearing my uniform.")],
               cards=[("t", "Stating your opinion", "I think schools need uniforms.",
                       "Your first sentence states your position plainly. The reader knows straight away what the piece is about."),
                      ("t", "Reasons and structure", "First, students do not have to choose clothes every morning. Second, uniforms make us feel like one team.",
                       "Two reasons, in order, with First and Second. \"Feel like one team\" is a natural expression. Very good."),
                      ("r", "Grammar", "My sister say she can save time.",
                       "Adding an example from your own life is a nice touch. The subject is \"My sister\". Is the verb in the right form?"),
                      ("t", "Closing", "So I like wearing my uniform.",
                       "You close with your own feeling, and \"wearing\" after \"like\" is used correctly.")]),
    ad_x_class_v="Year 9 Math · Class A (30)", ad_x_classes=["Year 9 Math · Class A (30)", "Year 9 Math · Class B (28)", "Year 8 English (41)"],
    ad_x_rows=[("hanako.yamada", "Hanako Yamada", "Math", "Proof of congruent triangles — one handwritten page", "A very good proof that runs cleanly… / 1 Using the givens: You picked out every condition… / 2 Giving reasons: … / 3 Congruence condition: … / 4 Writing the conclusion: …", "Student: Why does the order of the vertices matter? / AI: So the reader can tell which sides and angles…"),
               ("hanako.yamada", "Hanako Yamada", "Science", "Science experiment report — current and voltage", "A clear report with aim, method and results… / 1 Aim: … / 2 Method: … / 3 Presenting results: … / 4 Discussion: …", "Student: What can I say from a straight line? / AI: When you double the voltage, what happens to…"),
               ("taro.sato", "Taro Sato", "Math", "Congruence proof (draft)", "You chose the right congruence condition… / 1 Using the givens: … / 2 Congruence condition: …", "—")],
)

# The figure of the congruence proof (PM, 27 Nov: include diagrams in math questions): trapezoid ABCD with AB = DC and
# equal base angles, both diagonals drawn, so △ABC and △DCB share BC. Ticks mark the equal sides, arcs the equal angles.
AD_FIG_PROOF = (
    '<svg viewBox="0 0 280 180" width="280" height="180" role="img" aria-label="ABCD">'
    '<g fill="none" stroke="#212121" stroke-width="1.6" stroke-linejoin="round">'
    '<polygon points="40,150 240,150 200,40 80,40"/><line x1="80" y1="40" x2="240" y2="150"/><line x1="200" y1="40" x2="40" y2="150"/></g>'
    '<g stroke="#1976D2" stroke-width="2" fill="none"><line x1="54" y1="92" x2="66" y2="98"/><line x1="214" y1="98" x2="226" y2="92"/>'
    '<path d="M62,150 A22,22 0 0 0 47.5,129.3"/><path d="M218,150 A22,22 0 0 1 232.5,129.3"/></g>'
    '<g font-family="Roboto, sans-serif" font-size="14" fill="#212121"><text x="72" y="32">A</text><text x="200" y="32">D</text><text x="24" y="166">B</text><text x="244" y="166">C</text></g>'
    '</svg>')
W_JA["ad_vA"]["fig"] = AD_FIG_PROOF; W_EN["ad_vA"]["fig"] = AD_FIG_PROOF
W_JA["ad_v_fig"] = "スナップ内の図"; W_EN["ad_v_fig"] = "Diagram in the snap"
for _D in (AD_JA, JA):
    _D.update(W_JA)
for _D in (AD_EN, EN):
    _D.update(W_EN)

# More AI Tutor Hints / Solution examples (PM, 27 Nov: put more examples for the Waseda demo): junior-high and
# entrance-exam level items across the Math, Science, English and Any lenses, added under every student.
# (time, lens index, item overview JA, item overview EN, no. of snapped questions)
AD_MORE = [
    [("11/15", "20:14", 1, "因数分解による二次方程式の解き方と解の確かめ", "Solving a quadratic equation by factoring and checking the roots", 5),
     ("11/14", "18:30", 1, "三角形の相似の証明と辺の長さの求め方", "Proving two triangles similar and finding a side length", 4),
     ("11/12", "21:02", 2, "オームの法則：直列回路と並列回路の電流", "Ohm's law: current through resistors in series and in parallel", 6),
     ("11/09", "17:48", 3, "関係代名詞 who / which / that の使い分け", "Choosing the relative pronoun: who, which or that", 8)],
    [("11/14", "19:05", 1, "連立方程式の文章題：速さ・時間・道のり", "Simultaneous equations word problem: speed, time and distance", 4),
     ("11/08", "20:22", 2, "マグネシウムの燃焼の化学反応式", "Balancing the chemical equation for burning magnesium", 3)],
    [("11/12", "18:47", 1, "関数 y = ax² のグラフと変化の割合", "The graph of y = ax² and its rate of change", 5),
     ("11/06", "21:30", 3, "現在完了形と過去形の違い", "Present perfect versus simple past", 10)],
    [("11/10", "19:12", 1, "カードを2枚続けて引くときの確率", "Probability of drawing two cards without replacement", 4),
     ("11/07", "17:55", 2, "こだまを使った音の速さの計算", "Finding the speed of sound from an echo", 3)],
    [("11/13", "20:40", 1, "円周角の定理を使った角度の求め方", "Finding an angle with the inscribed angle theorem", 6),
     ("11/05", "18:08", 0, "気温の変化を表す折れ線グラフの読み取り", "Reading a line graph of temperature change", 2)],
    [("11/11", "21:15", 1, "2点を通る一次関数の式", "The linear function through two points", 4),
     ("11/09", "19:33", 3, "語順整序：疑問文を作る", "Reordering words to form a question", 7)],
    [("11/12", "17:20", 1, "円すいの表面積と体積", "Surface area and volume of a cone", 5),
     ("11/10", "20:51", 2, "質量と体積から密度を求める", "Density from mass and volume", 4)],
    [("11/13", "19:26", 1, "直方体の対角線と三平方の定理", "The Pythagorean theorem in a rectangular box", 5),
     ("11/08", "18:44", 3, "長文読解：要旨を問う問題", "Long reading passage: main idea questions", 6)],
    [("11/11", "20:03", 1, "平方根：分母の有理化", "Square roots: rationalising the denominator", 8),
     ("11/09", "17:12", 2, "斜面上の物体にはたらく力と圧力", "Force and pressure on an inclined plane", 3)],
    [("11/10", "21:37", 1, "多項式の展開と因数分解", "Expanding and factoring polynomials", 9),
     ("11/06", "19:58", 0, "江戸時代のできごとの並べ替え", "Ordering events of the Edo period", 4)],
]
for _i, _rows in enumerate(AD_MORE):
    for _d, _t, _lens, _ja, _en, _n in _rows:
        AD_JA["ad_hist"][_i].append((f"2026/{_d} {_t}", _lens, _ja, str(_n), "", "--"))
        AD_EN["ad_hist"][_i].append((f"2026/{_d}, {_t}", _lens, _en, str(_n), "", "--"))
    AD_JA["ad_hist"][_i].sort(key=lambda r: r[0], reverse=True)
    AD_EN["ad_hist"][_i].sort(key=lambda r: r[0], reverse=True)

AD_CSS = """
.ad-form{display:flex;align-items:center;gap:32px}
.ad-form .fs{display:flex;gap:16px;flex:1 1 auto;min-width:0}
.ad-form .fs .field{flex:1 1 0}
.ad-form .fs .field.lens{flex:2 1 0}
.ad-form .vr{width:1px;align-self:stretch;background:#E0E0E0}
.ad-lens{display:flex;gap:4px;flex-wrap:nowrap;overflow:hidden}
.ad-lens .tchip{height:24px;background:#EEEEEE;border-color:transparent;padding-right:4px}
.ad-cards .ov-card{flex:1 1 0;min-width:0;padding:10px 12px}
.ad-cards .ov-card .lbl-sm,.ad-cards .ov-card .sub{white-space:normal;font-size:13px}
.ad-cards .ov-card .sub{font-size:12px}
.ad-grp{display:block;font-size:12px;font-weight:500;color:#757575;letter-spacing:.04em;margin:4px 0 8px}
.ad-x svg{transition:transform .15s}.ad-x.on svg{transform:rotate(180deg)}
table.m thead tr.grp th{font-size:12px;color:#757575;font-weight:500;text-align:center;padding:10px 16px 0;border-bottom:0;background:#fff}
table.m thead tr.grp th::after{display:none}
table.m thead tr.grp th.g{border-bottom:1px solid #E0E0E0;padding-bottom:6px}
.ad-sub{display:flex;flex-direction:column;gap:20px;padding:16px 0 4px}
.ad-sub h4{margin:0 0 10px;font-size:14px;font-weight:500}
table.m .ad-sub table.inner td,table.m .ad-sub table.inner th{white-space:nowrap}
table.m .ad-sub table.inner td.ov{white-space:normal;max-width:360px;line-height:1.5}
.ad-scrim{position:absolute;inset:0;background:rgba(0,0,0,.5);z-index:80;border:0;padding:0;cursor:pointer}
.ad-drawer{position:absolute;top:0;right:0;bottom:0;width:1120px;background:#fff;z-index:81;display:flex;flex-direction:column;box-shadow:-8px 0 24px rgba(0,0,0,.18)}
.ad-drawer .hide{display:none!important}
.ad-dh{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;padding:16px 24px;border-bottom:1px solid #E0E0E0}
.ad-dh h2{margin:0;font-size:20px;font-weight:500;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.ad-dh .meta{display:flex;gap:18px;flex-wrap:wrap;font-size:13px;color:#757575;margin-top:6px}
.ad-dh .meta b{font-weight:500;color:#212121}
.ad-db{flex:1 1 auto;overflow:auto;padding:20px 24px 28px;display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}
.ad-db .ad-col{display:flex;flex-direction:column;gap:12px;min-width:0}
.ad-db .ad-col .col-h{position:sticky;top:-20px;background:#fff;padding:4px 0 8px;z-index:1}
.ad-db .ad-col{display:flex;flex-direction:column;gap:12px;min-width:0}
.ad-db .col-h{display:flex;align-items:center;justify-content:space-between;gap:10px;font-weight:500}
.ad-seg{display:inline-flex;background:#EEEEEE;border-radius:999px;padding:3px;margin:0 auto}
.ad-seg button{border:0;background:none;padding:7px 20px;border-radius:999px;font:inherit;font-size:14px;cursor:pointer;color:#424242}
.ad-seg button.on{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.18);color:#212121}
.ad-text{font-size:14px;line-height:2;color:#2b2f45;padding:4px 2px}
.ad-mk{display:inline-flex;width:20px;height:20px;border-radius:50%;color:#fff;font-size:11px;font-weight:700;align-items:center;justify-content:center;margin:0 6px 0 2px;vertical-align:-4px}
.ad-mk.t,.ad-chip.t .ad-mk{background:#14B4A6}.ad-mk.r,.ad-chip.r .ad-mk{background:#E0334C}
.ad-ul{border-bottom:2px dashed #14B4A6;padding-bottom:1px}.ad-ul.r{border-bottom-color:#E0334C}
.ad-fig{margin:0 0 14px;border:1px solid #E0E0E0;border-radius:8px;background:#FAFAFA;padding:12px 12px 8px;display:flex;flex-direction:column;align-items:center;gap:4px}
.ad-fig figcaption{font-size:12px;color:#757575}
.ad-fcard{border:1px solid #E0E0E0;border-radius:12px;padding:16px 18px;background:#fff;display:flex;flex-direction:column;gap:10px}
.ad-chip{display:inline-flex;align-items:center;gap:8px;padding:4px 12px 4px 5px;border-radius:8px;font-size:13px;font-weight:500;align-self:flex-start}
.ad-chip.t{background:#E3F6F4;color:#0E8F86}.ad-chip.r{background:#FDE7EA;color:#C62839}.ad-chip.g{background:#EEEEEE;color:#424242;padding-left:12px}
.ad-chip .ad-mk{margin:0}
.ad-q{border-left:3px solid #BDBDBD;padding-left:10px;color:#757575;font-size:13px;line-height:1.6;margin:0}
.ad-fcard p{margin:0;font-size:14px;line-height:1.7}
.ad-fcard .ask{align-self:flex-end;color:#2E62D9;display:inline-flex;align-items:center;gap:4px;font-size:12px}
.ad-xcols{display:flex;gap:6px;flex-wrap:wrap}
.ad-xprev{border:1px solid #E0E0E0;border-radius:4px;overflow:hidden}
.ad-xprev table{width:100%;border-collapse:collapse;font-size:12px;table-layout:fixed}
.ad-xprev th{background:#FAFAFA;text-align:left;font-weight:500;padding:8px 10px;border-bottom:1px solid #E0E0E0;white-space:nowrap}
.ad-xprev td{padding:8px 10px;border-bottom:1px solid #EEEEEE;vertical-align:top;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#424242}
.ad-xprev tr:last-child td{border-bottom:0}
.ad-photo{border:1px solid #E0E0E0;border-radius:4px;background:#FAFAFA;padding:14px 16px 16px}
.ad-photo .frame{background:#fff;border:1px solid #E0E0E0;border-radius:3px;padding:18px 20px;font-family:'Noto Sans JP',system-ui,sans-serif;line-height:2.1;font-size:15px;color:#2b2f45;background-image:repeating-linear-gradient(transparent,transparent 31px,#E8EAF6 31px,#E8EAF6 32px);min-height:180px;transform:rotate(-.4deg);box-shadow:0 2px 6px rgba(0,0,0,.08)}
.ad-resp{background:#FAFAFA;border:1px solid #E0E0E0;border-radius:4px;padding:16px;display:flex;flex-direction:column;gap:14px}
.ad-resp h5{margin:0 0 6px;font-size:13px;font-weight:500;color:#212121}
.ad-resp p{margin:0;line-height:1.7;font-size:14px}
.ad-rub{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px;font-size:13px}
.ad-rub li{display:flex;align-items:flex-start;gap:8px;line-height:1.5}
.ad-rub li svg{margin-top:2px}
.ad-cmt{background:rgba(227,27,12,.05);border-radius:4px;padding:12px 14px;font-size:13px}
.ad-cmt b{display:block;font-weight:500;margin-bottom:4px}
"""

def ad_cards(S, L, cards):
    return '<div class="ov-row ad-cards" style="margin-bottom:0;flex-wrap:nowrap">' + "".join(ov_card(i, t, l, v, u, s, None, L) for i, t, l, v, u, s in cards) + '</div>'

def ad_thumb(kind, size=18):
    if kind == "up":
        return mi("thumbUp", size, "#3B873E")
    if kind == "down":
        return mi("thumbDown", size, "#E31B0C")
    return '<span class="dd">--</span>'

def ad_viewer(S, L):
    """The drawer: one feedback thread in the learner app's AI Feedback format (PM screenshots, 6 Oct):
    header, then an Extracted text / Feedback toggle. Extracted text = the work as read, with numbered
    markers and dashed underlines in teal (strength) / red (to improve) on the passages the feedback
    points at. Feedback = a Summary card, then one numbered card per point — criterion chip, the quoted
    passage, the comment, Ask AI. Header fields are holes filled from the clicked row; the body is one
    of three thread variants keyed by the assignment."""
    seg_t, seg_f = S["ad_v_seg"]
    def variant(k, V):
        text = ""
        for seg in V["text"]:
            if isinstance(seg, str):
                text += seg + " "
            else:
                n, tone, t = seg
                text += f'<span class="ad-mk {tone}">{n}</span><span class="ad-ul {tone}">{t}</span> '
        fig = f'<figure class="ad-fig">{V["fig"]}<figcaption>{S["ad_v_fig"]}</figcaption></figure>' if V.get("fig") else ""
        extracted = (f'<div class="ad-col"><div class="col-h"><span>{seg_t}</span><span class="helper" style="margin:0;display:inline-flex;align-items:center;gap:6px">{mi("camera", 14)}{S["ad_v_photo"]}</span></div>'
                     f'{fig}<div class="ad-text">{text}</div></div>')
        ask = ""
        cards = (f'<div class="ad-fcard"><span class="ad-chip g">{S["ad_v_summary"]}</span><p>{V["summary"]}</p>{ask}</div>'
                 + "".join(f'<div class="ad-fcard"><span class="ad-chip {tone}"><span class="ad-mk">{i + 1}</span>{lbl}</span><blockquote class="ad-q">{q}</blockquote><p>{c}</p>{ask}</div>'
                           for i, (tone, lbl, q, c) in enumerate(V["cards"])))
        feedback = f'<div class="ad-col"><div class="col-h"><span>{seg_f}</span><span class="helper" style="margin:0;display:inline-flex;align-items:center;gap:4px">{mi("spark", 12)}AI</span></div><div style="display:flex;flex-direction:column;gap:14px">{cards}</div></div>'
        return f'<div class="ad-vb {{{{vb{k}}}}}" style="display:contents">{extracted}{feedback}</div>'
    body = variant(0, S["ad_vA"]) + variant(1, S["ad_vB"]) + variant(2, S["ad_vC"])
    a, b, c, d = S["ad_v_meta"]
    return f'''<sc-if value="{{{{vOpen}}}}" hint-placeholder-val="{{{{false}}}}">
  <button class="ad-scrim" onClick="{{{{closeV}}}}" aria-label="{S["ad_v_close"]}"></button>
  <aside class="ad-drawer" role="dialog" aria-label="{S["ad_v_h"]}">
    <div class="ad-dh">
      <div style="min-width:0">
        <h2><span class="lm-type" style="width:28px;height:28px;flex:0 0 28px">{mi("rateReview", 16)}</span>{{{{vOv}}}}</h2>
        <div class="meta"><span>{a}: <b>{{{{vStu}}}}</b></span><span class="num">{b}: <b>{{{{vAt}}}}</b></span><span>{c}: <b>{{{{vLens}}}}</b></span><span>{d}: <b>{{{{vAsg}}}}</b></span></div>
      </div>
      <div style="display:flex;align-items:center;gap:8px;flex:0 0 auto"><button class="ticon" onClick="{{{{closeV}}}}" aria-label="{S["ad_v_close"]}">{mi("close", 22)}</button></div>
    </div>
    <div class="ad-db">{body}</div>
  </aside>
</sc-if>'''

def ad_export(S, L):
    """Export Chat (PM, 7 Oct): per AI Feedback class — the AI Tutor Assignment lives on a class in the code
    (class_id / class_name on ListStudentAssignments) — a CSV of the feedback snaps in the dashboard's period
    with User ID, Student Name, Subject, Question, Feedback, Chat. A dialog in the Back Office pattern: the fixed
    columns and Export — the class, assignment and period fields were removed (PM, 8 Oct); the export follows the
    dashboard's own filters, which the dialog does not repeat."""
    ro = ' style="background:#FAFAFA"'
    cols = "".join(f'<span class="tchip filled">{c}</span>' for c in S["ad_x_cols"])
    head = "".join(f'<th{" style=width:11%" if i < 2 else (" style=width:8%" if i == 2 else "")}>{c}</th>' for i, c in enumerate(S["ad_x_cols"]))
    rows = "".join("<tr>" + "".join(f'<td title="{c}">{c}</td>' for c in r) + "</tr>" for r in S["ad_x_rows"])
    return f'''<sc-if value="{{{{exOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim"><div class="dlg" style="max-width:860px">
    <div class="dlg-head"><h2>{S["ad_x_h"]}</h2><button class="ticon" onClick="{{{{closeEx}}}}" aria-label="{S["ad_x_cancel"]}">{mi("close", 22)}</button></div>
    <div class="dlg-body">
      <div><span class="helper" style="margin:0 0 6px">{S["ad_x_shape_h"]}</span><div class="tseg" role="group">{"".join(f'<button class="{{{{sh{i}}}}}" style="border:0;background:none;font:inherit;cursor:pointer" onClick="{{{{setSh{i}}}}}">{t}</button>' for i, (t, _) in enumerate(S["ad_x_shapes"]))}</div></div>
      {field(S["ad_x_cols_h"], "{{xcols}}", extra=ro)}
      <span class="helper" style="margin:-6px 0 0">{S["ad_x_dict"]}</span>
    </div>
    <div class="dlg-foot"><span class="helper num" style="margin:0 auto 0 0;align-self:center;display:inline-flex;align-items:center;gap:6px">{mi("fileDownload", 14)} {S["ad_x_file"]} ・ {S["ad_x_nrows"]}</span><button class="tbtn" onClick="{{{{closeEx}}}}">{S["ad_x_cancel"]}</button><button class="tbtn contained" onClick="{{{{doEx}}}}">{mi("fileDownload", 18)}{S["ad_x_go"]}</button></div>
  </div></div></sc-if>
<sc-if value="{{{{exDone}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack">{mi("checkCircle", 18, "#fff")}<span style="margin-left:8px">{S["ad_x_done"]}</span><button class="ticon sm" style="color:#fff;margin-left:12px" onClick="{{{{hideDone}}}}" aria-label="close">{mi("close", 16)}</button></div></sc-if>'''

def ad_logic(S):
    import json as _json
    stu = [n for n, _ in S["t_mx_students"]] + S["ad_extra"]
    fb = [[[at, lens, asg, ov, fbk] for at, lens, asg, ov, fbk, _ in rows] for rows in S["ad_fb"]]
    asg = dict(S["ad_asg"]); asg[""] = S["ad_asg_none"]
    return ("""state = { o: -1, v: false, vi: 0, vj: 0, ex: false, exd: false, sh: 0 };
  renderVals() {
    const FB = %FB%, STU = %STU%, LENS = %LENS%, ASG = %ASG%, VAR = %VAR%, SH = %SH%;
    const v = { vOpen: this.state.v, closeV: () => this.setState({ v: false }),
      xcols: SH[this.state.sh].join(" ・ "), sh0: this.state.sh === 0 ? "on" : "", sh1: this.state.sh === 1 ? "on" : "", sh2: this.state.sh === 2 ? "on" : "",
      setSh0: () => this.setState({ sh: 0 }), setSh1: () => this.setState({ sh: 1 }), setSh2: () => this.setState({ sh: 2 }),
      exOpen: this.state.ex, openEx: () => this.setState({ ex: true, exd: false }), closeEx: () => this.setState({ ex: false }), doEx: () => this.setState({ ex: false, exd: true }), exDone: this.state.exd, hideDone: () => this.setState({ exd: false }),
      };
    for (let i = 0; i < FB.length; i++) {
      v["s" + i] = this.state.o === i ? "" : "hide"; v["oc" + i] = this.state.o === i ? "on" : "";
      v["t" + i] = () => this.setState({ o: this.state.o === i ? -1 : i });
      for (let j = 0; j < FB[i].length; j++) v["v" + i + "_" + j] = () => this.setState({ v: true, vi: i, vj: j });
    }
    const e = (FB[this.state.vi] || [])[this.state.vj] || ["", 1, "a7", "", ""];
    v.vStu = STU[this.state.vi]; v.vAt = e[0]; v.vLens = LENS[e[1]]; v.vAsg = ASG[e[2]]; v.vOv = e[3];
    const k = VAR[e[2]];
    for (let x = 0; x < 3; x++) v["vb" + x] = k === x ? "" : "hide";
    return v;
  }"""
            .replace("%FB%", _json.dumps(fb, ensure_ascii=False)).replace("%STU%", _json.dumps(stu, ensure_ascii=False))
            .replace("%LENS%", _json.dumps(S["ad_lens_v"], ensure_ascii=False)).replace("%ASG%", _json.dumps(asg, ensure_ascii=False))
            .replace("%VAR%", _json.dumps({"a7": 0, "": 1, "a5": 1, "a6": 2})).replace("%SH%", _json.dumps([c for _, c in S["ad_x_shapes"]], ensure_ascii=False)))

def t_dash_ai(S, L):
    """AIDashboardContainer as production renders it — the AI Tutor Dashboard title with Add Student,
    AIDashboardForm (Lens multi-select, start and end date, Apply), one paper holding AIDashboardOverview
    (period line, the count cards) and the Student Usages table (last updated, search, expandable rows
    with the Chat History Overview) — with AI Feedback in the shape the code has it (PM, 6 Oct): the
    feedback snap and the AI Tutor Assignment. A second card row (production's Feedbacks generated, the
    assignment's Started / Snaps / Completed), two per-student columns (feedback count, assignment
    status), the student's feedback snaps in the expanded row, and View → the thread in a drawer."""
    g1, g2, g3 = S["ad_grp"]
    lens = "".join(f'<span class="tchip">{c}<span class="tx" style="background:rgba(0,0,0,.26)">{mi("close", 12, "#fff")}</span></span>' for c in S["ad_lens_v"])
    def date_field(lbl, v):
        return field(lbl, f'<span class="num">{v}</span>', required=True, icon="calendar")
    form = f'''<div class="ad-form">
      <div class="fs">
        <label class="field lens"><span class="lbl">{S["ad_lens"]} <span class="req">*</span></span><span class="in" style="padding-left:8px"><span class="ad-lens">{lens}</span>{mi("expandMore", 20, "rgba(0,0,0,.54)")}</span></label>
        {date_field(S["ad_start"], S["ad_start_v"])}{date_field(S["ad_end"], S["ad_end_v"])}
      </div>
      <span class="vr"></span><span class="tbtn outlined">{S["t_apply"]}</span>
    </div>'''
    overview = f'''<div style="padding:20px 20px 4px">
      <div style="display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:12px"><h3 style="margin:0;font-size:16px;font-weight:500">{S["ad_ov_h"]}</h3><span class="helper num" style="margin:0">{S["ad_period"]}</span></div>
      {ad_cards(S, L, [(ic_, tn_, lb_, (f"{sum(int(h[3]) for hs in S['ad_hist'] for h in hs):,}" if ic_ == "aiTutor" else vl_), un_, sb_) for ic_, tn_, lb_, vl_, un_, sb_ in S["ad_cards_tutor"]] + S["ad_cards_fb"][:1])}
    </div>'''
    names = [n for n, _ in S["t_mx_students"]] + S["ad_extra"]
    dd = '<span class="dd">--</span>'
    rows = ""
    for i, (name, r, fbs) in enumerate(zip(names, S["ad_rows"], S["ad_fb"])):
        user, q, lk, dl, asg_st = r
        q = str(sum(int(h[3]) for h in S["ad_hist"][i]))
        lbl, tone = S["ad_asg_st"][asg_st]
        rows += (f'<tr><td class="idx num">{i + 1}</td><td style="width:44px;padding-right:0"><button class="ticon sm ad-x {{{{oc{i}}}}}" onClick="{{{{t{i}}}}}" aria-label="expand">{mi("expandMore", 20)}</button></td>'
                 f'<td><a class="cell-link" href="{tfn("T-DashStudent", L)}">{name}</a></td><td class="cell-muted">{user}</td>'
                 f'<td class="num" style="text-align:right">{q}</td>'
                 f'<td class="num" style="text-align:right">{len(fbs) if fbs else dd}</td></tr>')
        hist = "".join(
            f'<tr><td class="idx num">{k + 1}</td><td class="num"><a class="cell-link" href="{tfn("T-DashAIQ", L)}">{d}</a></td><td>{S["ad_lens_v"][lens_i]}</td><td class="ov">{ov}</td><td class="num" style="text-align:right">{n}</td></tr>'
            for k, (d, lens_i, ov, n, fbk, cmt) in enumerate(S["ad_hist"][i]))
        if fbs:
            none_cell = f'<span class="cell-muted">{S["ad_asg_none"]}</span>'
            def asg_chip(a, _st=asg_st):
                if not a:
                    return dd
                l2, t2 = S["ad_asg_st"]["done" if a != "a7" else (_st if _st != "none" else "started")]
                return f'<span class="tchip {t2}">{l2}</span>'
            fbrows = "".join(
                f'<tr><td class="idx num">{j + 1}</td><td class="num"><button class="cell-link" style="background:none;border:0;padding:0;font:inherit;cursor:pointer" onClick="{{{{v{i}_{j}}}}}">{at}</button></td><td>{S["ad_lens_v"][lens_i]}</td>'
                f'<td>{S["ad_asg"][asg] if asg else none_cell}</td><td>{asg_chip(asg)}</td><td class="ov">{ov}</td>'
                f'<td style="text-align:right"><button class="tbtn sm outlined" onClick="{{{{v{i}_{j}}}}}">{mi("eye", 16)}{S["ad_view"]}</button></td></tr>'
                for j, (at, lens_i, asg, ov, fbk, cmt) in enumerate(fbs))
            fb_head = "".join(f'<th>{c}</th>' for c in S["ad_fb_cols"])
            fbt = f'<table class="m inner" style="table-layout:auto"><thead><tr><th class="idx"></th>{fb_head}</tr></thead><tbody>{fbrows}</tbody></table>'
        else:
            fbt = f'<p class="helper" style="margin:0">{S["ad_none_fb"]}</p>'
        rows += (f'<tr class="sub {{{{s{i}}}}}"><td colspan="6"><div class="ad-sub">'
                 f'<div><h4>{S["ad_hist_h"]}</h4><table class="m inner" style="table-layout:auto"><thead><tr><th class="idx"></th>{"".join(f"<th>{c}</th>" for c in S["ad_hist_cols"])}</tr></thead><tbody>{hist}</tbody></table></div>'
                 f'<div><h4 style="display:flex;align-items:center;gap:6px"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("rateReview", 12)}</span>{S["ad_fb_h"]}</h4>{fbt}</div>'
                 f'</div></td></tr>')
    ga, gb = S["ad_cols_grp"]
    head = (f'<tr class="grp"><th colspan="4"></th><th colspan="1" class="g">{ga}</th><th colspan="1" class="g" style="color:#0B79D0">{gb}</th></tr>'
            f'<tr><th class="idx"></th><th style="width:44px"></th>' + "".join(f'<th{" style=text-align:right" if 2 <= k <= 3 else ""}>{c}</th>' for k, c in enumerate(S["ad_cols"])) + '</tr>')
    table = f'''<div style="padding:16px 20px 20px;border-top:1px solid #E0E0E0;margin-top:16px">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:12px">
        <div style="display:flex;align-items:baseline;gap:12px"><h3 style="margin:0;font-size:16px;font-weight:500">{S["ad_usage_h"]} ({len(names)})</h3><span class="helper num" style="margin:0">{S["ad_updated"]}</span></div>
        <div style="display:flex;align-items:center;gap:12px;flex:0 1 auto;min-width:0"><span class="tsearch" style="flex:0 1 320px">{mi("search", 20, "#757575")}<span>{S["ad_search"]}</span></span><button class="tbtn outlined" onClick="{{{{openEx}}}}">{mi("fileDownload", 18)}{S["ad_x_btn"]}</button></div>
      </div>
      <div class="table-scroll"><table class="m tight"><thead>{head}</thead><tbody>{rows}</tbody></table></div>
    </div>'''
    body = f'<style>{AD_CSS}</style>' + tnav(S, "dash") + f'''<div class="tmain">
<div class="tscroll">
  {dash_head(S, L, "T-DashAI", 3)}
  <div style="display:flex;flex-direction:column;gap:24px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px"><h2 class="dash-h2">{S["ad_h"]}</h2><span class="tbtn contained">{mi("add", 18)}{S["ad_add"]}</span></div>
    {form}
    <div class="tpaper" style="overflow:hidden">{overview}{table}</div>
  </div>
</div>
{ad_viewer(S, L)}
{ad_export(S, L)}
</div>'''
    return tpage(S, "T-DashAI", S["t_titles"]["dai"], body, logic=ad_logic(S))

TSCREENS.append("T-DashAI")
TBUILDERS["T-DashAI"] = t_dash_ai


# =====================================================================================
# EXCEL ASSIGNMENTS FOR THE KINDAI SOCIOLOGY TRIAL (PM, 8 Oct): the trial's every assignment is an
# Excel workbook the student fills in (4 sheets); the Excel "rubric" is the teacher's model-answer
# workbook (gap feedback, no criteria list); slides use the 6-criterion rubric already received; the
# student pre-checks in Manabie, then submits the final to Google Classroom. Least-dev-effort update on
# what the Back Office code already has (the AI Tutor Assignment with its attachments and rubric
# content, the feedback snap in the app, the AI Dashboard):
#   X1 (BO)  ClassAssignmentPage + CreateAssignmentDialog as the code renders them, with the upload
#            accepting .xlsx / .pptx and one ROLE per attached file (exercise file / model answer /
#            evaluation criteria); Generate by AI reads the criteria file; Your message carries the
#            teacher's tone instructions. No new screen, no new entity.
#   X2 (app) The feedback snap's input gains "choose a file" beside the camera: the workbook, every
#            sheet read, then AI check — the existing snap flow with a file instead of a photo.
#   X3 (app) The AI Feedback page as the app has it: Extracted text (the sheets as tables, numbered
#            markers) / Feedback (Summary + numbered cards against the model answer, the Gem tone).
# =====================================================================================
X_JA = dict(
    x_titles={"assign": "BO — AIチューター課題（Excel 模範回答・評価基準）", "upload": "モバイル — Excel をアップロード", "fb": "モバイル — AIフィードバック（Excel）"},
    # X1 — BO
    x_crumb=["AIチューター", "課題"], x_h="課題", x_new="新規", x_classes=[("地域環境統計学 ・ 3年A組", "150人 ・ 保本"), ("データ分析入門 ・ 2年", "41人"), ("統計学演習 ・ 3年B組", "28人")],
    x_asg_list=[("第8回 相関分析(2)", "open", "期限 11/13 23:59", "Excel"), ("第9回 回帰分析", "draft", "作成中", "Excel"), ("第10回 データ処理演習(3) 購入計画", "closed", "未公開", "Excel ・ スライド")],
    x_st={"open": ("公開中", "published"), "draft": ("下書き", "wait"), "closed": ("非公開", "unpublished")},
    x_dlg_h="新規課題", x_f_title="タイトル", x_f_title_v="第9回 回帰分析", x_f_subject="科目", x_f_subject_v="地域・環境統計学", x_f_msg="メッセージ",
    x_f_msg_v="数学が苦手な2年生向けに、親しみやすいTAとして答えてください。毎回 400〜600字で、①具体的に褒める → ②気づきを促す問いかけ → ③具体的で段階的な改善案 の順に。完成品は作らず、添削と改善案にとどめること。配布資料にないことは「配布資料には記載がありませんが…」と前置きし、末尾に参照した資料名を書くこと。",
    x_f_msg_help="Gem の指示文をそのまま。フィードバックの型とトーン（Q1〜Q4）はこの欄で指定します — 新しい設定画面は作りません",
    x_rub_sec="フィードバック用ルーブリックを作成（任意）", x_f_qov="質問概要", x_f_qov_v="入試の点数と入学後のGPAの相関係数・回帰式を Excel で求め、決定係数と偏相関まで計算する",
    x_f_up="ファイルをアップロード", x_f_drop="ここにファイルをドラッグ＆ドロップ、または", x_f_browse="ファイルを選択", x_f_types="対応形式: PDF, PNG, JPG, XLSX, PPTX",
    x_files=[("演習_09_回帰.xlsx", "xlsx", "48 KB ・ 4シート", "task"), ("演習_09_回帰_模範回答.xlsx", "xlsx", "51 KB ・ 4シート", "model"), ("課題の評価基準.pdf", "pdf", "212 KB", "rubric")],
    x_role_lbl="役割", x_roles={"task": "課題ファイル（学生が埋める）", "model": "模範回答（ギャップの基準）", "rubric": "評価基準（観点）"},
    x_role_help="「AIによる生成」は、アップロードした課題（と、あれば模範回答・評価基準）を読んでルーブリック内容を作成します。役割の指定は不要です。",
    x_f_rub="ルーブリック内容", x_f_rub_v="アップロードした課題と模範回答・評価基準から生成。この回は ①②③④ を使う：\n① エクセルスキル — 関数（CORREL・SLOPE・INTERCEPT・RSQ）とセル参照が正しく使えている\n② 見やすさ — 表・ラベル・単位が読み取れる\n③ 処理 — 相関係数・回帰式・決定係数・偏相関が模範回答と一致する（差があれば指摘）\n④ 考察 — 数値の意味を一文で書けている（どの変数が家賃を最も説明するか）\n各観点 0〜3、優れたものは 5（目安として返す）",
    x_gen="AIによる生成", x_gen_hint="アップロードした課題から生成", x_due="期限を設定する", x_due_v="2026/11/20 23:59", x_cancel="キャンセル", x_create="作成",
    x_cls_name="地域・環境統計学 3年A組", x_cls_subj="地域・環境統計学", x_auto_close="自動終了", x_snack_created="作成しました", x_det_pub="公開", x_det_created="下書き ・ 作成 2026/10/08 14:02", x_view_less="表示を減らす", x_an_h="分析",
    x_an=[("flag", "開始済み", "0 / 150", "受講生150人のうち0人が、この課題に紐づくスナップを1件以上送信しています"), ("snap", "スナップ", "0", "この課題に紐づくスナップの総数（全生徒、Snap-to-ask と AIフィードバックの両方）"), ("checkCircle", "事前チェック済み", "0 / 150", "受講生150人のうち0人が、この課題でAIチェックを1回以上受けています")],
    x_new_chip="NEW", x_detail_h="課題の詳細", x_det_edit="編集", x_det_open="開く", x_det_close="閉じる", x_det_files="添付ファイル", x_det_rub="ルーブリック内容", x_det_msg="メッセージ",
    x_det_sel=("第8回 相関分析(2)", "公開中 ・ 期限 2026/11/13 23:59", "演習_08_相関(2).xlsx ・ 演習_08_相関(2)_模範回答.xlsx ・ 課題の評価基準.pdf"),
    x_s8_qov="都道府県別の統計データから、2つの変数の相関係数と散布図を Excel で求め、外れ値（東京都）の影響を層別して確かめる", x_det_rub_v="模範回答との照合：層別・外れ値の処理・相関行列の各値（丸め誤差は許容）。正解の値は示さず、どのセル・どの手順を見直すかを伝える。記述問題は、考え方を聞かれたときだけ助言する。点数・評価レベルは出さない。",
    x_det_stats=("開始済み 118 / 150 ・ 79%", "スナップ 203", "事前チェック済み 118 / 150 ・ 79%"),
    # X2 — app upload
    x_pc_crumb="AIチューター ・ 課題", x_pc_up_title="AIフィードバック ・ 答案のアップロード", x_pc_fb_title="AIフィードバック ・ 結果", x_pc_drop="ここにファイルをドロップ、またはファイルを選ぶ", x_pc_drop_s="Excel のまま送れます。すべてのシートを読み込みます。写真はスマホのアプリから。", x_pc_remove="ファイルを外す", x_pc_web="学習者Web（PC）— アプリと同じ流れ",
    x_up_title="AIフィードバック", x_up_asg_lbl="課題", x_up_asg="第9回 回帰分析", x_up_due="期限 11/20 23:59 ・ 提出前にAIチェック（何度でも）",
    x_up_h="答案をアップロード", x_up_sub="Excel のまま送れます。すべてのシートを読み込みます。", x_up_camera="写真を撮る", x_up_file="ファイルを選ぶ", x_up_types="Excel (.xlsx) ・ PowerPoint (.pptx) ・ PDF ・ 写真",
    x_up_picked="演習_09_回帰.xlsx", x_up_picked_meta="48 KB ・ 4シート ・ 11/13 20:38", x_up_sheets_h="読み込むシート",
    x_up_sheets=[("回帰直線・回帰式(1)", "B3:L22"), ("回帰直線・回帰式(2)", "A3:F50"), ("決定係数", "A1:I51"), ("偏相関", "A3:I22")], x_up_read="読み込み済み",
    x_up_btn="AIチェックを受ける", x_up_note="AIのフィードバックを受けて直したら、先生の指示どおりに最終版を提出してください。",
    x_up_prev="前回の版：なし ・ 1回目のチェック",
    # X3 — app feedback
    x_fb_title="AIフィードバック", x_fb_seg=("読み取ったテキスト", "フィードバック"), x_fb_ver="版 1 ・ 11/13 20:40 ・ 模範回答と比較",
    x_fb_summary_lbl="まとめ",
    x_fb_summary="4つのシートすべてで計算が最後まで進んでいて、特に「回帰直線・回帰式(1)」では偏差から共分散・相関係数・回帰式まで手順どおりに求められています。計算式で出した値と関数で出した値が一致しているのも、確認の習慣ができている証拠です。ひとつ考えてみてください。「偏相関」シートの偏相関係数は 1.01 になっていますが、相関係数が取りうる範囲はいくつからいくつまででしょうか。分母の √(1−r²) にどの r を入れたか、セルの参照先を一度たどってみましょう。次の一歩は三つです。① 偏相関の式のセル参照を見直して再計算する。② 「決定係数」シートの三つの R² を見比べておく。③ 直したら、先生の指示どおりに最終版を提出する。参照：第9回 講義資料 p.12「偏相関係数」、p.8「決定係数の読み方」",
    x_fb_cards=[("t", "処理", "回帰直線・回帰式(1)", "相関係数 0.7618（計算式 K8）＝ 0.7618（関数 K13）", "計算式と関数の両方で求めて値を突き合わせています。模範回答と一致。偏差積の平均（共分散）39.52 から r を出す流れも正しいです。"),
                ("t", "エクセルスキル", "回帰直線・回帰式(1)", "回帰式の傾き 0.00807 ・ 切片 −1.797", "模範回答と一致。傾きと切片の両方が合っています。"),
                ("r", "処理", "偏相関", "偏相関係数 (r_12.3) = 1.0105", "相関係数は −1 から 1 の間に収まります。1 を超えているので、式のどこかで参照がずれています。(r12 − r13·r23) ÷ √((1−r13²)(1−r23²)) の r13 と r23 に、相関行列のどのセルを入れたか確かめてみてください。")],
    x_fb_cols=("項目", "値"), x_fb_again="直してもう一度チェック（版2）", x_fb_final="完了にする", x_fb_refix="直した版をアップロード（版2）", x_fb_ask="AIに質問",
)
X_EN = dict(
    x_titles={"assign": "BO — AI Tutor Assignment (Excel model answer, criteria)", "upload": "Mobile — upload the Excel", "fb": "Mobile — AI Feedback (Excel)"},
    x_crumb=["AI Tutor", "Assignments"], x_h="Assignments", x_new="New", x_classes=[("Regional & Environmental Statistics · Year 3 A", "150 students · Yasumoto"), ("Intro to Data Analysis · Year 2", "41 students"), ("Statistics Exercises · Year 3 B", "28 students")],
    x_asg_list=[("Session 8 Correlation (2)", "open", "due 11/13 23:59", "Excel"), ("Session 9 Regression", "draft", "being created", "Excel"), ("Session 10 Data processing (3) Purchase planning", "closed", "not open", "Excel · slides")],
    x_st={"open": ("Open", "published"), "draft": ("Draft", "wait"), "closed": ("Closed", "unpublished")},
    x_dlg_h="New Assignment", x_f_title="Title", x_f_title_v="Session 9 Regression", x_f_subject="Subject", x_f_subject_v="Regional & Environmental Statistics", x_f_msg="Your message",
    x_f_msg_v="Answer as a friendly TA for second-year students who are not comfortable with math. Each response 400–600 characters, in three parts: specific praise → a question that prompts reflection → concrete, step-by-step suggestions. Never produce the finished work; correct and suggest only. Preface anything not in the course materials with “This isn't in the course materials, but…” and name the materials you referred to at the end.",
    x_f_msg_help="The Gem instructions as they are. The feedback's shape and tone (Q1–Q4) live in this field — no new settings screen",
    x_rub_sec="Create feedback rubric (Optional)", x_f_qov="Question overview", x_f_qov_v="Compute the correlation coefficient and regression line between entrance-exam score and GPA in Excel, then the coefficient of determination and the partial correlation",
    x_f_up="Upload files", x_f_drop="Drag and drop files here, or", x_f_browse="Choose files to upload", x_f_types="Allowed file types: PDF, PNG, JPG, XLSX, PPTX",
    x_files=[("Exercise_09_Regression.xlsx", "xlsx", "48 KB · 4 sheets", "task"), ("Exercise_09_Regression_model_answer.xlsx", "xlsx", "51 KB · 4 sheets", "model"), ("Assignment_evaluation_criteria.pdf", "pdf", "212 KB", "rubric")],
    x_role_lbl="Role", x_roles={"task": "Exercise file (student fills in)", "model": "Model answer (gap reference)", "rubric": "Evaluation criteria"},
    x_role_help="Generate by AI reads the uploaded question (and the model answer and criteria, when attached) and writes the rubric content. No role to pick.",
    x_f_rub="Rubric content", x_f_rub_v="Generated from the uploaded question, the model answer and the criteria. This session uses (1)–(4):\n(1) Excel skills — functions (CORREL, SLOPE, INTERCEPT, RSQ) and cell references used correctly\n(2) Readability — tables, labels and units can be read\n(3) Processing — correlation, regression line, R² and partial correlation match the model answer (flag any gap)\n(4) Analysis — one sentence on what the numbers mean (which variable explains rent most)\n0–3 per criterion, 5 for outstanding work (returned as an indication)",
    x_gen="Generate by AI", x_gen_hint="from the uploaded question", x_due="Set a due date", x_due_v="2026/11/20 23:59", x_cancel="Cancel", x_create="Create",
    x_cls_name="Regional & Environmental Statistics · Year 3 A", x_cls_subj="Regional & Environmental Statistics", x_auto_close="Auto closes", x_snack_created="Created successfully", x_det_pub="Publish", x_det_created="Draft · created 2026/10/08 14:02", x_view_less="View Less", x_an_h="Analysis",
    x_an=[("flag", "Started", "0 / 150", "0 of 150 enrolled students have at least one snap tied to this assignment"), ("snap", "Snaps", "0", "Total count of snaps tied to this assignment across all students, counting all snap types (both Snap-to-ask and AI feedback)"), ("checkCircle", "Pre-checked", "0 / 150", "0 of 150 enrolled students have run the AI check at least once on this assignment.")],
    x_new_chip="NEW", x_detail_h="Assignment detail", x_det_edit="Edit", x_det_open="Open", x_det_close="Close", x_det_files="Attached files", x_det_rub="Rubric content", x_det_msg="Your message",
    x_det_sel=("Session 8 Correlation (2)", "Open · due 2026/11/13 23:59", "Exercise_08_Correlation(2).xlsx · Exercise_08_Correlation(2)_model_answer.xlsx · Assignment_evaluation_criteria.pdf"),
    x_s8_qov="From the prefecture statistics, compute the correlation coefficient and scatter plot of two variables in Excel, then check the effect of the outlier (Tokyo) by stratifying", x_det_rub_v="Checked against the model answer: stratification, outlier handling and every value of the correlation matrix (small rounding tolerance). Never shows the correct value; says which cell and step to re-check. Written questions: advice only when the student asks. No score, grade or level.",
    x_det_stats=("Started 118 / 150 · 79%", "Snaps 203", "Pre-checked 118 / 150 · 79%"),
    x_pc_crumb="AI Tutor · Assignments", x_pc_up_title="AI Feedback · Upload your work", x_pc_fb_title="AI Feedback · Result", x_pc_drop="Drop a file here, or choose one", x_pc_drop_s="Send the Excel file as it is. Every sheet is read. Photos go through the phone app.", x_pc_remove="Remove file", x_pc_web="Learner web (PC) — the same flow as the app",
    x_up_title="AI Feedback", x_up_asg_lbl="Assignment", x_up_asg="Session 9 Regression", x_up_due="due 11/20 23:59 · AI check before you submit (as many times as you like)",
    x_up_h="Upload your work", x_up_sub="Send the Excel file as it is. Every sheet is read.", x_up_camera="Take a photo", x_up_file="Choose a file", x_up_types="Excel (.xlsx) · PowerPoint (.pptx) · PDF · photos",
    x_up_picked="Exercise_09_Regression.xlsx", x_up_picked_meta="48 KB · 4 sheets · 11/13 20:38", x_up_sheets_h="Sheets to read",
    x_up_sheets=[("Regression line (1)", "B3:L22"), ("Regression line (2)", "A3:F50"), ("R²", "A1:I51"), ("Partial correlation", "A3:I22")], x_up_read="read",
    x_up_btn="Get AI feedback", x_up_note="Once you have fixed it along the AI's feedback, submit the final version the way your teacher asks.",
    x_up_prev="Previous version: none · first check",
    x_fb_title="AI Feedback", x_fb_seg=("Extracted text", "Feedback"), x_fb_ver="Version 1 · 11/13 20:40 · compared with the model answer",
    x_fb_summary_lbl="Summary",
    x_fb_summary="All four sheets are worked through to the end, and on “Regression line (1)” you went from the deviations to the covariance, the correlation coefficient and the regression line in the right order. The value from the formula and the value from the function agree, which shows you are in the habit of checking. One thing to think about: on the “Partial correlation” sheet the coefficient comes out as 1.01 — what range can a correlation coefficient take? Trace which r went into the √(1−r²) in the denominator. Three next steps: (1) re-check the cell references in the partial-correlation formula and recompute; (2) look again at the three R² on the “R²” sheet; (3) once fixed, submit the final version the way your teacher asks. Referred to: Session 9 slides p.12 “Partial correlation”, p.8 “Reading R²”",
    x_fb_cards=[("t", "Processing", "Regression line (1)", "Correlation 0.7618 (formula, K8) = 0.7618 (function, K13)", "Computed both by formula and by function, and they agree. Matches the model answer. Going from the mean deviation product (covariance 39.52) to r is also right."),
                ("t", "Excel skills", "Regression line (1)", "Slope 0.00807 · intercept −1.797", "Matches the model answer: both the slope and the intercept."),
                ("r", "Processing", "Partial correlation", "Partial correlation (r_12.3) = 1.0105", "A correlation coefficient lies between −1 and 1. Above 1 means a reference in the formula is off. Check which cells of the correlation matrix went into r13 and r23 in (r12 − r13·r23) ÷ √((1−r13²)(1−r23²)).")],
    x_fb_cols=("Item", "Value"), x_fb_again="Fix it and check again (version 2)", x_fb_final="Mark as Complete", x_fb_refix="Upload a fixed version (version 2)", x_fb_ask="Ask AI",
)
JA.update(X_JA); EN.update(X_EN)

X_CSS = """
.xf{display:flex;flex-direction:column;gap:12px}
.xfile{display:flex;align-items:center;gap:12px;border:1px solid #E0E0E0;border-radius:4px;padding:10px 12px;background:#fff}
.xfile .fi{width:34px;height:34px;border-radius:6px;display:flex;align-items:center;justify-content:center;flex:0 0 34px;font-size:11px;font-weight:700}
.xfile .fi.xlsx{background:#E8F5E9;color:#1B7F3B}.xfile .fi.pdf{background:#FEEBEE;color:#C62828}.xfile .fi.pptx{background:#FFF3E0;color:#E65100}
.xfile .nm{flex:1 1 auto;min-width:0;font-size:14px}.xfile .nm small{display:block;color:#757575;font-size:12px}
.xfile .field{width:290px;flex:0 0 290px}
.xfile .field .in{white-space:nowrap}
.xnew{display:inline-flex;align-items:center;height:18px;padding:0 6px;border-radius:9px;background:#FFF4E5;color:#663C00;font-size:10px;font-weight:700;margin-left:8px;vertical-align:middle}
.xcls{display:flex;gap:12px;overflow:auto;padding-bottom:4px}
.xcl{width:200px;min-width:200px;height:92px;border:1px solid #E0E0E0;border-radius:4px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;background:#fff}
.xcl.on{border-bottom:4px solid #2196F3}
.xcl b{font-weight:600;font-size:14px}.xcl span{font-size:12px;color:#757575}
.xasg{display:flex;flex-direction:column;gap:8px}
.xai{border:1px solid #E0E0E0;border-radius:4px;padding:18px 12px;display:flex;align-items:center;justify-content:space-between;gap:8px;background:transparent;font-size:14px;cursor:pointer}
.xai.on{border-color:rgba(33,150,243,.5);background:rgba(33,150,243,.08)}
.xdot{width:10px;height:10px;border-radius:50%;flex:0 0 10px}.xdot.published{background:#00C853}.xdot.draft{background:#D9D9D9}.xdot.due{background:#D32F2F}
.xsplit{display:grid;grid-template-columns:25% 1px 1fr;margin-top:12px;align-items:start;min-height:720px}.xsplit .vd{background:#E0E0E0;align-self:stretch}
.xnewbtn{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;height:36px;border:1px solid rgba(33,150,243,.5);border-radius:4px;background:#fff;color:#2196F3;font:inherit;font-size:14px;font-weight:500;cursor:pointer}
.xhead{display:flex;align-items:center;gap:24px}.xhead h2{margin:0;font-size:20px;font-weight:600}
.xsec{display:flex;flex-direction:column;gap:6px}.xsec h4{margin:0;font-size:14px;font-weight:600;color:#212121}.xsec p{margin:0;font-size:14px;line-height:1.7;color:#424242;white-space:pre-wrap}
.xlink{display:inline-flex;align-items:center;gap:6px;color:#2196F3;font-size:13px;margin-right:14px}
.xan{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.xan .c{border:1px solid #E0E0E0;border-radius:4px;padding:14px 16px;display:flex;flex-direction:column;gap:8px}
.xan .h{display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600}.xan .n{margin-left:auto;background:#424242;color:#fff;border-radius:3px;padding:1px 7px;font-size:12px;font-weight:600}.xan small{font-size:12px;color:#757575;line-height:1.5}
.xkv{display:grid;grid-template-columns:140px 1fr;gap:10px 16px;font-size:14px;margin:0}
.xkv dt{color:#757575;margin:0}.xkv dd{margin:0;white-space:pre-wrap;line-height:1.6}
/* app */
.xsheet{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid rgba(28,30,44,.08)}
.xsheet:last-child{border-bottom:0}
.xsheet .ico{width:32px;height:32px;border-radius:8px;background:#e6f5ee;color:#1f7a4d;display:flex;align-items:center;justify-content:center;flex:0 0 32px}
.xsheet .nm{flex:1 1 auto;min-width:0;font-size:14px;font-weight:500}.xsheet .nm small{display:block;color:rgba(28,30,44,.6);font-size:12px;font-weight:400}
.xpick{display:flex;align-items:center;gap:12px;background:#eef1ff;border-radius:8px;padding:12px}
.xpick .ico{width:40px;height:40px;border-radius:8px;background:#fff;display:flex;align-items:center;justify-content:center;color:#1B7F3B;flex:0 0 40px;font-weight:700;font-size:11px}
.xseg{display:inline-flex;background:#eeeef1;border-radius:999px;padding:3px;margin:0 auto}
.xseg button{border:0;background:none;padding:7px 18px;border-radius:999px;font:inherit;font-size:14px;cursor:pointer;color:#424564}
.xseg button.on{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.18);color:#1c1e2c;font-weight:700}
.xmk{display:inline-flex;width:18px;height:18px;border-radius:50%;color:#fff;font-size:10px;font-weight:700;align-items:center;justify-content:center;margin-right:6px;vertical-align:-3px;flex:0 0 18px}
.xmk.t{background:#14B4A6}.xmk.r{background:#E0334C}
.xtbl{width:100%;border-collapse:collapse;font-size:13px}
.xtbl td{padding:6px 4px;border-bottom:1px solid rgba(28,30,44,.08);vertical-align:top}
.xtbl td:last-child{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.xtbl tr:last-child td{border-bottom:0}
.xul{border-bottom:2px dashed #14B4A6;padding-bottom:1px}.xul.r{border-bottom-color:#E0334C}
.xcard{background:#fff;border-radius:12px;border:1px solid rgba(28,30,44,.12);padding:14px 14px 12px;display:flex;flex-direction:column;gap:8px}
.xchip{display:inline-flex;align-items:center;gap:6px;padding:4px 10px 4px 5px;border-radius:8px;font-size:12px;font-weight:700;align-self:flex-start}
.xchip.t{background:#E3F6F4;color:#0E8F86}.xchip.r{background:#FDE7EA;color:#C62839}.xchip.g{background:#eeeef1;color:#424564;padding-left:10px}
.xchip .xmk{margin:0}
.xq{border-left:3px solid #BDBDBD;padding-left:8px;color:rgba(28,30,44,.6);font-size:12px;line-height:1.5;margin:0}
.xcard p{margin:0;font-size:14px;line-height:1.7}
.xcard .ask{align-self:flex-end;color:#395ad2;font-size:12px;display:inline-flex;align-items:center;gap:4px}
.xhide{display:none!important}
"""

def _xfile(S, name, kind, meta, role=None):
    return (f'<div class="xfile"><span class="fi {kind}">{kind.upper()}</span><span class="nm">{name}<small>{meta}</small></span>'
            f'<span class="ticon sm">{mi("close", 16)}</span></div>')

def x_assign(S, L):
    """ClassAssignmentPage as the code renders it for an admin (the PM's screenshot, 8 Oct: no class cards; the class name and
    subject chip as the header, the New button at the top of the assignment column, the detail beside it) — with
    CreateAssignmentDialog open on top (Title, Subject, Your message, the rubric section: question
    overview, upload, rubric content, Generate by AI, due date). The least-effort additions are marked
    NEW: .xlsx / .pptx accepted, Generate by AI making the rubric out of the uploaded question (PM, 8 Oct: no role per file).
    Create does what the page's create handler does in the code (PM, 8 Oct): the "Created successfully"
    snackbar, the dialog closes, the list is refetched and the new assignment is selected, so the detail
    panel shows it — question overview, attached files, rubric content, and the Analysis cards at zero."""
    ro = ' style="background:#FAFAFA"'
    new = f'<span class="xnew">{S["x_new_chip"]}</span>'
    cls = "".join(f'<div class="xcl{" on" if i == 0 else ""}"><b>{n}</b><span>{m}</span></div>' for i, (n, m) in enumerate(S["x_classes"]))
    def row(i, t, st, due, kind, cls):
        lbl, tone = S["x_st"][st]
        return f'<div class="{cls}"><span class="lm-type" style="width:28px;height:28px;flex:0 0 28px">{mi("rateReview", 14)}</span><span class="t">{t}<small>{kind} ・ {due}</small></span><span class="tchip {tone}">{lbl}</span></div>'
    a0, a1, a2 = S["x_asg_list"]
    asg = row(0, *a0, cls="xai {{on0}}")
    asg += f'<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}">' + row(1, a1[0], "draft", S["x_det_created"].split(" ・ ")[-1].split(" · ")[-1], a1[3], cls="xai on") + "</sc-if>"
    asg += row(2, *a2, cls="xai")
    dt, dsub, dfiles = S["x_det_sel"]
    stats = "".join(f'<span class="tchip">{x}</span>' for x in S["x_det_stats"])
    files = "".join(_xfile(S, *f) for f in S["x_files"])
    rub = S["x_f_rub_v"].replace("\n", "<br>")
    dialog = f'''<sc-if value="{{{{dlgOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim"><div class="dlg" style="max-width:900px">
    <div class="dlg-head"><h2>{S["x_dlg_h"]}</h2><button class="ticon" onClick="{{{{closeDlg}}}}" aria-label="{S["x_cancel"]}">{mi("close", 22)}</button></div>
    <div class="dlg-body" style="gap:18px">
      <div style="display:grid;grid-template-columns:1fr 240px;gap:16px">{field(S["x_f_title"], S["x_f_title_v"], required=True)}{field(S["x_f_subject"], S["x_f_subject_v"], required=True, icon="expandMore")}</div>
      <div>{field(S["x_f_msg"], S["x_f_msg_v"], area=True)}<span class="helper">{S["x_f_msg_help"]}</span></div>
      <div style="display:flex;align-items:center;gap:6px;margin:-4px 0 -8px"><b style="font-size:14px;font-weight:500">{S["x_rub_sec"]}</b><span class="ticon sm">{mi("expandLess", 20)}</span></div>
      {field(S["x_f_qov"], S["x_f_qov_v"], area=True)}
      <div class="xf">
        <b style="font-size:14px;font-weight:500">{S["x_f_up"]}{new}</b>
        <div class="tdrop">{mi("cloudUp", 22)}{S["x_f_drop"]} <a href="#">{S["x_f_browse"]}</a><span style="color:#757575;font-weight:400;margin-left:auto">{S["x_f_types"]}</span></div>
        {files}
        <span class="helper" style="margin:0">{S["x_role_help"]}</span>
      </div>
      <div>{field(S["x_f_rub"], rub, area=True)}<div style="display:flex;align-items:center;gap:10px;margin-top:8px"><span class="tbtn sm" style="color:#2196F3">{mi("spark", 16)}{S["x_gen"]}</span><span class="helper" style="margin:0">{S["x_gen_hint"]}{new}</span></div></div>
      {field(S["x_due"], f'<span class="num">{S["x_due_v"]}</span>', icon="calendar")}
    </div>
    <div class="dlg-foot"><button class="tbtn" onClick="{{{{closeDlg}}}}">{S["x_cancel"]}</button><button class="tbtn contained" onClick="{{{{doCreate}}}}">{S["x_create"]}</button></div>
  </div></div></sc-if>
<sc-if value="{{{{snack}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack">{mi("checkCircle", 18, "#fff")}<span style="margin-left:8px">{S["x_snack_created"]}</span><button class="ticon sm" style="color:#fff;margin-left:12px" onClick="{{{{hideSnack}}}}" aria-label="close">{mi("close", 16)}</button></div></sc-if>'''
    # the detail as the page renders it (the PM's screenshot, 8 Oct): title + subject chip, the edit pencil, Open / Close,
    # the auto-close line when published, Question overview, Attached files, Rubric Content with View Less, the Analysis cards
    def detail(title, subj, published, due, qov, files, rub, an_rows):
        flinks = "".join(f'<span class="xlink">{mi("description", 16)}{n}</span>' for n in files)
        an = "".join(f'<div class="c"><div class="h">{mi(ic_, 18)}{lbl}<span class="n num">{n}</span></div><small>{d}</small></div>' for ic_, lbl, n, d in an_rows)
        dueline = f'<div style="display:flex;justify-content:flex-end;margin-top:12px"><span class="helper num" style="margin:0">{S["x_auto_close"]}: {due}</span></div>' if published else ""
        act = S["x_det_close"] if published else S["x_det_open"]
        return f'''<div style="padding:28px 32px 20px"><div class="xhead"><h2>{title}</h2><span class="tchip">{subj}</span><div style="margin-left:auto;display:flex;gap:16px;align-items:center"><span class="tbtn sm outlined" style="min-width:0;padding:4px 8px">{mi("edit", 18)}</span><span class="tbtn contained sm">{act}</span></div></div>{dueline}</div>
      <div style="height:1px;background:#E0E0E0"></div>
      <div style="padding:8px 32px 40px;display:flex;flex-direction:column;gap:22px">
        <div class="xsec"><h4>{S["x_f_qov"]}</h4><p>{qov}</p></div>
        <div class="xsec"><h4>{S["x_det_files"]}</h4><div>{flinks}</div></div>
        <div class="xsec"><h4>{S["x_f_rub"]}</h4><p>{rub}</p><a href="#" class="xlink" style="margin-left:auto">{S["x_view_less"]}</a></div>
        <div class="xsec"><h4 style="font-size:16px">{S["x_an_h"]}</h4><div class="xan">{an}</div></div>
      </div>'''
    # the selected assignment before Create: Session 8, published, with real counts
    s8_files = [f.strip() for f in dfiles.replace("・", "·").split("·")]
    s8_an = [(ic_, lbl, n, d) for (ic_, lbl, _, d), n in zip(S["x_an"], ("118 / 150", "203", "64 / 150"))]
    s8_an = [(ic_, lbl, n, d.replace("0 / 150", n).replace("0 of 150", n.replace(" / ", " of ")).replace("150人のうち0人", "150人のうち" + n.split(" / ")[0] + "人")) for ic_, lbl, n, d in s8_an]
    det_old = detail(dt, S["x_cls_subj"], True, S["x_det_sel"][1].split("期限 ")[-1].split("due ")[-1], S["x_s8_qov"], s8_files, S["x_det_rub_v"], s8_an)
    det_new = detail(S["x_f_title_v"], S["x_f_subject_v"], False, "", S["x_f_qov_v"], [n for n, *_ in S["x_files"]], S["x_f_rub_v"], S["x_an"])
    # the list as AssignmentItemCard draws it: name + status dot (green = published, grey = draft, red = past due)
    dots = {"open": "published", "draft": "draft", "closed": "due"}
    def card(t, st, cls): return f'<div class="{cls}"><span style="flex:1;min-width:0">{t}</span><span class="xdot {dots[st]}"></span></div>'
    a0, a1, a2 = S["x_asg_list"]
    asg = card(a0[0], a0[1], "xai {{on0}}") + f'<sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}">{card(a1[0], "draft", "xai on")}</sc-if>' + card(a2[0], a2[1], "xai")
    body = f'<style>{X_CSS}</style>' + tnav(S, "ai") + f'''<div class="tmain">
<div class="tscroll">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px"><div class="xhead"><h2>{S["x_cls_name"]}</h2><span class="tchip">{S["x_cls_subj"]}</span></div><div class="tright">{lang_toggle(S, "X-Assign")}<span class="testing">{S["t_testing"]}</span></div></div>
  <div class="xsplit">
    <div style="display:flex;flex-direction:column;gap:16px;padding:16px 16px 16px 0"><button class="xnewbtn" onClick="{{{{openDlg}}}}">{mi("add", 18)}{S["x_new"]}</button><div class="xasg">{asg}</div></div>
    <div class="vd"></div>
    <div><sc-if value="{{{{notCreated}}}}" hint-placeholder-val="{{{{true}}}}">{det_old}</sc-if><sc-if value="{{{{created}}}}" hint-placeholder-val="{{{{false}}}}">{det_new}</sc-if></div>
  </div>
</div>
{dialog}
</div>'''
    logic = """state = { dlg: false, created: false, snack: false };
  renderVals() { const c = this.state.created; return { dlgOpen: this.state.dlg, notCreated: !c, created: c, snack: this.state.snack, on0: c ? "" : "on",
    openDlg: () => this.setState({ dlg: true, snack: false }), closeDlg: () => this.setState({ dlg: false }), doCreate: () => this.setState({ dlg: false, created: true, snack: true }), hideSnack: () => this.setState({ snack: false }) }; }"""
    return tpage(S, "X-Assign", S["x_titles"]["assign"], body, logic=logic)

def x_upload(S, L):
    """The feedback snap's input with a file: the assignment, Take a photo / Choose a file (NEW), the
    chosen workbook with its sheets all read, Get AI feedback, and the note on the final submission."""
    sheets = "".join(f'<div class="xsheet"><span class="ico">{ic("table", 18)}</span><span class="nm">{n}<small>{rng}</small></span><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12, "#1f7a4d", 2.6)}{S["x_up_read"]}</span></div>' for n, rng in S["x_up_sheets"])
    body = f'<style>{X_CSS}</style>' + mheader(S, "X-Upload", S["x_up_title"], back_href=fn("M-Main", L)) + f'''
<div class="mbody" style="padding-bottom:120px">
  <div class="mcard" style="gap:4px">
    <p class="cap">{S["x_up_asg_lbl"]} {ic("down", 14)}</p>
    <p class="sub1">{S["x_up_asg"]}</p>
    <p class="cap">{S["x_up_due"]}</p>
  </div>
  <div class="mcard">
    <p class="sub1" style="font-size:14px">{S["x_up_h"]}</p>
    <p class="cap">{S["x_up_sub"]}</p>
    <div style="display:flex;gap:10px">
      <span class="qopt">{ic("camera", 28)}{S["x_up_camera"]}</span>
      <span class="qopt pri" style="position:relative">{ic("file", 28)}{S["x_up_file"]}<span class="xnew" style="position:absolute;top:8px;right:8px;margin:0">{S["x_new_chip"]}</span></span>
    </div>
    <p class="cap">{S["x_up_types"]}</p>
  </div>
  <div class="mcard" style="gap:8px">
    <div class="xpick"><span class="ico">XLSX</span><span style="min-width:0;flex:1 1 auto"><b style="font-size:14px;display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">{S["x_up_picked"]}</b><span class="cap">{S["x_up_picked_meta"]}</span></span>{ic("x", 18, "rgba(28,30,44,.6)")}</div>
    <p class="sub1" style="font-size:14px;margin-top:4px">{S["x_up_sheets_h"]}</p>
    <div>{sheets}</div>
    <p class="cap">{S["x_up_prev"]}</p>
  </div>
  <p class="cap" style="line-height:18px;padding:0 4px">{S["x_up_note"]}</p>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:12px 16px 24px;z-index:20">
  <a class="mbtn primary" href="{fn("X-Feedback", L)}">{ic("sparkle", 18, "#fff")}{S["x_up_btn"]}</a>
</div>'''
    return mpage(S, "X-Upload", S["x_titles"]["upload"], body)

def x_feedback(S, L):
    """The AI Feedback page as the app has it (PM screenshots, 6 Oct), for an Excel submission — simplified for
    the trial (PM, 8 Oct: one week to go; showing the sheets accurately costs dev and evaluation effort). The
    Extracted text tab stays but shows only the workbook and its sheet names (the list X2 already draws) — no
    table renderer, no cell markers to place or evaluate. The Feedback tab is the app's own: the Summary (the
    Gem's praise → question → steps, 400–600 characters) and one numbered card per point, teal for a match
    with the model answer, red for a gap, each naming the sheet and cell in words."""
    a, b = S["x_fb_seg"]
    sheets = "".join(f'<div class="xsheet"><span class="ico">{ic("table", 18)}</span><span class="nm">{n}<small>{rng}</small></span><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12, "#1f7a4d", 2.6)}{S["x_up_read"]}</span></div>' for n, rng in S["x_up_sheets"])
    text = f'<div class="mcard" style="gap:8px;padding:12px 14px"><div style="display:flex;align-items:center;gap:8px"><span class="xsheet" style="padding:0;border:0"><span class="ico">{ic("file", 18)}</span></span><div><b style="font-size:14px">{S["x_up_picked"]}</b><p class="cap">{S["x_up_picked_meta"]}</p></div></div><p class="sub1" style="font-size:14px">{S["x_up_sheets_h"]}</p>{sheets}</div>'
    cards = f'<div class="xcard"><span class="xchip g">{S["x_fb_summary_lbl"]}</span><p>{S["x_fb_summary"]}</p><span class="ask">{ic("sparkle", 14)}{S["x_fb_ask"]}</span></div>'
    cards += "".join(f'<div class="xcard"><span class="xchip {t}"><span class="xmk {t}">{i + 1}</span>{lbl}</span><blockquote class="xq">{sheet} ・ {q}</blockquote><p>{c}</p><span class="ask">{ic("sparkle", 14)}{S["x_fb_ask"]}</span></div>' for i, (t, lbl, sheet, q, c) in enumerate(S["x_fb_cards"]))
    body = f'<style>{X_CSS}</style>' + mheader(S, "X-Feedback", S["x_fb_title"], back_href=fn("X-Upload", L)) + f'''
<div class="mbody" style="padding-bottom:100px;background:#f7f8fc">
  <div class="mcard" style="gap:4px;padding:12px 16px"><p class="cap">{S["x_up_asg_lbl"]} {ic("down", 14)}</p><p class="sub1">{S["x_up_asg"]}</p><p class="cap">{S["x_fb_ver"]}</p></div>
  <div style="display:flex;justify-content:center"><div class="xseg"><button class="{{{{segT}}}}" onClick="{{{{toT}}}}">{a}</button><button class="{{{{segF}}}}" onClick="{{{{toF}}}}">{b}</button></div></div>
  <div class="{{{{showT}}}}" style="display:flex;flex-direction:column;gap:12px">{text}</div>
  <div class="{{{{showF}}}}" style="display:flex;flex-direction:column;gap:12px">{cards}</div>
</div>
<!-- Mark as Complete (the AI Tutor Assignment's own action) was the footer here and was removed (PM, 3 Nov: the actual submission is the real signal); the link to the next version took its place (PM, 3 Nov) -->
<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-top:1px solid rgba(28,30,44,.12);padding:10px 16px 22px;z-index:20">
  <a class="mbtn neutral" href="{fn("X-Upload", L)}">{ic("upload", 18)}{S["x_fb_refix"]}</a>
</div>'''
    logic = """state = { seg: "fb" };
  renderVals() { const s = this.state.seg; return { segT: s === "text" ? "on" : "", segF: s === "fb" ? "on" : "", showT: s === "text" ? "" : "xhide", showF: s === "fb" ? "" : "xhide",
    toT: () => this.setState({ seg: "text" }), toF: () => this.setState({ seg: "fb" }) }; }"""
    return mpage(S, "X-Feedback", S["x_titles"]["fb"], body, logic=logic)

def x_sheets(S):
    return "".join(f'<div class="xsheet"><span class="ico">{ic("table", 18)}</span><span class="nm">{n}<small>{rng}</small></span><span class="chip done" style="height:22px;font-size:11px">{ic("check", 12, "#1f7a4d", 2.6)}{S["x_up_read"]}</span></div>' for n, rng in S["x_up_sheets"])

def x_upload_pc(S, L):
    """X2 on the learner web (PC) — asked for on the X3 board, 3 Nov; PRD C9.1 makes PC web submission a Must
    for universities. Same flow as the app: the assignment, choose a file (no camera on PC), the workbook with
    every sheet read, Get AI feedback, the note on the final submission."""
    body = f'<style>{X_CSS}</style>' + header(S, "X-UploadPC", S["x_pc_up_title"], crumb=S["x_pc_crumb"], back_href=fn("Main", L)) + f'''
<div class="body"><div class="col">
  <div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:6px">
    <p class="cap">{S["x_up_asg_lbl"]}</p><h2 class="h3">{S["x_up_asg"]}</h2><p class="cap">{S["x_up_due"]}</p>
  </div>
  <div class="card" style="padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between"><p class="sub1">{S["x_up_h"]}</p><span class="cap">{S["x_up_types"]}</span></div>
    <sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{false}}}}">
      <div class="drop">
        <span style="width:56px;height:56px;border-radius:50%;background:#eef1ff;display:flex;align-items:center;justify-content:center;color:#395ad2">{ic("upload",28)}</span>
        <p class="b1" style="font-weight:700">{S["x_pc_drop"]}</p>
        <p class="b2 muted" style="max-width:520px;text-align:center">{S["x_pc_drop_s"]}</p>
        <button class="btn neutral" onClick="{{{{pick}}}}">{ic("file",18)}{S["x_up_file"]}<span class="xnew">{S["x_new_chip"]}</span></button>
      </div>
    </sc-if>
    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{true}}}}">
      <div class="xpick"><span class="ico">XLSX</span><span style="min-width:0;flex:1 1 auto"><b style="font-size:14px;display:block">{S["x_up_picked"]}</b><span class="cap">{S["x_up_picked_meta"]}</span></span><button class="ibtn" style="border:0" onClick="{{{{clear}}}}" aria-label="{S["x_pc_remove"]}">{ic("x",20)}</button></div>
      <p class="sub1" style="font-size:14px">{S["x_up_sheets_h"]}</p>
      <div>{x_sheets(S)}</div>
      <p class="cap">{S["x_up_prev"]}</p>
    </sc-if>
  </div>
  <div class="card" style="padding:16px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px">
    <span class="cap" style="max-width:720px;line-height:18px">{S["x_up_note"]}</span>
    <sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{false}}}}"><span class="btn dis">{ic("sparkle",18,"rgba(28,30,44,.38)")}{S["x_up_btn"]}</span></sc-if>
    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{true}}}}"><a class="btn primary" href="{fn("X-FeedbackPC", L)}">{ic("sparkle",18,"#fff")}{S["x_up_btn"]}</a></sc-if>
  </div>
</div></div>'''
    logic = """state = { picked: true };
  renderVals() { return { picked: this.state.picked, empty: !this.state.picked, pick: () => this.setState({ picked: true }), clear: () => this.setState({ picked: false }) }; }"""
    return page(S, S["x_titles"]["upload"] + " (PC)", body, logic)

def x_feedback_pc(S, L):
    """X3 on the learner web (PC): the two tabs of the phone become two panes — Extracted text (the workbook
    and its sheet names, nothing more) on the left, the Feedback (Summary + cards) on the right; Mark as
    Complete at the bottom. Same content and the same simplification as the phone."""
    a, b = S["x_fb_seg"]
    cards = f'<div class="xcard"><span class="xchip g">{S["x_fb_summary_lbl"]}</span><p>{S["x_fb_summary"]}</p><span class="ask">{ic("sparkle", 14)}{S["x_fb_ask"]}</span></div>'
    cards += "".join(f'<div class="xcard"><span class="xchip {t}"><span class="xmk {t}">{i + 1}</span>{lbl}</span><blockquote class="xq">{sheet} ・ {q}</blockquote><p>{c}</p><span class="ask">{ic("sparkle", 14)}{S["x_fb_ask"]}</span></div>' for i, (t, lbl, sheet, q, c) in enumerate(S["x_fb_cards"]))
    body = f'<style>{X_CSS}</style>' + header(S, "X-FeedbackPC", S["x_pc_fb_title"], crumb=S["x_pc_crumb"], back_href=fn("X-UploadPC", L)) + f'''
<div class="body" style="display:flex;flex-direction:column;gap:16px;overflow:hidden">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex:0 0 auto">
    <div><p class="cap">{S["x_up_asg_lbl"]}</p><h2 class="h3">{S["x_up_asg"]}</h2><p class="cap">{S["x_fb_ver"]}</p></div>
    <!-- Mark as Complete removed (PM, 3 Nov: the actual submission is the real signal); the link to the next version took its place (PM, 3 Nov) -->
    <a class="btn neutral" href="{fn("X-UploadPC", L)}">{ic("upload", 18)}{S["x_fb_refix"]}</a>
  </div>
  <div style="display:grid;grid-template-columns:400px minmax(0,1fr);gap:16px;flex:1 1 auto;min-height:0">
    <div class="pane"><div class="pane-h"><p class="sub1">{a}</p></div><div class="pane-b" style="display:flex;flex-direction:column;gap:10px">
      <div style="display:flex;align-items:center;gap:8px"><span class="ico" style="width:34px;height:34px;border-radius:6px;background:#E8F5E9;color:#1B7F3B;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;flex:0 0 34px">XLSX</span><div><b style="font-size:14px">{S["x_up_picked"]}</b><p class="cap">{S["x_up_picked_meta"]}</p></div></div>
      <p class="sub1" style="font-size:14px">{S["x_up_sheets_h"]}</p>{x_sheets(S)}
    </div></div>
    <div class="pane"><div class="pane-h"><p class="sub1">{b}</p></div><div class="pane-b" style="display:flex;flex-direction:column;gap:12px;background:#f7f8fc">{cards}</div></div>
  </div>
</div>'''
    return page(S, S["x_titles"]["fb"] + " (PC)", body)

XSCREENS = ["X-Assign", "X-Upload", "X-Feedback", "X-UploadPC", "X-FeedbackPC"]
XBUILDERS = {"X-Assign": x_assign, "X-Upload": x_upload, "X-Feedback": x_feedback, "X-UploadPC": x_upload_pc, "X-FeedbackPC": x_feedback_pc}
# the learner-web twins (3 Nov, asked for on X3): the device toggle switches between the phone and the PC version
TO_PC["X-Upload"] = "X-UploadPC"; TO_PC["X-Feedback"] = "X-FeedbackPC"
TO_MOBILE["X-UploadPC"] = "X-Upload"; TO_MOBILE["X-FeedbackPC"] = "X-Feedback"

# ===== TEACHER-ONLY IMPORT and ASK-BACK DIALOGUE (3 Nov) — the two engine modes the PM assigned to AI Feedback =====
def t_import(S, L):
    """Teacher-only mode (PRD A2 / C2, 3 Nov; DLSC spec F1): staff bulk-upload the reports exported from the
    external LMS — a ZIP of PDF / Word or an XLSX / CSV keyed by the external ID — into a named batch; names
    are dropped on import; the AI check auto-starts and the batch lands on Submission Grading by return due date.
    Reuses the AI Grading import page's layout (G4)."""
    files = "".join(f'<div class="titem"><span class="fi" style="width:32px;height:32px;border-radius:4px;background:#E3F2FD;color:#0B79D0;display:inline-flex;align-items:center;justify-content:center">{mi("description", 18)}</span><span style="flex:1">{n}<span class="cell-muted" style="display:block;font-size:12px">{m}</span></span><span class="tchip published" style="height:22px">{mi("checkCircle", 12, "#1B7F3B")}100%</span></div>' for n, m in S["t_imp_files"])
    maprows = "".join(f'<tr><td>{a}</td><td><span class="num cell-muted">{b}</span></td><td><span class="tchip{" filled" if c in ("必須", "required") else ""}" style="height:22px">{c}</span></td></tr>' for a, b, c in S["t_imp_map"])
    counts = "".join(f'<div><span class="cell-muted" style="font-size:12px">{k}</span><b style="display:block;font-size:24px;font-weight:500">{v}</b></div>' for k, v in S["t_imp_counts"])
    body = tnav(S, "course") + f"""<div class="tmain">
<div class="tscroll" style="padding-bottom:20px">
  {tcrumbs(S, "T-Import", [(S["t_course"], "#"), (S["t_toreview"], tfn("T-Queue", L)), (S["t_imp_h"], None)])}
  <div class="tphead"><h1>{S["t_imp_h"]}</h1><div class="acts"></div></div>
  <div style="display:flex;flex-direction:column;gap:16px;max-width:1040px">
    <p class="helper" style="margin:-8px 0 0">{S["t_imp_sub"]}</p>
    <div class="tpaper"><div class="pb" style="display:flex;flex-direction:column;gap:14px">
      {field(S["t_imp_batch"], S["t_imp_batch_v"], required=True)}
      <div class="tdrop">{mi("cloudUp", 22)}{S["t_imp_drop"]}</div>
      <div>{files}</div>
      <div class="alert warn">{mi("info", 20, "#ED6C02")}<span>{S["t_imp_unread"]}</span></div>
    </div></div>
    <div class="tpaper"><div class="ph"><h3>{S["t_imp_map_h"]}</h3></div>
      <div class="table-scroll"><table class="m"><tbody>{maprows}</tbody></table></div>
      <div class="pb"><div class="alert info">{mi("info", 20, "#2196F3")}<span>{S["t_imp_anon"]}</span></div></div></div>
    <div class="tpaper"><div class="pb" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">{counts}</div>
      <div class="pb" style="padding-top:0"><span class="helper" style="margin:0">{mi("spark", 14)} {S["t_imp_auto"]}</span></div></div>
    <div style="display:flex;justify-content:flex-end;gap:8px"><a class="tbtn" href="{tfn("T-Queue", L)}">{S["t_cancel"]}</a><a class="tbtn contained" href="{tfn("T-Queue", L)}">{mi("spark", 18)}{S["t_imp_start"]}</a></div>
  </div>
</div>
</div>"""
    return tpage(S, "T-Import", S["t_imp_h"], body)
TSCREENS.append("T-Import"); TBUILDERS["T-Import"] = t_import

# ===== AI TUTOR QUESTION DETAIL (27 Nov, PM: draw production's separate detail page as its own board and link to it).
# Production's thread page behind the Created At link of the chat history (ai_dashboard/<id>/show?studentId=…):
# AIDashboardDetailGeneralInfo, then QuestionTabPanel — the item overview and the AI response. The layout below is
# drawn from those component names and from the 20 Nov bug report on this page (explanation cards with a heading
# each, formulas on their own lines); the production source was not available, so spacing and labels are inferred. =====
AQ_JA = dict(
    aq_title="BO — AIチューター 質問詳細", aq_at="2026/11/13 21:08", aq_prev="前へ", aq_next="次へ",
    aq_info=[("生徒名", "山田 花子"), ("レンズ", "数学"), ("作成日時", "2026/11/13 21:08")],
    aq_ov_l="アイテムの概要", aq_ov="相関係数 r の意味と、外れ値があるときの解釈についての問題です。",
    aq_tab="質問", aq_q_ov="概要", aq_resp_h="AIの回答", aq_modes=("ヒント", "解答"), aq_hint="ヒント", aq_step="ステップ", aq_final="最終的な答え",
    aq_chat_h="この質問でのチャット", aq_chat_none="この質問ではチャットはありません", aq_stu="生徒", aq_ai="AIチューター",
    # one snap, six snapped questions: (overview, hints, solution steps, final answer, chat [(student, AI)])
    aq_qs=[
        ("この問題は、人口密度 x と1人あたり県民所得 y の散布図から、2つの量の関係の向きを読み取るものです。",
         ["散布図では、点の集まり全体の傾きを見ます。", "点が右に行くほど上がっているか、下がっているかを確かめましょう。", "右上がりは、どちらの向きの関係を表しますか？"],
         ["まず、点の集まり全体が右上がりか右下がりかを見ます。", "点は右に行くほど上に集まっています。", "右上がりなので、正の関係です。"],
         "正の関係（人口密度が高い県ほど県民所得が高い傾向）",
         [("点がばらついていても「正の関係」と言っていいんですか？", "はい。ばらつきは関係の強さに関わり、向きは全体の傾きで決まります。全体として右上がりなら正の関係です。")]),
        ("この問題は、偏差の積和 1,842,300、Sx = 1,120、Sy = 2,641 から相関係数 r を計算するものです。",
         ["相関係数は、偏差の積和を2つの値の積で割って求めます。", "まず分母の 1,120 × 2,641 を計算しましょう。", "分子を分母で割ると、いくつになりますか？"],
         ["相関係数の式に与えられた値を代入します：r = 1,842,300 ÷ (1,120 × 2,641)", "分母を計算します：1,120 × 2,641 = 2,957,920", "割り算をします：1,842,300 ÷ 2,957,920 ≈ 0.62"],
         "r ≈ 0.62",
         [("小数第何位まで書けばいいですか？", "指定がなければ小数第2位までで十分です。この問題では 0.62 と書きましょう。"),
          ("Excel ではどう確かめられますか？", "CORREL 関数に x と y の範囲を指定すると、同じ値になるか確かめられます。")]),
        ("この問題は、相関係数 r = 0.62 が何を意味するかを説明するものです。",
         ["相関係数は、符号と大きさの2つを読みます。", "符号が正のとき、2つの量はどのように動きますか？", "0.62 という大きさは、弱い・中程度・強いのどれに近いでしょうか？"],
         ["符号を読みます。正なので、一方が大きいほど他方も大きい傾向です。", "大きさを読みます。0.62 は中程度からやや強い関係です。", "2つを合わせて文にします。"],
         "正の、中程度からやや強い直線的な関係",
         [("0.62 なら「強い相関」と書いていいですか？", "目安では 0.4〜0.7 は「中程度」、0.7 以上を「強い」とすることが多いです。この授業の資料の区分に合わせて書きましょう。")]),
        ("この問題は、東京都を除くと r = 0.41 になることを踏まえ、どちらの値で解釈すべきかを理由とともに述べるものです。",
         ["1点が値を大きく動かしているときは、その点を含めた場合と除いた場合を並べます。", "0.62 と 0.41 の差は、どの県によって生まれていますか？", "多くの県に当てはまる関係を表しているのは、どちらの値でしょうか？"],
         ["2つの値を並べます：47都道府県では r = 0.62、東京都を除く46では r = 0.41", "差は東京都1点によるものです。東京都は x も y も他県から大きく離れています。", "両方の値を示したうえで、解釈は東京都を除いた値を基準にします。"],
         "両方を示し、解釈は r = 0.41 を基準にする。0.62 は外れ値である東京都に大きく依存しているため。",
         [("外れ値は消してしまっていいんですか？", "消すのではなく、含めた場合と除いた場合の両方を示します。除く理由も一文添えてください。"),
          ("東京だけでなぜこんなに変わるんですか？", "東京都は x も y も平均から大きく離れているので、偏差の積が非常に大きくなり、r の分子をほぼ1点で押し上げます。")]),
        ("この問題は、この結果から「人口密度が高いと所得が上がる」と言えるかどうかを判断するものです。",
         ["相関と因果は同じではありません。", "相関係数が示すのは、2つの量が一緒に動くことだけです。", "このデータだけで、どちらが原因かを確かめられますか？"],
         ["相関係数は、2つの量が一緒に動く程度を表します。", "原因と結果の向きは、相関係数からは分かりません。", "したがって、このデータだけでは因果を結論できません。"],
         "言えない。このデータからは因果の向きを判断できない。",
         [("じゃあ何が言えるんですか？", "「正の相関がある」までです。何が原因になりうるか、あなたのデータで確かめられることは何でしょう？")]),
        ("この問題は、人口密度と県民所得の両方に影響しそうな第三の変数を1つ挙げるものです。",
         ["第三の変数とは、2つの量の両方を動かす別の要因です。", "人口密度が高い県に共通する特徴を考えてみましょう。", "その特徴は、所得にも影響しそうですか？"],
         ["人口密度が高い県の特徴を挙げます（例：第三次産業の割合が高い）。", "その特徴が所得にも影響するかを考えます。", "両方に影響するものを第三の変数として挙げます。"],
         "例：産業構成（第三次産業の割合）、高齢化率",
         [("1つだけ書けば足りますか？", "問題は1つと指定しているので1つで足ります。なぜ両方に影響するのかを一文添えると、より良い答えになります。")]),
    ],
)
AQ_EN = dict(
    aq_title="BO — AI Tutor question detail", aq_at="2026/11/13, 21:08", aq_prev="Previous", aq_next="Next",
    aq_info=[("Student Name", "Hanako Yamada"), ("Lens", "Math"), ("Created On", "2026/11/13, 21:08")],
    aq_ov_l="Item Overview", aq_ov="These questions ask what the correlation coefficient r means and how to read it when there is an outlier.",
    aq_tab="Question", aq_q_ov="Overview", aq_resp_h="AI Response", aq_modes=("Hint", "Solution"), aq_hint="Hint", aq_step="Step", aq_final="Final Answer",
    aq_chat_h="Chat on this question", aq_chat_none="No chat on this question", aq_stu="Student", aq_ai="AI Tutor",
    aq_qs=[
        ("This question asks you to read the direction of the relationship between population density x and per-capita prefectural income y from a scatter plot.",
         ["On a scatter plot, look at the overall slope of the cloud of points.", "Check whether the points go up or down as you move to the right.", "Which direction of relationship does a rise to the right show?"],
         ["First, see whether the cloud of points rises or falls to the right.", "The points sit higher as you move to the right.", "It rises to the right, so the relationship is positive."],
         "A positive relationship: prefectures with higher density tend to have higher income.",
         [("Can I still call it positive when the points are scattered?", "Yes. The scatter tells you how strong the relationship is; the overall slope tells you its direction. If the cloud rises to the right, it is positive.")]),
        ("This question asks you to calculate the correlation coefficient r from the sum of products of deviations 1,842,300, Sx = 1,120 and Sy = 2,641.",
         ["The correlation coefficient is the sum of products of deviations divided by the product of the two values.", "Start with the denominator, 1,120 × 2,641.", "What do you get when you divide the numerator by the denominator?"],
         ["Put the given values into the formula: r = 1,842,300 ÷ (1,120 × 2,641)", "Calculate the denominator: 1,120 × 2,641 = 2,957,920", "Divide: 1,842,300 ÷ 2,957,920 ≈ 0.62"],
         "r ≈ 0.62",
         [("How many decimal places should I give?", "Two is enough unless the question says otherwise. Write 0.62 here."),
          ("How can I check this in Excel?", "Give the CORREL function the x range and the y range and see whether you get the same value.")]),
        ("This question asks you to explain what a correlation coefficient of r = 0.62 means.",
         ["Read two things from a correlation coefficient: its sign and its size.", "When the sign is positive, how do the two quantities move?", "Is a size of 0.62 closer to weak, moderate or strong?"],
         ["Read the sign. It is positive, so as one grows the other tends to grow.", "Read the size. 0.62 is a moderate to fairly strong relationship.", "Put the two together in one sentence."],
         "A positive, moderate to fairly strong linear relationship.",
         [("If it is 0.62, can I write \"strong correlation\"?", "A common guide calls 0.4 to 0.7 moderate and 0.7 or more strong. Use the bands in this course's material.")]),
        ("This question asks which value the interpretation should rest on, with a reason, given that r falls to 0.41 without Tokyo.",
         ["When one point moves the value a lot, set the result with it beside the result without it.", "Which prefecture produces the gap between 0.62 and 0.41?", "Which value describes the relationship that holds for most prefectures?"],
         ["Set the two values side by side: r = 0.62 for 47 prefectures, r = 0.41 for 46 without Tokyo.", "The gap comes from Tokyo alone, which is far from the others on both x and y.", "Show both values and rest the interpretation on the one without Tokyo."],
         "Show both and rest the interpretation on r = 0.41, because 0.62 depends heavily on the outlier, Tokyo.",
         [("Is it OK to just delete the outlier?", "Do not delete it. Show the result with and without it, and add one sentence on why it is set aside."),
          ("Why does Tokyo alone change it so much?", "Tokyo is far from the mean on both x and y, so its product of deviations is very large and lifts the numerator of r almost by itself.")]),
        ("This question asks whether you can conclude from this result that higher population density raises income.",
         ["Correlation and causation are not the same thing.", "A correlation coefficient shows only that two quantities move together.", "Can this data alone tell you which one is the cause?"],
         ["A correlation coefficient measures how closely two quantities move together.", "It does not show the direction of cause and effect.", "So causation cannot be concluded from this data alone."],
         "No. The direction of causation cannot be judged from this data.",
         [("Then what can I say?", "Only that there is a positive correlation. What could be a cause, and what can your data check?")]),
        ("This question asks you to name one third variable that could influence both population density and prefectural income.",
         ["A third variable is another factor that moves both quantities.", "Think of a feature that prefectures with high density have in common.", "Could that feature also affect income?"],
         ["List a feature of high-density prefectures, for example a large service sector.", "Consider whether that feature also affects income.", "Name the one that affects both as the third variable."],
         "For example, industry mix (share of the service sector) or the ageing rate.",
         [("Is one enough?", "The question asks for one, so one is enough. Add a sentence on why it would affect both and the answer is stronger.")]),
    ],
)
JA.update(AQ_JA); EN.update(AQ_EN)
JA["t_titles"]["daq"] = AQ_JA["aq_title"]; EN["t_titles"]["daq"] = AQ_EN["aq_title"]

MI["chat"] = "M4 4h16v12H5.17L4 17.17V4m0-2c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2H4zm2 10h12v2H6v-2zm0-3h12v2H6V9zm0-3h12v2H6V6z"
MI["chevLeft"] = "M15.41 7.41 14 6l-6 6 6 6 1.41-1.41L10.83 12z"
MI["chevRight"] = "M10 6 8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"
AQ_CSS = """
.aq-info{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 48px;padding:8px 28px 24px;border-bottom:1px solid #E0E0E0}
.aq-info .r{display:grid;grid-template-columns:260px minmax(0,1fr);align-items:baseline}
.aq-k{font-size:13px;color:#616161}.aq-v{font-size:15px}
.aq-ovrow{display:grid;grid-template-columns:288px minmax(0,1fr);align-items:baseline;padding:24px 0}
.aq-box{border:1px solid #BDBDBD;border-radius:4px;background:#fff}
.aq-box .tabs{margin:0;padding:0 44px;overflow:hidden}
.aq-pane{padding:20px 18px 18px}
.aq-pane h3{margin:0 0 6px;font-size:16px;font-weight:500}
.aq-pane .ovt{margin:0;font-size:15px;line-height:1.6;padding-bottom:18px;border-bottom:1px solid #E0E0E0}
.aq-resp{background:#F9F9F9;margin-top:18px;padding:18px 18px 22px}
.aq-resp .aq-hd{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:18px}
.aq-resp .aq-hd h3{margin:0}
.aq-item{margin:0 0 18px}.aq-item b{display:block;font-size:15px;font-weight:500}.aq-item span{font-size:15px;line-height:1.6}
.aq-final{font-size:17px;font-weight:500;margin:22px 0 14px}
.aq-seg{display:inline-flex;border:1px solid #BDBDBD;border-radius:4px;overflow:hidden}
.aq-seg button{border:0;background:#fff;font:inherit;font-size:14px;font-weight:500;padding:6px 18px;cursor:pointer;color:#424242}
.aq-seg button + button{border-left:1px solid #BDBDBD}
.aq-seg button.on{background:#E8F1FD;color:#1976D2;box-shadow:inset 0 0 0 1px #90BEF0}
.aq-pager{display:inline-flex;border:1px solid #BDBDBD;border-radius:4px;overflow:hidden}
.aq-pager span{display:flex;align-items:center;justify-content:center;width:46px;height:36px;color:#BDBDBD}
.aq-pager span + span{border-left:1px solid #BDBDBD;color:#1976D2;box-shadow:inset 0 0 0 1px #1976D2}
.aq-chatbox{margin-top:18px}
.aq-chat{display:flex;flex-direction:column;gap:12px;margin-top:8px;max-width:900px}
.aq-b{max-width:80%;padding:10px 14px;border-radius:12px;font-size:14px;line-height:1.7}
.aq-b .who{display:block;font-size:11px;color:#757575;margin-bottom:2px}
.aq-hide{display:none}
.aq-b.s{align-self:flex-end;background:#E8EEFB}.aq-b.a{align-self:flex-start;background:#F5F5F5}
"""

def t_dash_ai_q(S, L):
    """Production's question detail page, as the PM's screenshots of 27 Nov show it: breadcrumb AI Dashboard / time,
    the time as the title with a previous / next pager, the info rows, Item Overview, then a box with one tab per
    snapped question — Overview, and an AI Response panel with a Hint / Solution toggle (Hint 1–3; Step 1–n and
    Final Answer). Total Likes / Total Dislikes / Total Comments are left out (PM, 27 Nov: no likes or dislikes on
    the dashboard). The chat on a question, which production's page does not show, is kept under the AI Response."""
    info = "".join(f'<div class="r"><span class="aq-k">{k}</span><span class="aq-v{" num" if i == 2 else ""}">' + (f'<a class="cell-link" href="{tfn("T-DashStudent", L)}">{v}</a>' if i == 0 else v) + '</span></div>' for i, (k, v) in enumerate(S["aq_info"]))
    tab_style = "background:none;border-top:0;border-left:0;border-right:0;font:inherit;cursor:pointer"
    m_h, m_s = S["aq_modes"]
    tabs, panels = "", ""
    for i, (ov, hints, steps, final, chat_d) in enumerate(S["aq_qs"]):
        tabs += f'<button class="tab {{{{c{i}}}}}" style="{tab_style}" onClick="{{{{go{i}}}}}">{S["aq_tab"]} {i + 1}</button>'
        hint_html = "".join(f'<p class="aq-item"><b>{S["aq_hint"]} {k + 1}</b><span>{t}</span></p>' for k, t in enumerate(hints))
        sol_html = "".join(f'<p class="aq-item"><b>{S["aq_step"]} {k + 1}</b><span>{t}</span></p>' for k, t in enumerate(steps)) + f'<div class="aq-final">{S["aq_final"]}</div><p class="aq-item" style="margin:0"><span>{final}</span></p>'
        if chat_d:
            chat = '<div class="aq-chat">' + "".join(f'<div class="aq-b s"><span class="who">{S["aq_stu"]}</span>{cq}</div><div class="aq-b a"><span class="who">{S["aq_ai"]}</span>{ca}</div>' for cq, ca in chat_d) + '</div>'
        else:
            chat = f'<p class="helper" style="margin:0">{S["aq_chat_none"]}</p>'
        panels += f"""<div class="aq-pane {{{{p{i}}}}}">
        <h3>{S["aq_q_ov"]}</h3><p class="ovt">{ov}</p>
        <div class="aq-resp">
          <div class="aq-hd"><h3>{S["aq_resp_h"]}</h3><div class="aq-seg" role="group"><button class="{{{{hb}}}}" onClick="{{{{setH}}}}">{m_h}</button><button class="{{{{sb}}}}" onClick="{{{{setS}}}}">{m_s}</button></div></div>
          <div class="{{{{hp}}}}">{hint_html}</div>
          <div class="{{{{sp}}}}">{sol_html}</div>
        </div>
        <div class="aq-chatbox"><h3 style="display:flex;align-items:center;gap:6px">{mi("chat", 18)}{S["aq_chat_h"]}</h3>{chat}</div>
      </div>"""
    body = f'<style>{AD_CSS}{AQ_CSS}</style>' + tnav(S, "dash") + f"""<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "T-DashAIQ", [(S["t_dash_tabs"][3], tfn("T-DashAI", L)), (S["aq_at"], None)])}
  <div class="tphead" style="margin-bottom:28px;display:flex;align-items:center;justify-content:space-between;gap:16px"><h1 class="num">{S["aq_at"]}</h1><div class="aq-pager" role="group"><span aria-label="{S["aq_prev"]}">{mi("chevLeft", 24)}</span><span aria-label="{S["aq_next"]}">{mi("chevRight", 24)}</span></div></div>
  <div class="aq-info">{info}</div>
  <div class="aq-ovrow"><span class="aq-k">{S["aq_ov_l"]}</span><span class="aq-v">{S["aq_ov"]}</span></div>
  <div class="aq-box">
    <div class="tabs">{tabs}</div>
    {panels}
  </div>
</div>
</div>"""
    logic = """state = { t: 0, m: 0 };
  renderVals() { const v = { hb: this.state.m === 0 ? "on" : "", sb: this.state.m === 1 ? "on" : "", hp: this.state.m === 0 ? "" : "aq-hide", sp: this.state.m === 1 ? "" : "aq-hide",
      setH: () => this.setState({ m: 0 }), setS: () => this.setState({ m: 1 }) };
    for (let i = 0; i < %N%; i++) { v["c" + i] = this.state.t === i ? "on" : ""; v["p" + i] = this.state.t === i ? "" : "aq-hide"; v["go" + i] = () => this.setState({ t: i, m: 0 }); } return v; }""".replace("%N%", str(len(S["aq_qs"])))
    return tpage(S, "T-DashAIQ", S["t_titles"]["daq"], body, logic=logic)

TSCREENS.append("T-DashAIQ"); TBUILDERS["T-DashAIQ"] = t_dash_ai_q

# ===== NEW COURSE FLOW (27 Nov, PM: redraw the new course flow; Weekly AI Direction Discussion, 19 Nov).
# The syllabus tree lives INSIDE the course and replaces the Books tab; "Book" reads Syllabus (tenant label);
# a blank course starts with a manual Add syllabus; LOs are added from the tree with "Add LO" and the type picker;
# three dates per LO — start, due (soft target) and end (hard close) — stored as study plan dates and edited on this
# screen, with overrides per class and per student; every tree row shows completion, average score and the dates;
# clicking an LO lists the students with status, score and dates. Follows Moodle's conventions (dates on the
# assignment, due vs cut-off, group and user overrides). Open points of 19 Nov are in the board notes, not on screen.
NF_JA = dict(
    nf_t1="BO — コース（シラバス未作成）", nf_t2="BO — コース › シラバス", nf_t3="BO — LOの追加（コース内）", nf_t4="BO — コース › LO の生徒一覧",
    nf_tabs=["シラバス", "レッスン", "生徒", "クラス", "設定"],
    nf_empty_h="このコースにはまだシラバスがありません", nf_empty_p="シラバスは、章・トピック・LO（学習項目）をまとめたものです。新しく作るか、既存のシラバスをこのコースにひも付けてください。",
    nf_add_syl="シラバスを追加", nf_link_syl="既存のシラバスをひも付ける",
    nf_syl="地域・環境統計学 シラバス（2026）", nf_add_ch="章を追加", nf_add_tp="トピックを追加", nf_add_lo="LOを追加", nf_edit_dates="日付を編集", nf_save="保存", nf_cancel="キャンセル",
    nf_for="日付の表示対象", nf_groups=["全員", "木曜クラス", "金曜クラス"], nf_ovr="クラス別", nf_ovr_note="金曜クラスは、第7回 演習レポートの期限と終了日を1日後ろにしています。",
    nf_cols=["章 / トピック / LO", "開始日", "目標期限", "終了日", "完了", "平均点"],
    nf_dates_help="開始日：生徒に表示される日。目標期限：生徒に示す目安の締切（これ以降の提出は「遅延」）。終了日：提出を締め切る日。",
    nf_saved="日付を保存しました",
    nf_dlg_h="LOの追加", nf_dlg_general="基本情報", nf_dlg_type="LOタイプ", nf_dlg_name="LO名", nf_dlg_name_v="第8回 演習レポート", nf_dlg_desc="説明（生徒に表示）", nf_dlg_desc_v="回帰分析の結果をまとめ、傾きと決定係数の意味を説明してください。",
    nf_dlg_where="追加先", nf_dlg_where_v="第8回 回帰分析 › 8-1 単回帰分析",
    nf_course_period="コース期間", nf_course_period_v="2026/10/01 – 2027/01/29", nf_cp_start="開始日", nf_cp_end="終了日", nf_cp_sv="2026/10/01", nf_cp_ev="2027/01/29", nf_dlg_dates="日付", nf_d_start="開始日", nf_d_due="目標期限", nf_d_end="終了日",
    nf_d_start_h="この日から生徒に表示されます", nf_d_due_h="生徒に示す締切です。これ以降の提出は「遅延」と表示されます", nf_d_end_h="この日時で提出を締め切ります。空欄の場合、期限後も提出を受け付けます",
    nf_d_start_v="2026/11/13 09:00", nf_d_due_v="2026/11/20 23:59", nf_d_end_v="2026/11/22 23:59",
    nf_dlg_settings="設定", nf_sw=["先生の確認（返却前に先生が確認する）", "提出前のAIフィードバック", "採点（提出後の合計点）"],
    nf_dlg_next="確定すると、LOは非公開で作成され、教材・評価項目の設定に進みます。", nf_confirm="確定",
    nf_types=["PDF", "動画", "クイズ", "AIフィードバック", "類題演習"],
    nf_lo="第7回 演習レポート", nf_lo_crumb="シラバス", nf_edit_lo="LOを編集", nf_review="提出物を確認",
    nf_cards=[("提出済み", "24", "/ 30"), ("返却済み", "18", ""), ("平均点", "14.2", "/ 20")],
    nf_stu_cols=["生徒名", "クラス", "状態", "提出日時", "点数", "目標期限", ""],
    nf_st={"ret": ("返却済み", "published"), "wait": ("確認待ち", "wait"), "late": ("遅延提出", "wait"), "none": ("未提出", "unpublished")},
    nf_ext="延長", nf_change="この生徒の日付を変更", nf_ed_h="日付を編集", nf_ed_all="全員", nf_ed_cls="クラスごとの個別設定", nf_ed_same="全員と同じ", nf_ed_stu="生徒ごとの個別設定", nf_ed_add="生徒を追加", nf_view="見る", nf_rev="確認", nf_cls=["木曜", "金曜"],
    nf_unpub="非公開", nf_pub="公開中", nf_late="遅延",
)
NF_EN = dict(
    nf_t1="BO — Course (no syllabus yet)", nf_t2="BO — Course › Syllabus", nf_t3="BO — Add LO (inside the course)", nf_t4="BO — Course › LO students",
    nf_tabs=["Syllabus", "Lesson", "Student", "Class", "Settings"],
    nf_empty_h="This course has no syllabus yet", nf_empty_p="A syllabus holds the chapters, topics and learning objectives (LOs) of the course. Create a new one, or link an existing syllabus to this course.",
    nf_add_syl="Add syllabus", nf_link_syl="Link an existing syllabus",
    nf_syl="Regional & Environmental Statistics — Syllabus (2026)", nf_add_ch="Add chapter", nf_add_tp="Add topic", nf_add_lo="Add LO", nf_edit_dates="Edit dates", nf_save="Save", nf_cancel="Cancel",
    nf_for="Show dates for", nf_groups=["Everyone", "Thursday class", "Friday class"], nf_ovr="Class override", nf_ovr_note="The Friday class has the due and end dates of the Session 7 exercise report set one day later.",
    nf_cols=["Chapter / Topic / LO", "Start date", "Target deadline", "Due date", "Completed", "Avg. score"],
    nf_dates_help="Start date: when students see the LO. Target deadline: the date students are asked to submit by; later submissions are marked late. Due date: when submissions close.",
    nf_saved="Dates saved",
    nf_dlg_h="Add LO", nf_dlg_general="General Info", nf_dlg_type="LO Type", nf_dlg_name="LO Name", nf_dlg_name_v="Session 8 exercise report", nf_dlg_desc="Description (shown to students)", nf_dlg_desc_v="Write up your regression analysis and explain what the slope and the coefficient of determination mean.",
    nf_dlg_where="Add to", nf_dlg_where_v="Session 8 · Regression analysis › 8-1 · Simple regression",
    nf_course_period="Course period", nf_course_period_v="2026/10/01 – 2027/01/29", nf_cp_start="Start date", nf_cp_end="End date", nf_cp_sv="2026/10/01", nf_cp_ev="2027/01/29", nf_dlg_dates="Dates", nf_d_start="Start date", nf_d_due="Target deadline", nf_d_end="Due date",
    nf_d_start_h="Students see the LO from this date", nf_d_due_h="The deadline shown to students. Later submissions are marked late", nf_d_end_h="Submissions close at this time. Leave blank to keep accepting late work",
    nf_d_start_v="2026/11/13, 09:00", nf_d_due_v="2026/11/20, 23:59", nf_d_end_v="2026/11/22, 23:59",
    nf_dlg_settings="Settings", nf_sw=["Teacher review (the teacher checks before it is returned)", "AI feedback before submission", "Scoring (a total score after submission)"],
    nf_dlg_next="On Confirm the LO is created unpublished and you continue to its material and evaluation items.", nf_confirm="Confirm",
    nf_types=["PDF", "Video", "Quiz", "AI Feedback", "Similar questions practice"],
    nf_lo="Session 7 exercise report", nf_lo_crumb="Syllabus", nf_edit_lo="Edit LO", nf_review="Review submissions",
    nf_cards=[("Submitted", "24", "/ 30"), ("Returned", "18", ""), ("Avg. score", "14.2", "/ 20")],
    nf_stu_cols=["Student Name", "Class", "Status", "Submitted", "Score", "Target deadline", ""],
    nf_st={"ret": ("Returned", "published"), "wait": ("Waiting for review", "wait"), "late": ("Submitted late", "wait"), "none": ("Not submitted", "unpublished")},
    nf_ext="Extended", nf_change="Change dates for this student", nf_ed_h="Edit dates", nf_ed_all="Everyone", nf_ed_cls="Class overrides", nf_ed_same="Same as everyone", nf_ed_stu="Student overrides", nf_ed_add="Add student", nf_view="View", nf_rev="Review", nf_cls=["Thu", "Fri"],
    nf_unpub="Unpublished", nf_pub="Published", nf_late="Late",
)
JA.update(NF_JA); EN.update(NF_EN)
for _k, _t in (("nf1", "nf_t1"), ("nf2", "nf_t2"), ("nf3", "nf_t3"), ("nf4", "nf_t4")):
    JA["t_titles"][_k] = NF_JA[_t]; EN["t_titles"][_k] = NF_EN[_t]

NF_CSS = """
.nf-tree td,.nf-tree th{white-space:nowrap}
.nf-tree td.nm{white-space:normal;min-width:260px}
.nf-tree td,.nf-tree th{padding-left:12px;padding-right:12px;font-size:13px}
.nf-tree .ovc{display:block;margin-top:4px}
.nf-tree tr.nf-ch td{background:#F5F5F5;font-weight:500}
.nf-tree tr.nf-tp td.nm{padding-left:36px;font-weight:500;color:#424242}
.nf-tree tr.nf-lo td.nm{padding-left:60px}
.nf-tree .rowacts{display:inline-flex;gap:6px;margin-left:12px;vertical-align:middle}
.nf-hide{display:none}
.nf-empty{display:flex;flex-direction:column;align-items:center;gap:12px;padding:72px 24px;text-align:center}
.nf-empty h3{margin:0;font-size:18px;font-weight:500}.nf-empty p{margin:0;max-width:520px;color:#616161;line-height:1.7;font-size:14px}
.nf-dates{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.nf-kv{display:flex;gap:40px;padding:16px 20px}.nf-kv .k{font-size:12px;color:#757575;margin-bottom:4px}.nf-kv .v{font-size:15px}
"""

# start / due / end per AI Feedback LO in tree order, then (completed, of, average score) per LO in tree order
NF_FB_DATES = [("10/30 09:00", "11/06 23:59", "11/08 23:59"), ("11/06 09:00", "11/13 23:59", "11/15 23:59"), ("11/13 09:00", "11/20 23:59", "11/22 23:59")]
NF_FB_STATS = [("30", "15.8 / 20"), ("24", "14.2 / 20"), ("5", "")]
NF_OTHER_DONE = ["29", "28", "27", "27", "26", "25", "22", "21", "9", "8", "6", "4"]
NF_QUIZ_AVG = ["7.6 / 10", "7.1 / 10", "6.8 / 10"]

def nf_date(v, L):
    """'11/13 23:59' → the board's date format in each language."""
    if not v:
        return ""
    d, t = v.split(" ")
    return f"2026/{d} {t}" if L == "ja" else f"2026/{d}, {t}"

def nf_tabs(S, on=0):
    return '<div class="tabs">' + "".join(f'<span class="tab{" on" if i == on else ""}">{t}</span>' for i, t in enumerate(S["nf_tabs"])) + '</div>'

def nf_head(S, L, screen, extra_crumbs=None, period_click=False):
    crumbs = [(S["t_cm"], tfn("T-Courses", L)), (S["t_course_name"], tfn("C-Syllabus", L) if extra_crumbs else None)] + (extra_crumbs or [])
    period = (f'<span style="display:inline-flex;align-items:center;gap:6px;font-size:13px;color:#616161;margin-right:8px">{mi("calendar", 18, "#757575")}'
              f'{S["nf_course_period"]}<b class="num" style="color:#212121;font-weight:500">{S["nf_course_period_v"]}</b>'
              + (f'<button class="ticon sm" onClick="{{{{openC}}}}" aria-label="{S["nf_course_period"]}">{mi("edit", 16)}</button>' if period_click else f'<span class="ticon sm">{mi("edit", 16)}</span>') + '</span>')
    return course_head(S, L, screen, crumbs, S["t_course_name"], period + f'<span class="ticon">{mi("more", 24)}</span>')

def nf_tree(S, L, edit=False, dates=True):
    """The syllabus as a tree table: chapter → topic → LO, with start / due / end, completion and average score on
    every LO row. In edit mode the three dates are inputs. The Friday class override on one LO is shown through holes."""
    icon = {"lo": "lo", "link": "link", "flash": "flash", "fb": "rateReview", "prac": "spark", "paper": "edit"}
    dd = '<span class="dd">—</span>'
    def cell(v):
        if edit:
            return f'<input class="tinput" style="width:150px;height:34px;padding:0 8px;font-size:13px" value="{v}" placeholder="{S["t_av_ph"]}">'
        return f'<span class="num">{v}</span>' if v else dd
    trs, fbi, oi, qi = "", 0, 0, 0
    for ci, (ch, topics) in enumerate(S["t_av_rows"]):
        acts = "" if edit else f'<span class="rowacts"><span class="tbtn sm">{mi("add", 16)}{S["nf_add_tp"]}</span></span>'
        trs += f'<tr class="nf-ch"><td class="nm" colspan="{7 if dates else 4}"><span style="display:inline-flex;align-items:center;gap:6px;vertical-align:middle">{mi("expandMore", 18)}{ch}</span>{acts}</td></tr>'
        for tp, los in topics:
            add = "" if edit else f'<span class="rowacts"><a class="tbtn sm" href="{tfn("C-AddLO", L)}">{mi("add", 16)}{S["nf_add_lo"]}</a></span>'
            trs += f'<tr class="nf-tp"><td class="nm" colspan="{7 if dates else 4}">{tp}{add}</td></tr>'
            for name, kind, start, end, resub in los:
                fb = kind == "fb"
                if fb:
                    st, du, en = (nf_date(x, L) for x in NF_FB_DATES[fbi % len(NF_FB_DATES)])
                    done, avg = NF_FB_STATS[fbi % len(NF_FB_STATS)]
                    over = fbi == 1 and not edit
                    fbi += 1
                else:
                    st, du, en = start, "", ""
                    done = NF_OTHER_DONE[oi % len(NF_OTHER_DONE)]; oi += 1
                    avg = ""
                    if kind == "paper":
                        avg = NF_QUIZ_AVG[qi % len(NF_QUIZ_AVG)]; qi += 1
                    over = False
                chip = f'<span class="tchip type" style="margin-left:6px">{S["t_type_fb"]}</span>' if fb else ""
                nm = (f'<a class="cell-link" style="font-weight:500" href="{tfn("C-LO", L)}">{name}</a>' if fb else name)
                name_cell = f'<span class="name-cell"><span class="lm-type{" ppr" if kind == "paper" else ""}" style="width:22px;height:22px;flex:0 0 22px">{mi(icon[kind], 14)}</span>{nm}{chip}</span>'
                if over:
                    d2, e2 = nf_date("11/14 23:59", L), nf_date("11/16 23:59", L)
                    ochip = f'<span class="ovc"><span class="tchip wait" style="height:20px;font-size:11px">{S["nf_ovr"]}</span></span>'
                    due_td = f'<span class="{{{{gAll}}}}"><span class="num">{du}</span></span><span class="{{{{gFri}}}}"><span class="num">{d2}</span>{ochip}</span>'
                    end_td = f'<span class="{{{{gAll}}}}"><span class="num">{en}</span></span><span class="{{{{gFri}}}}"><span class="num">{e2}</span>{ochip}</span>'
                else:
                    due_td, end_td = cell(du), cell(en)
                trs += (f'<tr class="nf-lo"><td class="nm">{name_cell}</td>' + (f'<td>{cell(st)}</td><td>{due_td}</td><td>{end_td}</td>' if dates else '') +
                        f'<td class="num">{done} / 30</td><td class="num">{avg or dd}</td><td style="width:44px"><span class="ticon sm">{mi("more", 18)}</span></td></tr>')
    head = "".join(f'<th>{c}</th>' for c in (S["nf_cols"] if dates else [S["nf_cols"][0]] + S["nf_cols"][4:])) + "<th></th>"
    return f'<div class="table-scroll"><table class="m nf-tree"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>'

def c_blank(S, L):
    """N1 — a new course: the Syllabus tab is empty, and the teacher adds a syllabus by hand (no auto-created one)."""
    body = f'<style>{NF_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {nf_head(S, L, "C-Blank")}
  {nf_tabs(S)}
  <div class="tpaper"><div class="nf-empty">
    <span class="lm-type" style="width:56px;height:56px">{mi("library", 28)}</span>
    <h3>{S["nf_empty_h"]}</h3><p>{S["nf_empty_p"]}</p>
    <div style="display:flex;gap:12px;margin-top:8px"><a class="tbtn contained" href="{tfn("C-Syllabus", L)}">{mi("add", 18)}{S["nf_add_syl"]}</a><span class="tbtn outlined">{mi("link", 18)}{S["nf_link_syl"]}</span></div>
  </div></div>
</div>
</div>"""
    return tpage(S, "C-Blank", S["t_titles"]["nf1"], body)

NFS_LOGIC = """state = { edit: false, saved: false, g: 0, c: false };
  renderVals() { const g = this.state.g; return {
    editing: this.state.edit, viewing: !this.state.edit, saved: this.state.saved,
    cOpen: this.state.c, openC: () => this.setState({ c: true }), closeC: () => this.setState({ c: false }), saveC: () => this.setState({ c: false, saved: true }),
    openEdit: () => this.setState({ edit: true, saved: false }), cancelEdit: () => this.setState({ edit: false }), saveEdit: () => this.setState({ edit: false, saved: true }), hideSaved: () => this.setState({ saved: false }),
    g0: g === 0 ? "on" : "", g1: g === 1 ? "on" : "", g2: g === 2 ? "on" : "",
    setG0: () => this.setState({ g: 0 }), setG1: () => this.setState({ g: 1 }), setG2: () => this.setState({ g: 2 }),
    gAll: g === 2 ? "nf-hide" : "", gFri: g === 2 ? "" : "nf-hide", friNote: g === 2 }; }"""

def c_syllabus(S, L):
    """N2 — the course's Syllabus tab: the tree with dates and stats on every row, Add chapter / topic / LO in place,
    Edit dates on the same screen, and a selector that shows the dates a class actually has."""
    seg = "".join(f'<button class="{{{{g{i}}}}}" onClick="{{{{setG{i}}}}}">{t}</button>' for i, t in enumerate(S["nf_groups"]))
    body = f'<style>{NF_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {nf_head(S, L, "C-Syllabus", period_click=True)}
  {nf_tabs(S)}
  <div style="display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap">
      <h3 style="margin:0;font-size:16px;font-weight:500;display:flex;align-items:center;gap:8px">{S["nf_syl"]}<span class="ticon sm">{mi("edit", 16)}</span></h3>
      <sc-if value="{{{{viewing}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
        <span class="helper" style="margin:0">{S["nf_for"]}</span><div class="tseg" role="group">{seg}</div>
        <button class="tbtn outlined" onClick="{{{{openEdit}}}}">{mi("calendar", 18)}{S["nf_edit_dates"]}</button>
        <span class="tbtn contained">{mi("add", 18)}{S["nf_add_ch"]}</span>
      </div></sc-if>
      <sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;align-items:center;gap:12px">
        <button class="tbtn" onClick="{{{{cancelEdit}}}}">{S["nf_cancel"]}</button><button class="tbtn contained" onClick="{{{{saveEdit}}}}">{S["nf_save"]}</button>
      </div></sc-if>
    </div>
    <sc-if value="{{{{friNote}}}}" hint-placeholder-val="{{{{false}}}}"><div class="alert info">{mi("info", 20, "#2196F3")}<span>{S["nf_ovr_note"]}</span></div></sc-if>
    <sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}"><p class="helper" style="margin:0">{S["nf_dates_help"]}</p></sc-if>
    <div class="tpaper" style="overflow:hidden">
      <sc-if value="{{{{viewing}}}}" hint-placeholder-val="{{{{true}}}}">{nf_tree(S, L)}</sc-if>
      <sc-if value="{{{{editing}}}}" hint-placeholder-val="{{{{false}}}}">{nf_tree(S, L, edit=True)}</sc-if>
    </div>
  </div>
</div>
<sc-if value="{{{{saved}}}}" hint-placeholder-val="{{{{false}}}}"><div class="snack">{mi("checkCircle", 18, "#fff")}<span style="margin-left:8px">{S["nf_saved"]}</span><button class="ticon sm" style="color:#fff;margin-left:12px" onClick="{{{{hideSaved}}}}" aria-label="close">{mi("close", 16)}</button></div></sc-if>
<sc-if value="{{{{cOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim"><div class="dlg" style="max-width:560px">
    <div class="dlg-head"><h2>{S["nf_course_period"]}</h2><button class="ticon" onClick="{{{{closeC}}}}" aria-label="{S["t_close"]}">{mi("close", 24)}</button></div>
    <div class="dlg-body"><div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{field(S["nf_cp_start"], f'<span class=num>{S["nf_cp_sv"]}</span>', required=True, icon="calendar")}{field(S["nf_cp_end"], f'<span class=num>{S["nf_cp_ev"]}</span>', required=True, icon="calendar")}</div></div>
    <div class="dlg-foot"><button class="tbtn" onClick="{{{{closeC}}}}">{S["nf_cancel"]}</button><button class="tbtn contained" onClick="{{{{saveC}}}}">{S["nf_save"]}</button></div>
  </div></div></sc-if>
</div>"""
    return tpage(S, "C-Syllabus", S["t_titles"]["nf2"], body, logic=NFS_LOGIC)

NFD_LOGIC = """state = { s0: true, s1: true, s2: true, menu: false };
  renderVals() { const v = { menuOpen: this.state.menu, toggleMenu: () => this.setState({ menu: !this.state.menu }) };
    for (let i = 0; i < 3; i++) { v["w" + i] = this.state["s" + i] ? "on" : ""; v["t" + i] = () => { const p = {}; p["s" + i] = !this.state["s" + i]; this.setState(p); }; }
    return v; }"""

def c_addlo(S, L):
    """N3 — Add LO, opened from a topic row of the tree: the LO type picker, name and description, the three dates
    in the same dialog, and the switches. Confirm creates the LO unpublished and goes on to its content."""
    types = "".join(f'<div class="it{" sel" if t == S["nf_types"][3] else ""}">' + (f'<span class="lm-type" style="width:22px;height:22px">{mi("rateReview", 14)}</span><b>{t}</b>' if t == S["nf_types"][3] else t) + '</div>' for t in S["nf_types"])
    select = f'''<div style="position:relative">
      <button class="field" style="width:100%;text-align:left;background:none;border:0;padding:0;font:inherit;cursor:pointer" onClick="{{{{toggleMenu}}}}">
        <span class="lbl">{S["nf_dlg_type"]} <span class="req">*</span></span>
        <span class="in"><span class="lm-type" style="width:20px;height:20px;flex:0 0 20px">{mi("rateReview", 12)}</span>{S["nf_types"][3]}<span class="gr">{mi("expandMore", 22)}</span></span>
      </button><sc-if value="{{{{menuOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="left:0;top:64px;width:100%">{types}</div></sc-if></div>'''
    def dfield(lbl, v, h, req=False):
        return f'<div>{field(lbl, f"<span class=num>{v}</span>", required=req, icon="calendar")}</div>'
    sw = "".join(f'<button class="switch {{{{w{i}}}}}" onClick="{{{{t{i}}}}}"><span class="track"></span><span>{t}</span></button>' for i, t in enumerate(S["nf_sw"]))
    dialog = f'''<div class="tscrim"><div class="dlg" style="max-width:820px">
    <div class="dlg-head"><h2>{S["nf_dlg_h"]}</h2><a class="ticon" href="{tfn("C-Syllabus", L)}" aria-label="{S["nf_cancel"]}">{mi("close", 24)}</a></div>
    <div class="dlg-body">
      <div class="lm-section"><h3 class="sec-head">{S["nf_dlg_general"]}</h3>
        <div class="lm-grid">{select}{field(S["nf_dlg_name"], S["nf_dlg_name_v"], required=True)}
          <div class="span2">{field(S["nf_dlg_desc"], S["nf_dlg_desc_v"], area=True)}</div>
          <div class="span2">{field(S["nf_dlg_where"], S["nf_dlg_where_v"], extra=' style="background:#FAFAFA"')}</div></div></div>
      <div class="lm-section"><h3 class="sec-head">{S["nf_dlg_dates"]}</h3>
        <div class="nf-dates">{dfield(S["nf_d_start"], S["nf_d_start_v"], S["nf_d_start_h"])}{dfield(S["nf_d_due"], S["nf_d_due_v"], S["nf_d_due_h"])}{dfield(S["nf_d_end"], S["nf_d_end_v"], S["nf_d_end_h"])}</div></div>
      <div class="lm-section"><h3 class="sec-head">{S["nf_dlg_settings"]}</h3><div style="display:flex;flex-direction:column;gap:6px">{sw}</div></div>
    </div>
    <div class="dlg-foot"><span style="margin-right:auto"></span><a class="tbtn" href="{tfn("C-Syllabus", L)}">{S["nf_cancel"]}</a><a class="tbtn contained" href="{tfn("T-Material", L)}">{S["nf_confirm"]}</a></div>
  </div></div>'''
    body = f'<style>{NF_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {nf_head(S, L, "C-AddLO")}
  {nf_tabs(S)}
  <div class="tpaper" style="overflow:hidden">{nf_tree(S, L)}</div>
</div>
{dialog}
</div>"""
    return tpage(S, "C-AddLO", S["t_titles"]["nf3"], body, logic=NFD_LOGIC)

NFL_LOGIC = """state = { g: 0, m: -1, d: false, o0: false, o1: true };
  renderVals() { const g = this.state.g; const v = { g0: g === 0 ? "on" : "", g1: g === 1 ? "on" : "", g2: g === 2 ? "on" : "",
      setG0: () => this.setState({ g: 0 }), setG1: () => this.setState({ g: 1 }), setG2: () => this.setState({ g: 2 }),
      thu: g === 2 ? "nf-hide" : "", fri: g === 1 ? "nf-hide" : "",
      dOpen: this.state.d, openD: () => this.setState({ d: true, m: -1 }), closeD: () => this.setState({ d: false }),
      ow0: this.state.o0 ? "on" : "", ow1: this.state.o1 ? "on" : "", oOn0: this.state.o0, oOn1: this.state.o1, oOff0: !this.state.o0, oOff1: !this.state.o1,
      to0: () => this.setState({ o0: !this.state.o0 }), to1: () => this.setState({ o1: !this.state.o1 }) };
    for (let i = 0; i < 10; i++) { v["mo" + i] = this.state.m === i; v["tm" + i] = () => this.setState({ m: this.state.m === i ? -1 : i }); }
    return v; }"""

def c_lo(S, L):
    """N4 — clicking an LO in the tree: its three dates, the counts, and the students with status, submitted time,
    score and the due date each one actually has (a per-student extension shows as Extended)."""
    names = [n for n, _ in S["t_mx_students"]] + S["ad_extra"]
    thu, fri = S["nf_cls"]
    d_all, d_fri, d_ext = nf_date("11/13 23:59", L), nf_date("11/14 23:59", L), nf_date("11/17 23:59", L)
    # (class, status, submitted, score, due kind)
    rows_d = [(thu, "ret", "11/11 14:32", "16 / 20", ""), (thu, "wait", "11/13 21:05", "13 / 20", ""), (thu, "ret", "11/12 08:12", "15 / 20", ""),
              (fri, "ret", "11/12 21:40", "17 / 20", "fri"), (thu, "none", "", "", "ext"), (fri, "wait", "11/14 22:58", "12 / 20", "fri"),
              (thu, "late", "11/14 09:20", "11 / 20", ""), (fri, "ret", "11/13 10:40", "14 / 20", "fri"), (fri, "ret", "11/14 17:05", "15 / 20", "fri"), (thu, "none", "", "", "")]
    dd = '<span class="dd">—</span>'
    trs = ""
    for i, (name, (cls, st, sub, score, dk)) in enumerate(zip(names, rows_d)):
        lbl, tone = S["nf_st"][st]
        due = d_fri if dk == "fri" else (d_ext if dk == "ext" else d_all)
        chip = f' <span class="tchip wait" style="height:20px;font-size:11px">{S["nf_ext"]}</span>' if dk == "ext" else ""
        act = (f'<a class="tbtn sm outlined" href="{tfn("T-Review", L)}">{S["nf_rev"] if st in ("wait", "late") else S["nf_view"]}</a>' if st != "none" else "")
        menu = (f'<span style="position:relative"><button class="ticon sm" onClick="{{{{tm{i}}}}}" aria-label="More">{mi("more", 18)}</button>'
                f'<sc-if value="{{{{mo{i}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="right:0;top:32px;min-width:240px"><span class="it" onClick="{{{{openD}}}}">{mi("calendar", 20, "#757575")}{S["nf_change"]}</span></div></sc-if></span>')
        trs += (f'<tr class="{{{{{"thu" if cls == thu else "fri"}}}}}"><td class="idx num">{i + 1}</td><td><a class="cell-link" href="{tfn("T-DashStudent", L)}">{name}</a></td><td>{cls}</td>'
                f'<td><span class="tchip {tone}">{lbl}</span></td><td class="num">{nf_date(sub, L) if sub else dd}</td><td class="num">{score or dd}</td>'
                f'<td><span class="num">{due}</span>{chip}</td><td style="text-align:right;white-space:nowrap">{act}{menu}</td></tr>')
    head = '<th class="idx">#</th>' + "".join(f'<th>{c}</th>' for c in S["nf_stu_cols"])
    st_, du_, en_ = (nf_date(x, L) for x in NF_FB_DATES[1])
    kv = "".join(f'<div><div class="k">{k}</div><div class="v num">{v}</div></div>' for k, v in ((S["nf_d_start"], st_), (S["nf_d_due"], du_), (S["nf_d_end"], en_), (S["nf_course_period"], S["nf_course_period_v"])))
    cards = "".join(ov_card(ic, tn, l, v, u, "", None, L) for (l, v, u), (ic, tn) in zip(S["nf_cards"], (("checks", "blue"), ("checkCircle", "green"), ("rateReview", ""))))
    seg = "".join(f'<button class="{{{{g{i}}}}}" onClick="{{{{setG{i}}}}}">{t}</button>' for i, t in enumerate(S["nf_groups"]))
    def _f(k, v):
        return field(S[k], f"<span class=num>{v}</span>", icon="calendar")
    g3 = 'display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px'
    cls_rows = ""
    for _i, (_c, _du, _en) in enumerate(((S["nc_rows"][0][0], du_, en_), (S["nc_rows"][1][0], nf_date("11/14 23:59", L), nf_date("11/16 23:59", L)))):
        cls_rows += (f'<div style="display:flex;align-items:center;gap:16px;min-height:56px"><button class="switch {{{{ow{_i}}}}}" onClick="{{{{to{_i}}}}}" style="flex:0 0 200px"><span class="track"></span><span>{_c}</span></button>'
                     f'<sc-if value="{{{{oOff{_i}}}}}" hint-placeholder-val="{{{{{"true" if _i == 0 else "false"}}}}}"><span class="cell-muted" style="font-size:13px">{S["nf_ed_same"]}</span></sc-if>'
                     f'<sc-if value="{{{{oOn{_i}}}}}" hint-placeholder-val="{{{{{"false" if _i == 0 else "true"}}}}}"><div style="{g3};flex:1">{_f("nf_d_start", st_)}{_f("nf_d_due", _du)}{_f("nf_d_end", _en)}</div></sc-if></div>')
    dlg = f'''<sc-if value="{{{{dOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim"><div class="dlg" style="max-width:940px">
    <div class="dlg-head"><h2>{S["nf_ed_h"]} — {S["nf_lo"]}</h2><button class="ticon" onClick="{{{{closeD}}}}" aria-label="{S["t_close"]}">{mi("close", 24)}</button></div>
    <div class="dlg-body">
      <div class="lm-section"><h3 class="sec-head">{S["nf_ed_all"]}</h3><div style="{g3}">{_f("nf_d_start", st_)}{_f("nf_d_due", du_)}{_f("nf_d_end", en_)}</div></div>
      <div class="lm-section"><h3 class="sec-head">{S["nf_ed_cls"]}</h3><div style="display:flex;flex-direction:column;gap:8px">{cls_rows}</div></div>
      <div class="lm-section"><h3 class="sec-head">{S["nf_ed_stu"]}</h3>
        <div style="display:flex;align-items:center;gap:16px"><span style="flex:0 0 200px;font-size:14px">{names[4]}</span><div style="{g3};flex:1">{_f("nf_d_start", st_)}{_f("nf_d_due", d_ext)}{_f("nf_d_end", nf_date("11/19 23:59", L))}</div><span class="ticon sm">{mi("close", 18)}</span></div>
        <span class="tbtn sm" style="margin-top:12px;align-self:flex-start">{mi("add", 16)}{S["nf_ed_add"]}</span></div>
    </div>
    <div class="dlg-foot"><button class="tbtn" onClick="{{{{closeD}}}}">{S["nf_cancel"]}</button><button class="tbtn contained" onClick="{{{{closeD}}}}">{S["nf_save"]}</button></div>
  </div></div></sc-if>'''
    body = f'<style>{NF_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "C-LO", [(S["t_cm"], tfn("T-Courses", L)), (S["t_course_name"], tfn("C-Syllabus", L)), (S["nf_lo_crumb"], tfn("C-Syllabus", L)), (S["nf_lo"], None)])}
  <div class="tphead"><h1 style="display:flex;align-items:center;gap:10px"><span class="lm-type" style="width:32px;height:32px">{mi("rateReview", 18)}</span>{S["nf_lo"]}<span class="tchip type">{S["t_type_fb"]}</span><span class="tchip published">{S["nf_pub"]}</span></h1>
    <div class="acts"><a class="tbtn outlined" href="{tfn("T-Material", L)}">{mi("edit", 18)}{S["nf_edit_lo"]}</a><a class="tbtn contained" href="{tfn("T-List", L)}">{S["nf_review"]}</a></div></div>
  <div style="display:flex;flex-direction:column;gap:16px">
    <div class="tpaper" style="display:flex;align-items:center;justify-content:space-between;gap:16px"><div class="nf-kv">{kv}</div><button class="tbtn outlined" style="margin-right:20px" onClick="{{{{openD}}}}">{mi("calendar", 18)}{S["nf_edit_dates"]}</button></div>
    <div class="ov-row" style="margin-bottom:0">{cards}</div>
    <div style="display:flex;align-items:center;gap:12px"><span class="helper" style="margin:0">{S["nf_tabs"][3]}</span><div class="tseg" role="group">{seg}</div></div>
    <div class="tpaper" style="overflow:visible"><div class="table-scroll" style="overflow:visible"><table class="m"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>
      <div class="pagination"><span>{S["t_rows_pp"]} 10</span><span>1-10 / 30</span><span style="display:flex">{tools("expandMore!", "expandMore!")}</span></div></div>
  </div>
</div>
{dlg}
</div>"""
    return tpage(S, "C-LO", S["t_titles"]["nf4"], body, logic=NFL_LOGIC)

for _n, _b in (("C-Blank", c_blank), ("C-Syllabus", c_syllabus), ("C-AddLO", c_addlo), ("C-LO", c_lo)):
    TSCREENS.append(_n); TBUILDERS[_n] = _b

# ---------- N5 / N6: classes inside a course, and a student joining one (PM, 30 Nov) ----------
NC_JA = dict(
    nc_t5="BO — コース › クラス", nc_t6="生徒アプリ — クラスに参加",
    nc_add="クラスを追加", nc_copy_dates="他のクラスから日付をコピー", nc_def_h="クラスの既定の日付", nc_lo_h="LOごとの日付", nc_custom="個別設定", nc_default="既定", nc_reset="既定に戻す", nc_cols=["クラス", "生徒数", "参加コード", "日付の個別設定", ""], nc_viewdates="日付を表示",
    nc_rows=[("木曜クラス", "16", "7QK4M2", "なし"), ("金曜クラス", "14", "R8T3VN", "1件のLO")],
    nc_none="クラス未所属", nc_none_n="0", nc_share="QRコードを共有", nc_view="生徒を表示",
    nc_dlg_sub="このQRコードを読み取った生徒は、コースとこのクラスに参加します", nc_dlg_code="QRコードが使えない場合は、このコードを入力します",
    nc_menu=["クラス名を変更", "生徒を移動", "CSVで生徒を追加", "クラスを削除"],
    nc_s_app="生徒アプリ", nc_steps=["1. QRコードを読み取る", "2. 参加先を確認する", "3. 参加完了"],
    nc_s_join="クラスに参加", nc_s_scan="先生が共有したQRコードを読み取ってください", nc_s_or="または", nc_s_code="参加コードを入力", nc_s_next="次へ",
    nc_s_confirm_h="このクラスに参加しますか？", nc_s_course="コース", nc_s_class="クラス", nc_s_teacher="担当", nc_s_teacher_v="安本 雅義", nc_s_class_v="金曜クラス",
    nc_s_do="参加する", nc_s_back="戻る", nc_s_done_h="参加しました", nc_s_done_p="このコースの課題が「やること」に表示されます。",
    nc_s_todo="やること", nc_s_todo_rows=[("第7回 演習レポート", "期限 11/14 23:59"), ("第7回 確認クイズ", "期限 11/13 23:59")], nc_s_open="やることを開く",
)
NC_EN = dict(
    nc_t5="BO — Course › Class", nc_t6="Student app — join a class",
    nc_add="Add class", nc_copy_dates="Copy dates from another class", nc_def_h="Class default dates", nc_lo_h="Dates per LO", nc_custom="Custom", nc_default="Default", nc_reset="Reset to default", nc_cols=["Class", "Students", "Join code", "Date overrides", ""], nc_viewdates="View dates",
    nc_rows=[("Thursday class", "16", "7QK4M2", "None"), ("Friday class", "14", "R8T3VN", "1 LO")],
    nc_none="Not in a class", nc_none_n="0", nc_share="Share QR code", nc_view="View students",
    nc_dlg_sub="A student who scans this QR code joins the course and this class", nc_dlg_code="If the QR code cannot be used, students enter this code",
    nc_menu=["Rename class", "Move students", "Add students by CSV", "Delete class"],
    nc_s_app="Student app", nc_steps=["1. Scan the QR code", "2. Confirm where you are joining", "3. Joined"],
    nc_s_join="Join a class", nc_s_scan="Scan the QR code your teacher shared", nc_s_or="or", nc_s_code="Enter the join code", nc_s_next="Next",
    nc_s_confirm_h="Join this class?", nc_s_course="Course", nc_s_class="Class", nc_s_teacher="Teacher", nc_s_teacher_v="Masayoshi Yasumoto", nc_s_class_v="Friday class",
    nc_s_do="Join", nc_s_back="Back", nc_s_done_h="You have joined", nc_s_done_p="This course's assignments now appear in your To-do.",
    nc_s_todo="To-do", nc_s_todo_rows=[("Session 7 exercise report", "Due 14 Nov, 23:59"), ("Session 7 check quiz", "Due 13 Nov, 23:59")], nc_s_open="Open To-do",
)
JA.update(NC_JA); EN.update(NC_EN)
JA["t_titles"]["nf5"] = NC_JA["nc_t5"]; EN["t_titles"]["nf5"] = NC_EN["nc_t5"]
JA["t_titles"]["nf6"] = NC_JA["nc_t6"]; EN["t_titles"]["nf6"] = NC_EN["nc_t6"]

NC_CSS = """
.nc-stage{display:flex;gap:56px;justify-content:center;align-items:flex-start;padding:36px 0;background:#F5F5F5;width:100%;height:100%;box-sizing:border-box}
.nc-col{display:flex;flex-direction:column;align-items:center;gap:14px}
.nc-step{font-size:14px;font-weight:500;color:#424242}
.nc-phone{width:320px;height:660px;background:#fff;border:1px solid #BDBDBD;border-radius:28px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 4px 16px rgba(0,0,0,.08)}
.nc-bar{height:52px;display:flex;align-items:center;justify-content:center;font-weight:500;font-size:16px;border-bottom:1px solid #EEEEEE;flex:0 0 52px}
.nc-body{flex:1;display:flex;flex-direction:column;gap:16px;padding:24px 20px;align-items:stretch}
.nc-cam{height:240px;border-radius:12px;background:#212121;display:flex;align-items:center;justify-content:center;position:relative}
.nc-cam .fr{width:150px;height:150px;border:3px solid #fff;border-radius:12px;display:flex;align-items:center;justify-content:center;background:#fff}
.nc-or{display:flex;align-items:center;gap:10px;color:#9E9E9E;font-size:12px}.nc-or:before,.nc-or:after{content:"";flex:1;border-top:1px solid #E0E0E0}
.nc-in{height:48px;border:1px solid #BDBDBD;border-radius:8px;display:flex;align-items:center;padding:0 14px;letter-spacing:3px;font-size:16px;color:#9E9E9E}
.nc-btn{height:48px;border-radius:24px;background:#2196F3;color:#fff;font-weight:500;display:flex;align-items:center;justify-content:center;font-size:15px}
.nc-btn.ghost{background:none;color:#2196F3}
.nc-kv{border:1px solid #E0E0E0;border-radius:12px;padding:4px 16px}.nc-kv div{display:flex;justify-content:space-between;gap:12px;padding:12px 0;font-size:14px}.nc-kv div+div{border-top:1px solid #EEEEEE}.nc-kv .k{color:#757575;flex:0 0 auto}.nc-kv .v{text-align:right;font-weight:500}
.nc-ok{width:72px;height:72px;border-radius:50%;background:#E8F5E9;color:#2E7D32;display:flex;align-items:center;justify-content:center;align-self:center;margin-top:12px}
.nc-todo{border:1px solid #E0E0E0;border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;font-size:14px}.nc-todo .d{font-size:12px;color:#757575}
"""

NCC_LOGIC = """state = { s: -1, m: -1 };
  renderVals() { const s = this.state.s, m = this.state.m; return {
    s0: s === 0, s1: s === 1, m0: m === 0, m1: m === 1,
    open0: () => this.setState({ s: 0, m: -1 }), open1: () => this.setState({ s: 1, m: -1 }), closeS: () => this.setState({ s: -1 }),
    tm0: () => this.setState({ m: m === 0 ? -1 : 0 }), tm1: () => this.setState({ m: m === 1 ? -1 : 1 }) }; }"""

def c_classes(S, L):
    """N5 — the course's Class tab: the classes (student groups) of the course, each with its own join code and
    QR; Share QR code opens the dialog for that class."""
    trs = ""
    for i, (name, n, code, ovr) in enumerate(S["nc_rows"]):
        menu = (f'<span style="position:relative"><button class="ticon sm" onClick="{{{{tm{i}}}}}" aria-label="More">{mi("more", 18)}</button>'
                f'<sc-if value="{{{{m{i}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tpop" style="right:0;top:32px;min-width:220px">' + "".join(f'<span class="it">{t}</span>' for t in S["nc_menu"]) + '</div></sc-if></span>')
        trs += (f'<tr><td style="font-weight:500">{name}</td><td class="num">{n}</td><td class="num" style="letter-spacing:1px">{code}</td><td>' + (f'<a class="cell-link" href="{tfn("C-LO", L)}">{ovr}</a>' if i == 1 else ovr) + f'</td>'
                f'<td style="text-align:right;white-space:nowrap"><button class="tbtn sm" onClick="{{{{open{i}}}}}">{mi("share", 16)}{S["nc_share"]}</button><a class="tbtn sm" href="{tfn("C-LO", L)}">{S["nc_view"]}</a>{menu}</td></tr>')
    head = "".join(f'<th>{c}</th>' for c in S["nc_cols"])
    dlgs = ""
    for i, (name, n, code, ovr) in enumerate(S["nc_rows"]):
        dlgs += f'''<sc-if value="{{{{s{i}}}}}" hint-placeholder-val="{{{{false}}}}"><div class="tscrim"><div class="dlg" style="max-width:520px">
    <div class="dlg-head"><h2>{S["t_share"]} — {name}</h2><button class="ticon" onClick="{{{{closeS}}}}" aria-label="{S["t_close"]}">{mi("close", 24)}</button></div>
    <div class="dlg-body" style="gap:0;padding:24px">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:16px"><div class="cell-muted" style="font-size:13px">{S["nc_dlg_sub"]}</div><span class="tbtn outlined">{mi("fileDownload", 18)}{S["t_download"]}</span></div>
      <div style="margin-top:16px;width:fit-content;border:1px solid #E0E0E0;border-radius:4px;padding:8px">{qr_svg(code, 136)}</div>
      <hr style="border:0;border-top:1px solid #E0E0E0;margin:24px 0">
      <div class="cell-muted" style="font-size:13px">{S["nc_dlg_code"]}</div>
      <div style="display:flex;gap:16px;align-items:center;margin-top:16px"><span class="field" style="flex:1 1 auto"><span class="lbl">{S["t_code"]}</span><span class="in num" style="letter-spacing:1px">{code}</span></span><span class="tbtn outlined">{mi("contentCopy", 18)}{S["t_copy"]}</span></div>
    </div>
    <div class="dlg-foot"><button class="tbtn" onClick="{{{{closeS}}}}">{S["t_close"]}</button></div>
  </div></div></sc-if>'''
    body = f'<style>{NF_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {nf_head(S, L, "C-Classes")}
  {nf_tabs(S, 3)}
  <div style="display:flex;justify-content:flex-end;margin-bottom:12px"><span class="tbtn contained">{mi("add", 18)}{S["nc_add"]}</span></div>
  <div class="tpaper" style="overflow:visible"><div class="table-scroll" style="overflow:visible"><table class="m"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div></div>
</div>
{dlgs}
</div>"""
    return tpage(S, "C-Classes", S["t_titles"]["nf5"], body, logic=NCC_LOGIC)

def c_join(S, L):
    """N6 — the student side: scan the class QR (or type the code), confirm the course and class, joined."""
    code = S["nc_rows"][1][2]
    p1 = f'''<div class="nc-bar">{S["nc_s_join"]}</div><div class="nc-body">
      <div style="font-size:14px;color:#616161;text-align:center">{S["nc_s_scan"]}</div>
      <div class="nc-cam"><div class="fr">{qr_svg(code, 120)}</div></div>
      <div class="nc-or">{S["nc_s_or"]}</div>
      <div class="nc-in">{S["nc_s_code"]}</div>
      <div class="nc-btn" style="margin-top:auto">{S["nc_s_next"]}</div></div>'''
    kv = "".join(f'<div><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in ((S["nc_s_course"], S["t_course_name"]), (S["nc_s_class"], S["nc_s_class_v"]), (S["nc_s_teacher"], S["nc_s_teacher_v"])))
    p2 = f'''<div class="nc-bar">{S["nc_s_join"]}</div><div class="nc-body">
      <div style="font-size:18px;font-weight:500;margin-top:8px">{S["nc_s_confirm_h"]}</div>
      <div class="nc-kv">{kv}</div>
      <div class="nc-btn" style="margin-top:auto">{S["nc_s_do"]}</div><div class="nc-btn ghost" style="margin-top:-8px">{S["nc_s_back"]}</div></div>'''
    todo_rows = "".join(f'<div class="nc-todo"><span style="font-weight:500">{n}</span><span class="d">{d}</span></div>' for n, d in S["nc_s_todo_rows"])
    p3 = f'''<div class="nc-bar">{S["nc_s_join"]}</div><div class="nc-body">
      <div class="nc-ok">{mi("checkCircle", 40)}</div>
      <div style="font-size:18px;font-weight:500;text-align:center">{S["nc_s_done_h"]}</div>
      <div style="font-size:14px;color:#616161;text-align:center">{S["t_course_name"]} · {S["nc_s_class_v"]}<br>{S["nc_s_done_p"]}</div>
      <div style="font-size:13px;font-weight:500;color:#757575;margin-top:8px">{S["nc_s_todo"]}</div>{todo_rows}
      <div class="nc-btn" style="margin-top:auto">{S["nc_s_open"]}</div></div>'''
    cols = "".join(f'<div class="nc-col"><span class="nc-step">{t}</span><div class="nc-phone">{p}</div></div>' for t, p in zip(S["nc_steps"], (p1, p2, p3)))
    body = f'<style>{NC_CSS}</style><div class="nc-stage">{cols}</div>'
    return tpage(S, "C-Join", S["t_titles"]["nf6"], body)

for _n, _b in (("C-Classes", c_classes), ("C-Join", c_join)):
    TSCREENS.append(_n); TBUILDERS[_n] = _b

# ---------- H1: the hierarchy of dates, today and proposed (PM, 2 Dec; Slack thread with Carlo Israel, 1 Dec) ----------
HD_EN = dict(
    hd_t="Hierarchy of dates — today and proposed",
    hd_h="Hierarchy of dates", hd_sub="What exists in the LMS today, and what AI Feedback adds. A higher level always limits the levels below it.",
    hd_today="Today (production)", hd_prop="Proposed for AI Feedback", hd_add="Added on top: nothing changes for existing clients. Their course dates, LO availability and study plan dates keep working as they do today.",
    hd_lv=["Course", "LO", "Class", "Student"],
    hd_tag_live="Live", hd_tag_new="New", hd_tag_spec="Specified, not built", hd_tag_none="No dates",
    hd_today_rows=[
        ("Course", "Student's course enrolment: Start date · End date", "Set for each student when they are enrolled in the course. Outside it that student does not see the course or any LO in it. It wins over every date below.", "JPREP: the year is split into terms; the dates control what is studied in each term.", "live"),
        ("LO — book flow", "Publish: now or at a set date · LO availability: Start · End, per course per book", "Publish is set on the LO in Book Management: students do not see the LO until it is published, at once or at the date chosen. LO availability then shows or hides the LO for students in its date range; nothing more. A book reused by another course has its own availability set.", "Jukus, group teaching. Not used together with study plans.", "live"),
        ("LO — study plan flow", "Study plan item: Start Date · Target Deadline · Due Date", "Start and Due are the period in which the student can open and submit the LO. Outside it the LO is still visible in the app but cannot be opened or submitted. Target Deadline is a soft date between the two.", "Remote schools. Not used together with LO availability.", "live"),
        ("Class", "—", "A class exists but carries no dates. Few partners use classes (Renseikai is one).", "", "none"),
        ("Student", "Student study plan item: Start Date · Due Date", "Each student's own copy of the item's dates, taken on assignment and editable per student.", "Personal schedules and extensions in remote schools.", "live"),
    ],
    hd_prop_rows=[
        ("Course", "Student's course enrolment: Start date · End date", "Unchanged. The outer window for that student: nothing below it can open earlier or close later for them.", "live"),
        ("LO — visibility", "Publish: now or at a set date · LO availability: Start · End, per course per book", "Unchanged. Both decide whether the student sees the LO at all. An LO is hidden until it is published in Book Management, at once or at a set date. Outside the LO availability range the LO is hidden, whatever its other dates say. Optional: with none set, the LO is visible for the whole course period. It is the only date a digital-content LO with no submission needs. Set for the LO only; no class or student version.", "live"),
        ("LO — open and submit", "Start date · Target deadline · Due date", "The dates for everyone in the course, set per course per book: a reused book has its own set in each course. Between Start date and Due date the student can open and submit; outside it the LO is still visible but cannot be opened or submitted. Work after the Target deadline is accepted and shown late. Works for partners who do not use classes.", "new"),
        ("Class", "Override per LO", "A class may have different dates for one LO. The join code puts the student in the class, so they get these dates on joining. The equivalent of the study plan pattern in the study plan flow.", "new"),
        ("Student", "Override per LO", "One student's own dates for one LO, for extensions.", "new"),
    ],
    hd_win_h="What a student gets",
    hd_win=["Can the student see the LO?", "1 · The student's course enrolment Start–End comes first: only inside it does the student see the course and its LOs.", "2 · Then the LO must be published (now, or once its publish date arrives) and, if LO availability is set, inside its range; otherwise it is hidden.", "Can the student open and submit it?", "3 · The student's own dates for the LO, if any", "4 · else their class's dates for the LO, if any", "5 · else the LO's Start date and Due date", "6 · A hidden LO cannot be opened, so visibility always wins. An extension past the end of LO availability or of the student's course enrolment needs that date moved too."],
    hd_open_h="Open, from Carlo's review",
    hd_open=["API and CSV integration: confirm nothing existing changes.", "Only Content Manager can create content today; professors may need a new role.", "How the per-row stats differ from the Dashboard.", "Three CSVs today: course, book structure, course–book link."],
    hd_cmp_h="For comparison", hd_cmp=[("Moodle", [
        ("Course", "Course start date · Course end date", "The end date does not block access; it marks the course as past. Enrolment methods have their own start, end and duration."),
        ("Assignment", "Allow submissions from · Due date · Cut-off date", "Opens, soft deadline, hard close. Work between Due and Cut-off is accepted and marked late. Restrict access dates control visibility separately."),
        ("Group", "Group override per assignment", "A group has no dates of its own. An override gives one group different dates for one assignment. A group enrolment key places the student in the group."),
        ("Student", "User override · Grant extension", "One student's own dates for one assignment, or a one-click extension past the cut-off."),
        ], "User, then group, then the assignment's dates. The course's dates do not gate them."),
      ("Canvas", [
        ("Term and course", "Term start · end, Course start · end", "Term dates sit above the course. An option restricts student participation to the course dates; otherwise they do not block."),
        ("Assignment", "Available from · Due · Until", "Opens, soft deadline, hard close. Work between Due and Until is accepted and marked late. Publish state and module unlock dates control visibility separately."),
        ("Section", "Assign to a section", "A section is the unit a student is enrolled into. The assignment can be assigned to one section with its own three dates, or only to some sections."),
        ("Student", "Assign to a student", "The assignment can be assigned to one student with their own three dates."),
        ], "Student, then section, then Everyone. Course and term dates gate only if participation is restricted to them.")],
    hd_wins="Which date wins",
    hd_use="Use",
)
HD_JA = dict(
    hd_t="日付の階層 — 現状と提案",
    hd_h="日付の階層", hd_sub="現在のLMSにあるものと、AIフィードバックで追加するもの。上の階層は、下の階層を常に制限します。",
    hd_today="現状（本番）", hd_prop="AIフィードバックの提案", hd_add="既存の仕組みの上に追加します。既存のお客様の動作は何も変わりません。コースの日付、LOの公開期間、学習計画の日付は現在のまま動作します。",
    hd_lv=["コース", "LO", "クラス", "生徒"],
    hd_tag_live="稼働中", hd_tag_new="新規", hd_tag_spec="仕様のみ・未実装", hd_tag_none="日付なし",
    hd_today_rows=[
        ("コース", "生徒のコース受講期間：開始日 ・ 終了日", "生徒をコースに登録するときに生徒ごとに設定します。この期間の外では、その生徒にコースとその中のすべてのLOが表示されません。下のどの日付よりも優先されます。", "JPREP：年度を学期に分け、学期ごとに学習する内容を日付で制御。", "live"),
        ("LO — ブックフロー", "LOの公開：今すぐ／日時指定 ・ LOの公開期間：開始日 ・ 終了日（コース×ブックごと）", "LOの公開はブック管理でLOごとに設定します。今すぐ、または指定した日時に公開されるまで、生徒にLOは表示されません。そのうえで、LOの公開期間の間だけ生徒にLOを表示します（表示・非表示のみ）。別のコースで同じブックを使う場合、公開期間は別の設定になります。", "塾の集団指導。学習計画とは併用しません。", "live"),
        ("LO — 学習計画フロー", "学習計画項目：開始日 ・ 目標期限 ・ 終了日", "開始日と終了日は、生徒がLOを開いて提出できる期間。期間外でもアプリにLOは表示されますが、開くことも提出することもできません。目標期限はその間に置く目安の締切です。", "通信制高校。LOの公開期間とは併用しません。", "live"),
        ("クラス", "—", "クラスは存在しますが日付を持ちません。クラスを使うパートナーは少数です（練成会など）。", "", "none"),
        ("生徒", "生徒の学習計画項目：開始日 ・ 終了日", "項目の日付の生徒ごとのコピー。割り当て時に引き継ぎ、生徒ごとに編集できます。", "通信制高校での個別の日程と延長。", "live"),
    ],
    hd_prop_rows=[
        ("コース", "生徒のコース受講期間：開始日 ・ 終了日", "変更なし。その生徒にとっての外枠の期間で、下の階層はこれより早く開くことも遅く閉じることもできません。", "live"),
        ("LO — 表示", "LOの公開：今すぐ／日時指定 ・ LOの公開期間：開始日 ・ 終了日（コース×ブックごと）", "変更なし。どちらも生徒にLOが表示されるかどうかを決めます。LOはブック管理で公開されるまで（今すぐ、または指定した日時）非表示です。LOの公開期間の外では、他の日付に関係なくLOは非表示です。任意：未設定ならコース期間中ずっと表示されます。提出のないデジタル教材のLOに必要な日付はこれだけです。LOに対してのみ設定し、クラス別・生徒別の設定はありません。", "live"),
        ("LO — 開く・提出", "開始日 ・ 目標期限 ・ 終了日", "コースの全員に適用される日付。コース×ブックごとに設定し、再利用したブックはコースごとに別の設定になります。開始日から終了日の間、生徒はLOを開いて提出できます。期間外でもLOは表示されますが、開くことも提出することもできません。目標期限を過ぎた提出は受け付け、遅延と表示します。クラスを使わないパートナーでも使えます。", "new"),
        ("クラス", "LOごとの個別設定", "クラスは特定のLOについて別の日付を持てます。参加コードで生徒はクラスに入り、参加時にこの日付になります。学習計画フローの学習計画パターンに相当します。", "new"),
        ("生徒", "LOごとの個別設定", "特定のLOについての生徒個人の日付（延長用）。", "new"),
    ],
    hd_win_h="生徒に適用される内容",
    hd_win=["生徒にLOが表示されるか", "1 ・ まず生徒のコース受講期間（開始日〜終了日）：この期間内だけ、生徒にコースとLOが表示されます。", "2 ・ 次に、LOが公開済み（今すぐ、または公開日時を過ぎている）で、LOの公開期間の設定がある場合はその期間内であること。そうでなければ非表示です。", "生徒がLOを開いて提出できるか", "3 ・ そのLOについて生徒個人の日付があればそれ", "4 ・ なければ、所属クラスのそのLOの日付", "5 ・ なければ、LOの開始日と終了日", "6 ・ 非表示のLOは開けないため、表示の設定が常に優先されます。LOの公開期間や生徒のコース受講期間の終了を超えて延長するには、その日付も変更が必要です。"],
    hd_open_h="未決事項（Carloのレビューより）",
    hd_open=["APIとCSV連携：既存の動作が変わらないことを確認。", "現在コンテンツ作成はコンテンツ管理者のみ。教員には新しいロールが必要かもしれません。", "行ごとの統計とダッシュボードの違い。", "現在CSVは3種類：コース、ブック構成、コースとブックの紐付け。"],
    hd_cmp_h="比較", hd_cmp=[("Moodle", [
        ("コース", "コース開始日 ・ コース終了日", "終了日はアクセスを制限せず、コースを「過去」として扱うだけです。登録方法ごとに開始・終了・期間を持ちます。"),
        ("課題", "提出開始日時 ・ 提出期限 ・ 遮断日時", "開始、目安の締切、最終締切。期限から遮断日時までの提出は受け付け、遅延と表示します。表示の制御は利用制限の日付で別に行います。"),
        ("グループ", "課題ごとのグループオーバーライド", "グループ自体は日付を持ちません。オーバーライドで、ある課題についてグループだけ別の日付にできます。グループ登録キーで生徒はそのグループに入ります。"),
        ("学生", "ユーザオーバーライド ・ 延長の許可", "ある課題についての学生個人の日付、または遮断日時を超える延長をワンクリックで許可。"),
        ], "ユーザ、グループ、課題の日付の順。コースの日付はこれらを制限しません。"),
      ("Canvas", [
        ("学期とコース", "学期の開始・終了、コースの開始・終了", "学期の日付がコースの上にあります。受講生の参加をコース日付内に制限する設定があり、設定しなければ制限しません。"),
        ("課題", "利用可能開始 ・ 期限 ・ 利用可能終了", "開始、目安の締切、最終締切。期限から終了までの提出は受け付け、遅延と表示します。表示の制御は公開状態とモジュールの解除日で別に行います。"),
        ("セクション", "セクションに割り当て", "セクションは学生が登録される単位です。課題を特定のセクションに、そのセクション用の3つの日付で割り当てられます。一部のセクションだけに割り当てることもできます。"),
        ("学生", "学生に割り当て", "課題を学生個人に、その学生用の3つの日付で割り当てられます。"),
        ], "学生、セクション、全員の順。コースと学期の日付は、参加を制限した場合のみ適用されます。")],
    hd_wins="優先される日付",
    hd_use="用途",
)
JA.update(HD_JA); EN.update(HD_EN)
JA["t_titles"]["hd1"] = HD_JA["hd_t"]; EN["t_titles"]["hd1"] = HD_EN["hd_t"]

HD_CSS = """
.hdx{padding:28px 36px;background:#FAFAFA;width:100%;height:100%;box-sizing:border-box;display:flex;flex-direction:column;gap:14px;font-size:13px;color:#212121}
.hdx h1{margin:0;font-size:22px;font-weight:500}.hdx .sub{color:#616161;font-size:13px;margin-top:2px}
.hd-cols{display:grid;grid-template-columns:1.25fr 1fr;gap:28px}
.hd-cmp{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.hdx h2.sec{margin:14px 0 0;font-size:17px;font-weight:500;padding-top:18px;border-top:1px solid #E0E0E0}
.hd-box.ext{grid-template-columns:120px 1fr}
.hd-col{display:flex;flex-direction:column;gap:0}
.hd-col>h2{margin:0 0 10px;font-size:15px;font-weight:500;display:flex;align-items:center;gap:8px}
.hd-box{background:#fff;border:1px solid #E0E0E0;border-radius:8px;padding:10px 14px;display:grid;grid-template-columns:150px 1fr;gap:4px 14px;align-items:start}
.hd-box.new{border-color:#2196F3;background:#F5FAFF}.hd-box.none{background:#F5F5F5;border-style:dashed}
.hd-box .lv{font-weight:500;font-size:14px}.hd-box .dt{font-weight:500}.hd-box .d{color:#424242;line-height:1.45}.hd-box .u{color:#757575;line-height:1.45}
.hd-arrow{height:16px;display:flex;justify-content:flex-start;padding-left:70px;color:#9E9E9E;font-size:14px;line-height:16px}
.hd-tag{display:inline-flex;height:18px;padding:0 7px;border-radius:9px;font-size:10.5px;font-weight:500;align-items:center;margin-top:3px;width:fit-content}
.hd-tag.live{background:#E8F5E9;color:#2E7D32}.hd-tag.new{background:#E3F2FD;color:#0B79D0}.hd-tag.none{background:#EEEEEE;color:#616161}
.hd-pair{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hd-note{background:#fff;border:1px solid #E0E0E0;border-radius:8px;padding:10px 14px}.hd-note h3{margin:0 0 6px;font-size:13px;font-weight:500}
.hd-note ol,.hd-note ul{margin:0;padding-left:0;list-style:none;display:flex;flex-direction:column;gap:3px;line-height:1.4;color:#424242;font-size:12.5px}
.hd-note ul li:before{content:"• ";color:#9E9E9E}
"""

def h_dates(S, L):
    """H1 — one board that charts where dates live: production today (course; LO availability in the book flow or
    study plan items in the study plan flow; student items) beside the proposal for AI Feedback (course; LO; class
    override; student override), the order in which a student's date is resolved, and Carlo's open points."""
    tag = {"live": S["hd_tag_live"], "new": S["hd_tag_new"], "none": S["hd_tag_none"]}
    def box(lv, dt, d, u, k):
        use = f'<span></span><span class="u">{S["hd_use"]}: {u}</span>' if u else ""
        return (f'<div class="hd-box {k}"><span><span class="lv">{lv}</span><br><span class="hd-tag {k}">{tag[k]}</span></span>'
                f'<span><span class="dt">{dt}</span><br><span class="d">{d}</span></span>{use}</div>')
    arrow = '<div class="hd-arrow">▼</div>'
    t = S["hd_today_rows"]
    today = (box(*t[0]) + arrow + f'<div class="hd-pair">{box(*t[1])}{box(*t[2])}</div>' + arrow + box(*t[3]) + arrow + box(*t[4]))
    prop = arrow.join(box(lv, dt, d, "", k) for lv, dt, d, k in S["hd_prop_rows"])
    win = "".join(f"<li>{x}</li>" if x[:1].isdigit() else f'<li style="font-weight:500;color:#212121;margin-top:4px">{x}</li>' for x in S["hd_win"])
    opn = "".join(f"<li>{x}</li>" for x in S["hd_open"])
    cmp_cols = ""
    for name, rows, wins in S["hd_cmp"]:
        boxes = arrow.join(f'<div class="hd-box ext"><span class="lv">{lv}</span><span><span class="dt">{dt}</span><br><span class="d">{d}</span></span></div>' for lv, dt, d in rows)
        cmp_cols += f'<div class="hd-col"><h2>{name}</h2>{boxes}<div class="hd-note" style="margin-top:14px"><h3>{S["hd_wins"]}</h3><ol><li>{wins}</li></ol></div></div>'
    body = f'''<style>{HD_CSS}</style><div class="hdx">
  <div><h1>{S["hd_h"]}</h1><div class="sub">{S["hd_sub"]}</div></div>
  <div class="hd-cols">
    <div class="hd-col"><h2>{S["hd_today"]}</h2>{today}</div>
    <div class="hd-col"><h2>{S["hd_prop"]}</h2><div class="hd-note" style="margin-bottom:10px;border-color:#2196F3;color:#0B79D0;font-weight:500">{S["hd_add"]}</div>{prop}
      <div class="hd-note" style="margin-top:14px"><h3>{S["hd_win_h"]}</h3><ol>{win}</ol></div>
    </div>
  </div>
  <h2 class="sec">{S["hd_cmp_h"]}</h2>
  <div class="hd-cmp">{cmp_cols}</div>
</div>'''
    return tpage(S, "H-Dates", S["t_titles"]["hd1"], body).replace("height: 900px;", f"height: {H_DATES_H}px;").replace('"height":900', f'"height":{H_DATES_H}')

H_DATES_H = 1740

TSCREENS.append("H-Dates"); TBUILDERS["H-Dates"] = h_dates

# ---------- K1–K3: Share to Classroom (PM's flow in #jp_sales, 27 Dec; Google's Classroom share button guide) ----------
# Kindai keeps Google Classroom as the hub and Google Forms for the final submission in the first year, with no
# university IT involvement. The share button takes url (required), title, body, itemtype and courseid; the user signs
# in with their Google Workspace for Education account, chooses a class, and the creation dialog opens.
GS_URL = "https://learner.manabie.io/#/ai_feedback?organization_id=kindai&assignment_id=123"
GS_FORM = "https://forms.gle/kZ3example8Qd"
GS_EN = dict(
    gs_t1="Share to Classroom — the LO: the link students open and the Share to Classroom button",
    gs_t2="Share to Classroom — Google's pop-up: choose the class, check the assignment, post",
    gs_t3="Share to Classroom — the student: two independent links in the Classroom assignment",
    gs_sec="Google Classroom", gs_sec_sub="For classes that run in Google Classroom and collect the final submission in Google Forms.",
    gs_f_form="Final submission link", gs_f_form_h="Optional. Paste the Google Form (or any page) where students hand in their final version. It is added to the instructions sent to Classroom.",
    gs_f_url="Link students open", gs_f_url_h="Opens this assignment in Manabie on the web. Students who are not signed in see Kindai's sign-in page first.",
    gs_btn="Share to Classroom", gs_btn_h="Available once the LO is published. Opens Google's pop-up; nothing is posted until you press Assign there.",
    gs_sent_h="What is sent to Classroom", gs_sent=[("Link (url)", "The link students open"), ("Title (title)", "The LO name"), ("Instructions (body)", "The LO description. The teacher adds the Google Form link in Google's pop-up"), ("Type (itemtype)", "assignment")],
    gs_body_1="Use AI Feedback in Manabie to check and revise your work before you hand in the final version.", gs_body_2="Final submission: ",
    gs_steps_h="The flow", gs_steps=["The teacher creates the AI Feedback LO in Manabie.", "The teacher publishes it and presses Share to Classroom.", "Google's pop-up opens with the Manabie link, title and instructions filled in. The teacher picks the class, adds the Google Form link to the instructions and posts.", "Students open the assignment in Classroom. The Manabie link takes them to AI Feedback, where they chat with the AI, get feedback and revise, whenever they like.", "Students submit the final version through the Form link in the Classroom assignment. This does not depend on anything in Manabie."],
    gs_copy="Copy", gs_published="Published", gs_edit="Edit LO",
    gs_g_note="Google's pop-up, drawn as a wireframe for reference. Its layout and wording are Google's and follow the teacher's browser language.",
    gs_g_s1="1 · Choose class", gs_g_s2="2 · Check and post", gs_g_win="Share to Classroom", gs_g_acct="yasumoto@kindai.example", gs_g_class="Choose class", gs_g_class_v="Regional and Environmental Statistics 2026", gs_g_action="Choose action", gs_g_actions=["Create assignment", "Ask question", "Make announcement", "Create material"], gs_g_go="Go",
    gs_g_title="Title", gs_g_instr="Instructions (optional)", gs_g_attach="Attached link", gs_g_for="For", gs_g_due="Due", gs_g_due_v="No due date", gs_g_points="Points", gs_g_points_v="Ungraded", gs_g_assign="Assign", gs_g_edit="The teacher can edit every field before posting.", gs_g_typed="Typed by the teacher here: the Google Form link for the final submission.",
    gs_g_pre=["The teacher signs in with their Google Workspace for Education account.", "The assignment form opens once the class is chosen, because Manabie sends the type as assignment.", "Filled in by Manabie: the title, the instructions and the attached link.", "Added by the teacher in this pop-up: the Google Form link, in the instructions."],
    gs_s_h_cl="Classroom: the assignment", gs_s_h_login="Manabie: sign in", gs_s_h_fb="Manabie: AI Feedback", gs_s_h_form="Google Forms: submit",
    gs_s_h_a="From the Manabie link — optional, at any time, as often as the student likes", gs_s_h_b="From the Form link — the final submission, at any time",
    gs_s_note="The two links in the Classroom assignment are independent, not steps. A student can submit the Google Form without opening Manabie, and can use AI Feedback before or after.",
    gs_s_cl_bar="Google Classroom (wireframe)", gs_s_posted="Posted by Prof. Yasumoto", gs_s_open="Open in Manabie", gs_s_form="Google Forms (wireframe)",
    gs_s_login_h="Sign in to Kindai University", gs_s_google="Sign in with Google", gs_s_or="or", gs_s_id="User ID", gs_s_pw="Password", gs_s_login="Sign in", gs_s_login_n="Google sign-in only: no User ID and password form. The Organization ID screen is skipped, because the link carries the organisation.",
    gs_s_fb_bar="AI Feedback", gs_s_fb_ask="Ask the AI a question", gs_s_fb_draft="Get AI feedback on a draft", gs_s_fb_n="After sign-in the student lands on this assignment (or on their assignment list in the simpler version; not decided).",
    gs_s_back_n="The student opens the Form link in the Classroom instructions and submits the final version there. Nothing in Manabie is required first.", gs_s_form_h="Final submission", gs_s_form_file="Add file", gs_s_form_send="Submit",
)
GS_JA = dict(
    gs_t1="Classroomで共有 — LO：学生が開くリンクと「Classroomで共有」ボタン",
    gs_t2="Classroomで共有 — Googleのポップアップ：クラスを選び、課題を確認して投稿",
    gs_t3="Classroomで共有 — 学生：Classroomの課題にある2つの独立したリンク",
    gs_sec="Google Classroom", gs_sec_sub="Google Classroomで授業を運営し、最終提出をGoogleフォームで集めるクラス向けです。",
    gs_f_form="最終提出リンク", gs_f_form_h="任意。学生が最終版を提出するGoogleフォーム（または任意のページ）のURLを貼り付けます。Classroomに送る説明に追加されます。",
    gs_f_url="学生が開くリンク", gs_f_url_h="この課題をManabie（Web）で開きます。ログインしていない学生には、先に近畿大学のログイン画面が表示されます。",
    gs_btn="Classroomで共有", gs_btn_h="LOを公開すると使えます。Googleのポップアップが開きます。そこで「割り当て」を押すまで投稿されません。",
    gs_sent_h="Classroomに送る内容", gs_sent=[("リンク（url）", "学生が開くリンク"), ("タイトル（title）", "LO名"), ("説明（body）", "LOの説明。Googleフォームのリンクは、先生がGoogleのポップアップで追加します"), ("種類（itemtype）", "assignment（課題）")],
    gs_body_1="最終版を提出する前に、ManabieのAIフィードバックで内容を確認・修正してください。", gs_body_2="最終提出：",
    gs_steps_h="流れ", gs_steps=["先生がManabieでAIフィードバックのLOを作成します。", "先生がLOを公開し、「Classroomで共有」を押します。", "Googleのポップアップが開き、Manabieのリンク・タイトル・説明が入力済みになっています。先生はクラスを選び、説明にGoogleフォームのリンクを追加して投稿します。", "学生はClassroomで課題を開きます。Manabieのリンクを押すとAIフィードバックに入り、好きなときにAIに相談し、フィードバックを受けて修正できます。", "学生はClassroomの課題にあるフォームのリンクから最終版を提出します。Manabieでの操作は前提になりません。"],
    gs_copy="コピー", gs_published="公開中", gs_edit="LOを編集",
    gs_g_note="Googleのポップアップを参考としてワイヤーフレームで描いたものです。レイアウトと文言はGoogleのもので、先生のブラウザの言語で表示されます。",
    gs_g_s1="1 ・ クラスを選ぶ", gs_g_s2="2 ・ 確認して投稿", gs_g_win="Classroomで共有", gs_g_acct="yasumoto@kindai.example", gs_g_class="クラスを選択", gs_g_class_v="地域・環境統計学 2026", gs_g_action="操作を選択", gs_g_actions=["課題を作成", "質問する", "お知らせを投稿", "資料を作成"], gs_g_go="移動",
    gs_g_title="タイトル", gs_g_instr="課題の詳細（省略可）", gs_g_attach="添付リンク", gs_g_for="対象", gs_g_due="期限", gs_g_due_v="期限なし", gs_g_points="点数", gs_g_points_v="採点なし", gs_g_assign="割り当て", gs_g_edit="投稿前に、先生はすべての項目を編集できます。", gs_g_typed="先生がここで入力：最終提出用のGoogleフォームのリンク。",
    gs_g_pre=["先生は自分のGoogle Workspace for Educationアカウントでログインします。", "Manabieが種類をassignmentで送るため、クラスを選ぶと課題の作成画面が開きます。", "Manabieが入力するもの：タイトル、説明、添付リンク。", "先生がこのポップアップで追加するもの：説明の中のGoogleフォームのリンク。"],
    gs_s_h_cl="Classroom：課題", gs_s_h_login="Manabie：ログイン", gs_s_h_fb="Manabie：AIフィードバック", gs_s_h_form="Googleフォーム：提出",
    gs_s_h_a="Manabieのリンクから — 任意。いつでも、何度でも使えます", gs_s_h_b="フォームのリンクから — 最終提出。いつでも提出できます",
    gs_s_note="Classroomの課題にある2つのリンクは独立しており、順番に行う手順ではありません。学生はManabieを開かずにGoogleフォームで提出でき、AIフィードバックは提出の前でも後でも使えます。",
    gs_s_cl_bar="Google Classroom（ワイヤーフレーム）", gs_s_posted="保本先生が投稿", gs_s_open="Manabieで開く", gs_s_form="Googleフォーム（ワイヤーフレーム）",
    gs_s_login_h="近畿大学にログイン", gs_s_google="Googleでログイン", gs_s_or="または", gs_s_id="ユーザーID", gs_s_pw="パスワード", gs_s_login="ログイン", gs_s_login_n="Googleログインのみで、ユーザーIDとパスワードの入力欄はありません。リンクに組織が含まれているため、組織IDの入力画面も表示されません。",
    gs_s_fb_bar="AIフィードバック", gs_s_fb_ask="AIに質問する", gs_s_fb_draft="下書きのAIフィードバック", gs_s_fb_n="ログイン後、学生はこの課題に移動します（簡易版では課題一覧。未決定）。",
    gs_s_back_n="学生はClassroomの説明にあるフォームのリンクを開き、そこで最終版を提出します。事前にManabieで行う必要のある操作はありません。", gs_s_form_h="最終提出", gs_s_form_file="ファイルを追加", gs_s_form_send="送信",
)
JA.update(GS_JA); EN.update(GS_EN)
for _k, _t in (("gs1", "gs_t1"), ("gs2", "gs_t2"), ("gs3", "gs_t3")):
    JA["t_titles"][_k] = GS_JA[_t]; EN["t_titles"][_k] = GS_EN[_t]

GS_CSS = """
.gs-grid{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:20px;align-items:start}
.gs-card{border:1px solid #E0E0E0;border-radius:8px;padding:20px 24px;display:flex;flex-direction:column;gap:18px;background:#fff}
.gs-card h3{font-size:16px;font-weight:500;margin:0}.gs-sub{font-size:13px;color:#616161;margin:-12px 0 0}
.gs-h{font-size:12px;color:#757575;margin:6px 0 0;line-height:1.5}
.gs-row{display:flex;gap:12px;align-items:flex-start}.gs-row .field{flex:1 1 auto;min-width:0}
.gs-share{display:inline-flex;align-items:center;gap:10px;height:40px;padding:0 16px 0 6px;border:1px solid #BDBDBD;border-radius:4px;font-weight:500;font-size:14px;color:#212121;background:#fff;cursor:pointer}
.gs-ico{width:32px;height:32px;border-radius:4px;background:#F1F3F4;border:1px dashed #9E9E9E;display:flex;align-items:center;justify-content:center;color:#616161;flex:0 0 32px}
.gs-kv{display:grid;grid-template-columns:150px minmax(0,1fr);gap:8px 16px;font-size:13px}.gs-kv .k{color:#757575}
.gs-steps{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px;font-size:13px;line-height:1.5}
.gs-steps li{display:flex;gap:10px}.gs-steps .n{flex:0 0 22px;height:22px;border-radius:50%;background:#E3F2FD;color:#0B79D0;font-weight:500;font-size:12px;display:flex;align-items:center;justify-content:center}
.gs-stage{display:flex;flex-direction:column;gap:16px;padding:28px 40px;background:#F5F5F5;width:100%;height:100%;box-sizing:border-box}
.gs-note{font-size:13px;color:#616161;border:1px dashed #9E9E9E;border-radius:8px;padding:10px 14px;background:#fff}
.gs-cols{display:flex;gap:28px;justify-content:center;align-items:flex-start}
.gs-col{display:flex;flex-direction:column;gap:12px;align-items:stretch}.gs-step{font-size:14px;font-weight:500;color:#424242}
.gs-win{background:#fff;border:1px solid #BDBDBD;border-radius:10px;box-shadow:0 4px 16px rgba(0,0,0,.10);overflow:hidden;display:flex;flex-direction:column}
.gs-wbar{height:44px;flex:0 0 44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px;border-bottom:1px solid #E0E0E0;font-weight:500;font-size:14px;background:#FAFAFA}
.gs-wbody{padding:20px;display:flex;flex-direction:column;gap:14px;flex:1}
.gs-sel{height:44px;border:1px solid #BDBDBD;border-radius:4px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;font-size:14px}
.gs-lbl{font-size:12px;color:#757575;margin-bottom:4px}
.gs-box{border:1px solid #BDBDBD;border-radius:4px;padding:10px 12px;font-size:14px;line-height:1.5;overflow-wrap:anywhere}
.gs-box.fill{background:#E3F2FD;border-color:#90CAF9}
.gs-opt{padding:8px 12px;font-size:14px;border-radius:4px}.gs-opt.on{background:#E3F2FD;color:#0B79D0;font-weight:500}
.gs-pbtn{align-self:flex-end;height:36px;padding:0 20px;border-radius:4px;background:#1976D2;color:#fff;font-weight:500;font-size:14px;display:flex;align-items:center}
.gs-link{color:#1976D2;overflow-wrap:anywhere}
.gs-path{border:1px solid #E0E0E0;border-radius:10px;background:#FAFAFA;padding:12px 20px;display:flex;flex-direction:column;gap:8px}.gs-ph{font-size:14px;font-weight:500;color:#212121}
.gs-typed{background:#FFF8E1;border:1px dashed #F9A825;border-radius:3px;padding:1px 4px}
.gs-cap{font-size:12px;color:#616161;line-height:1.5;max-width:300px}
.gs-pre{margin:0;padding:0 0 0 18px;font-size:12px;color:#616161;line-height:1.6}
.gs-gbtn{height:44px;border:1px solid #BDBDBD;border-radius:4px;display:flex;align-items:center;justify-content:center;gap:10px;font-weight:500;font-size:14px}
.gs-in{height:40px;border:1px solid #BDBDBD;border-radius:4px;display:flex;align-items:center;padding:0 12px;font-size:13px;color:#9E9E9E}
.gs-or{display:flex;align-items:center;gap:10px;color:#9E9E9E;font-size:12px}.gs-or:before,.gs-or:after{content:"";flex:1;border-top:1px solid #E0E0E0}
"""

def gs_body_text(S, typed=False):
    """The instructions: the LO description from Manabie, then the Form link the teacher types in Google's pop-up."""
    tail = f'{S["gs_body_2"]}<span class="gs-link">{GS_FORM}</span>'
    return f'{S["gs_body_1"]}<br>' + (f'<span class="gs-typed">{tail}</span>' if typed else tail)

def gs_share_btn(S):
    return f'<span class="gs-share"><span class="gs-ico">{mi("share", 18)}</span>{S["gs_btn"]}</span>'

def gs_setup(S, L):
    """K1 — the LO in the course: a Google Classroom section with the link students open and the Share to
    Classroom button (no Final submission link field: the teacher adds the Form link in Google's pop-up; PM, 29 Dec); what is sent; the six steps of the flow."""
    steps = "".join(f'<li><span class="n">{i + 1}</span><span>{t}</span></li>' for i, t in enumerate(S["gs_steps"]))
    ro = ' style="background:#F5F5F5;color:#616161;border-color:#E0E0E0"'
    f_url = field(S["gs_f_url"], f'<span class="num" style="font-size:13px">{GS_URL}</span>', extra=ro)
    body = f'<style>{NF_CSS}{GS_CSS}</style>' + tnav(S, "cm") + f"""<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "K-Share", [(S["t_cm"], tfn("T-Courses", L)), (S["t_course_name"], tfn("C-Syllabus", L)), (S["nf_lo_crumb"], tfn("C-Syllabus", L)), (S["nf_lo"], None)])}
  <div class="tphead"><h1 style="display:flex;align-items:center;gap:10px"><span class="lm-type" style="width:32px;height:32px">{mi("rateReview", 18)}</span>{S["nf_lo"]}<span class="tchip type">{S["t_type_fb"]}</span><span class="tchip published">{S["gs_published"]}</span></h1>
    <div class="acts"><a class="tbtn outlined" href="{tfn("T-Material", L)}">{mi("edit", 18)}{S["gs_edit"]}</a><a href="{tfn("K-Google", L)}" style="color:inherit">{gs_share_btn(S)}</a></div></div>
  <div class="gs-grid">
    <div class="gs-card">
      <h3>{S["gs_sec"]}</h3><p class="gs-sub">{S["gs_sec_sub"]}</p>
      <div><div class="gs-row">{f_url}<span class="tbtn outlined" style="margin-top:4px;flex:0 0 auto">{mi("contentCopy", 18)}{S["gs_copy"]}</span></div><p class="gs-h">{S["gs_f_url_h"]}</p></div>
      <div><a href="{tfn("K-Google", L)}" style="color:inherit">{gs_share_btn(S)}</a><p class="gs-h">{S["gs_btn_h"]}</p></div>
    </div>
    <div class="gs-card"><h3>{S["gs_steps_h"]}</h3><ol class="gs-steps">{steps}</ol></div>
  </div>
</div>
</div>"""
    return tpage(S, "K-Share", S["t_titles"]["gs1"], body)

def gs_google(S, L):
    """K2 — Google's pop-up as a wireframe: choose the class and Create assignment, then the assignment form
    with the title, instructions and link already filled in; the teacher can edit before posting."""
    opts = "".join(f'<div class="gs-opt{" on" if i == 0 else ""}">{t}</div>' for i, t in enumerate(S["gs_g_actions"]))
    pre = "".join(f"<li>{t}</li>" for t in S["gs_g_pre"])
    w1 = (f'<div class="gs-win" style="width:420px"><div class="gs-wbar"><span>{S["gs_g_win"]}</span><span style="font-weight:400;font-size:12px;color:#757575">{S["gs_g_acct"]}</span></div>'
          f'<div class="gs-wbody"><div><div class="gs-lbl">{S["gs_g_class"]}</div><div class="gs-sel"><span>{S["gs_g_class_v"]}</span>{mi("expandMore", 20, "#757575")}</div></div>'
          f'<div><div class="gs-lbl">{S["gs_g_action"]}</div><div style="border:1px solid #E0E0E0;border-radius:4px;padding:4px">{opts}</div></div>'
          f'<span class="gs-pbtn">{S["gs_g_go"]}</span></div></div>')
    def row(l, v, fill=False):
        return f'<div><div class="gs-lbl">{l}</div><div class="gs-box{" fill" if fill else ""}">{v}</div></div>'
    link = f'<span class="gs-link">{GS_URL}</span>'
    w2 = (f'<div class="gs-win" style="width:620px"><div class="gs-wbar"><span>{S["gs_g_actions"][0]}</span><a class="gs-pbtn" style="height:30px;align-self:center;color:#fff" href="{tfn("K-Student", L)}">{S["gs_g_assign"]}</a></div>'
          f'<div class="gs-wbody">{row(S["gs_g_title"], S["nf_lo"], True)}{row(S["gs_g_instr"], gs_body_text(S, typed=True), True)}<div class="gs-cap" style="max-width:none;margin-top:-8px"><span class="gs-typed" style="padding:0 6px">&nbsp;</span> {S["gs_g_typed"]}</div>{row(S["gs_g_attach"], link, True)}'
          f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px">{row(S["gs_g_for"], S["gs_g_class_v"])}{row(S["gs_g_due"], S["gs_g_due_v"])}{row(S["gs_g_points"], S["gs_g_points_v"])}</div>'
          f'<div class="gs-cap" style="max-width:none">{S["gs_g_edit"]}</div></div></div>')
    body = (f'<style>{GS_CSS}</style><div class="gs-stage"><div class="gs-note">{S["gs_g_note"]}</div><div class="gs-cols" style="margin-top:12px">'
            f'<div class="gs-col"><span class="gs-step">{S["gs_g_s1"]}</span>{w1}<ul class="gs-pre" style="max-width:400px">{pre}</ul></div>'
            f'<div class="gs-col"><span class="gs-step">{S["gs_g_s2"]}</span>{w2}</div></div></div>')
    return tpage(S, "K-Google", S["t_titles"]["gs2"], body)

def gs_student(S, L):
    """K3 — the student's path: the Classroom assignment, Kindai's sign-in with Google (no Organization ID
    screen), the AI Feedback assignment, then back to Classroom and the Google Form."""
    def win(bar, inner):
        return f'<div class="gs-wbar"><span>{bar}</span></div><div class="gs-wbody">{inner}</div>'
    def head(h, sub):
        return f'<div style="font-size:17px;font-weight:500">{h}</div><div style="font-size:12px;color:#757575;margin-top:-8px">{sub}</div>'
    def tile(icon, text, extra=""):
        return f'<div class="gs-box" style="display:flex;gap:10px;align-items:center;{extra}">{mi(icon, 20, "#1976D2")}{text}</div>'
    cl = win(S["gs_s_cl_bar"], head(S["nf_lo"], S["gs_s_posted"]) + f'<div style="font-size:13px;line-height:1.6">{gs_body_text(S)}</div>'
             f'<div class="gs-box fill" style="display:flex;gap:10px;align-items:center">{mi("link", 20, "#1976D2")}<span><b style="font-weight:500">{S["gs_s_open"]}</b><br><span style="font-size:11px;color:#616161">learner.manabie.io</span></span></div>')
    lg = win("Manabie", f'<div style="font-size:17px;font-weight:500;text-align:center;margin-top:8px">{S["gs_s_login_h"]}</div>'
             f'<div class="gs-gbtn" style="border-color:#1976D2;color:#1976D2">{mi("person", 20)}{S["gs_s_google"]}</div>'
             '')
    fb = win(S["gs_s_fb_bar"], head(S["nf_lo"], S["t_course_name"]) + tile("spark", S["gs_s_fb_ask"]) + tile("rateReview", S["gs_s_fb_draft"]))
    fm = win(S["gs_s_form"], head(S["gs_s_form_h"], S["nf_lo"]) + tile("cloudUp", S["gs_s_form_file"], "border-style:dashed")
             + f'<span class="gs-pbtn" style="align-self:flex-start">{S["gs_s_form_send"]}</span>')
    def col(h, w, cap="", width=300, height=300):
        return (f'<div class="gs-col" style="width:{width}px"><span class="gs-step">{h}</span><div class="gs-win" style="height:{height}px">{w}</div>'
                + (f'<div class="gs-cap" style="max-width:{width}px">{cap}</div>' if cap else "") + '</div>')
    arrow = f'<span style="align-self:center;color:#9E9E9E;font-size:28px;margin-top:20px">→</span>'
    path_a = (f'<div class="gs-path"><div class="gs-ph">{S["gs_s_h_a"]}</div><div style="display:flex;gap:20px;align-items:flex-start">'
              f'{col(S["gs_s_h_login"], lg, S["gs_s_login_n"], height=238)}{arrow}{col(S["gs_s_h_fb"], fb, S["gs_s_fb_n"], height=238)}</div></div>')
    path_b = (f'<div class="gs-path"><div class="gs-ph">{S["gs_s_h_b"]}</div><div style="display:flex;gap:20px;align-items:flex-start">'
              f'{col(S["gs_s_h_form"], fm, S["gs_s_back_n"], height=238)}</div></div>')
    body = (f'<style>{GS_CSS}</style><div class="gs-stage" style="padding:18px 40px;gap:10px"><div class="gs-note">{S["gs_s_note"]}</div><div style="display:flex;gap:36px;align-items:flex-start">'
            f'{col(S["gs_s_h_cl"], cl, "", width=340, height=420)}<div style="display:flex;flex-direction:column;gap:12px;flex:1">{path_a}{path_b}</div></div></div>')
    return tpage(S, "K-Student", S["t_titles"]["gs3"], body)

for _n, _b in (("K-Share", gs_setup), ("K-Google", gs_google), ("K-Student", gs_student)):
    TSCREENS.append(_n); TBUILDERS[_n] = _b

def a_task_card(S, compact=False):
    rows = "".join("<tr>" + "".join(f"<td class=num>{c}</td>" for c in r) + "</tr>" for r in S["a_t_rows"])
    chip = "" if compact else f'<span class="chip neutral" style="height:28px;flex:0 0 auto">{ic("sparkle",14)}{S["a_level_chip"]}</span>'
    return f"""<div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:12px"><div style="min-width:0;flex:1"><p class="cap">{S["a_t_task"]}</p><h2 class="h3">{S["a_t_title"]}</h2><p class="b2 muted">{S["a_t_goal"]}</p></div>{chip}</div>
    <p class="b1" style="font-weight:700">{S["a_t_q"]}</p>
    <table class="m" style="font-size:13px"><thead><tr>{"".join(f"<th>{c}</th>" for c in S["a_t_cols"])}</tr></thead><tbody>{rows}</tbody></table>
    <p class="cap" style="display:flex;align-items:center;gap:6px">{ic("alert",14)}{S["a_t_think"]}</p>
  </div>"""

def a_dialogue(S, L):
    """Ask-back mode, step 2: the locked first idea beside the Socratic dialogue — every AI turn is a question
    about numbers compared, conditions, evidence; 'just tell me the answer' gets a question about what to check.
    Each turn is tagged with its move (frame / evidence / another view / revise) and stored with the prompt and
    model version. Answer level 0."""
    moves = dict(S["a_moves"])
    turns = "".join(f'<div style="display:flex;flex-direction:column;gap:4px;align-items:{"flex-end" if who == "u" else "flex-start"}"><span class="amv">{ic("sparkle",11)}{m} {moves[m]} ・ T{i + 1}</span><div class="bub {who}">{txt}</div></div>' for i, (who, txt, m) in enumerate(S["a_chat"]))
    views = "".join(f'<button class="chip pick" onClick="{{{{v{i}}}}}">{v}</button>' for i, v in enumerate(S["a_views"]))
    body = header(S, "A-Dialogue", S["a_titles"]["dlg"], crumb=S["a_crumb"], back_href=fn("Main", L)) + f"""
<div class="body"><div style="display:flex;gap:16px;width:1120px;margin:0 auto;align-items:flex-start">
  <div style="width:400px;flex:0 0 400px;display:flex;flex-direction:column;gap:16px">
    <sc-if value="{{{{open}}}}" hint-placeholder-val="{{{{true}}}}"><div class="card" style="padding:16px 20px;display:flex;flex-direction:column;gap:10px">
      <p class="sub1">{S["a_idea_h"]}</p>
      <textarea class="ta" style="min-height:110px" defaultValue="{{{{idea}}}}" onInput="{{{{onIdea}}}}">{S["a_idea_v"]}</textarea>
      <p class="cap">{S["a_views_h"]}</p><div class="crit">{views}</div>
      <p class="cap">{S["a_lock_first"]}</p>
      <button class="btn primary" style="align-self:flex-end" onClick="{{{{lock}}}}">{ic("sparkle",18,"#fff")}{S["a_idea_lock"]}</button>
    </div></sc-if>
    <sc-if value="{{{{locked}}}}" hint-placeholder-val="{{{{false}}}}"><div class="card" style="padding:16px 20px;display:flex;flex-direction:column;gap:8px"><p class="sub1" style="display:flex;align-items:center;gap:6px">{ic("check",16,"#1f7a4d",2.6)}{S["a_idea_locked"]}</p><div class="alock">{{{{idea}}}}</div></div></sc-if>
    {a_task_card(S, compact=True)}
  </div>
  <div class="card" style="flex:1;padding:20px 24px;display:flex;flex-direction:column;gap:14px;background:#f7f8fc">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><span class="cap">{S["a_chat_hint"]}</span><span class="chip neutral">{S["a_level_chip"]}</span></div>
    <sc-if value="{{{{open}}}}" hint-placeholder-val="{{{{true}}}}"><p class="b2 muted" style="padding:24px;text-align:center">{S["a_lock_first"]}</p></sc-if>
    <sc-if value="{{{{locked}}}}" hint-placeholder-val="{{{{false}}}}">
    <div style="display:flex;flex-direction:column;gap:12px">{turns}</div>
    <div class="chatin"><input placeholder="{S["a_chat_ph"]}"><button class="btn primary" style="height:38px;padding:0 16px">{ic("right",18,"#fff",2.4)}</button></div>
    <div style="display:flex;justify-content:flex-end"><a class="btn primary" href="{fn("A-Revise", L)}">{S["a_to_revise"]}{ic("right",18,"#fff",2.4)}</a></div>
    </sc-if>
  </div>
</div></div>"""
    logic = """state = { locked: false, idea: %s };
  renderVals() {
    const v = { open: !this.state.locked, locked: this.state.locked, idea: this.state.idea, onIdea: (e) => this.setState({ idea: e.target.value || "" }), lock: () => { if (this.state.idea.trim()) this.setState({ locked: true }); } };
    %s.forEach((t, i) => { v["v" + i] = () => this.setState({ idea: t }); });
    return v;
  }""" % (json.dumps(S["a_idea_v"], ensure_ascii=False), json.dumps(S["a_views"], ensure_ascii=False))
    return page(S, S["a_titles"]["dlg"], body, logic)

def a_revise(S, L):
    """Ask-back mode, step 3: the first idea (locked) beside the REVISED EXPLANATION, then the REFLECTION —
    what changed and what cannot be claimed yet — and Submit. All four fields are stored separately under the
    task ID so the teacher can rate the change in thinking."""
    body = header(S, "A-Revise", S["a_titles"]["rev"], crumb=S["a_crumb"], back_href=fn("A-Dialogue", L)) + f"""
<div class="body"><div class="col" style="width:1000px">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
    <div class="card" style="padding:16px 20px;display:flex;flex-direction:column;gap:8px"><p class="sub1" style="display:flex;align-items:center;gap:6px">{ic("check",16,"#1f7a4d",2.6)}{S["a_idea_locked"]}</p><div class="alock">{S["a_idea_v"]}</div></div>
    <div class="card" style="padding:16px 20px;display:flex;flex-direction:column;gap:8px"><p class="sub1">{S["a_rev_h"]}</p><textarea class="ta" style="min-height:110px">{S["a_rev_v"]}</textarea></div>
  </div>
  <div class="card" style="padding:16px 20px;display:flex;flex-direction:column;gap:8px"><p class="sub1">{S["a_ref_h"]}</p><textarea class="ta" style="min-height:90px">{S["a_ref_v"]}</textarea>
    <p class="cap">{S["a_saved_note"]}</p>
    <sc-if value="{{{{open}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;justify-content:flex-end;gap:12px;align-items:center"><button class="btn primary" onClick="{{{{submit}}}}">{S["a_submit"]}{ic("right",18,"#fff",2.4)}</button></div></sc-if>
  </div>
  <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{false}}}}"><div class="card" style="padding:20px 24px;display:flex;flex-direction:column;gap:10px;border:1px solid #c9d3f5">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px"><p class="sub1">{S["a_hist_h"]}</p><span class="chip done" style="height:28px">{ic("check",14,"#1f7a4d",2.6)}{S["a_submitted"]}</span></div>
    <div class="chk" style="cursor:default"><span class="tt"><b>{S["a_idea_h"]}</b><span class="cap">{S["a_idea_v"]}</span></span></div>
    <div class="chk" style="cursor:default"><span class="tt"><b>{S["a_rev_h"]}</b><span class="cap">{S["a_rev_v"]}</span></span></div>
    <div class="chk" style="cursor:default"><span class="tt"><b>{S["a_ref_h"]}</b><span class="cap">{S["a_ref_v"]}</span></span></div>
    <div class="fb-card" style="background:#eef1ff;border-color:#dfe4ff"><p class="sub1" style="font-size:14px">{S["a_hist_rating_h"]}</p><p class="b2">{S["a_hist_rating"]}</p></div>
    <p class="cap">{S["a_hist_note"]}</p>
    <div style="display:flex;justify-content:flex-end"><a class="btn neutral" href="{tfn("A-Rate", L)}">DEMO → {S["a_rate_title"]}</a></div>
  </div></sc-if>
</div></div>"""
    logic = """state = { done: false };
  renderVals() { return { open: !this.state.done, done: this.state.done, submit: () => this.setState({ done: true }) }; }"""
    return page(S, S["a_titles"]["rev"], body, logic)

A_RATE_LOGIC = """state = { r: [0, 0, 0, 0], share: false };
  renderVals() {
    const v = { sh: this.state.share ? "on" : "", toggleSh: () => this.setState({ share: !this.state.share }) };
    this.state.r.forEach((lv, i) => { for (let k = 0; k < 4; k++) { v["c" + i + "_" + k] = lv === k ? "on" : ""; v["s" + i + "_" + k] = () => { const r = this.state.r.slice(); r[i] = k; this.setState({ r }); }; } });
    return v;
  }"""

def a_rate(S, L):
    """Teacher side of the ask-back mode ([S33] teacher features): first idea and revised explanation side by
    side, the dialogue turns with the ones cited as evidence, a rating per school-defined criterion with
    'unrated' distinct from zero, the reason, the criteria version and prompt / model version stamped, and
    'share this rating with the student'. Not auto-grading: an AI rating, if ever shown, is a candidate."""
    moves = dict(S["a_moves"])
    turns = "".join(f'<div class="titem" style="align-items:flex-start"><span class="cbx-td{" on" if i in (1, 3) else ""}" style="margin-top:3px"></span><span class="num cell-muted" style="width:28px;flex:0 0 28px">T{i + 1}</span><span style="flex:1"><span class="cell-muted" style="font-size:12px">{"生徒" if (who == "u" and S["lang"] == "ja") else ("Student" if who == "u" else "AI")} ・ {moves[m]}</span><br>{txt}</span></div>' for i, (who, txt, m) in enumerate(S["a_chat"]))
    def seg(i):
        return "".join('<button class="{{c%d_%d}}" style="border:0;background:none;font:inherit;cursor:pointer" onClick="{{s%d_%d}}">%s</button>' % (i, k, i, k, lv) for k, lv in enumerate(S["a_levels"]))
    crit = "".join(f'<div class="setting"><span class="setting-label" style="font-weight:500">{c}</span><div class="tseg" role="group">{seg(i)}</div></div>' for i, c in enumerate(S["a_crit"]))
    body = tnav(S, "course") + f"""<div class="tmain">
<div class="tscroll">
  {tcrumbs(S, "A-Rate", [(S["t_course"], "#"), (S["a_rate_crumb"], tfn("T-Queue", L)), (S["a_t_title"], None)])}
  <div class="tphead"><h1>{S["a_rate_title"]}<span class="tchip type">{mi("rateReview", 14)}{S["a_t_title"]}</span></h1><div class="acts"><span class="tbtn contained">{S["a_rate_save"]}</span></div></div>
  <div class="grade-layout">
    <div class="info-panel">
      <div class="info-sec"><h3>{S["t_sub_info"]}</h3><dl class="info-rows"><dt>{S["a_rate_reviewer"]}</dt><dd>{S["a_rate_reviewer_v"]}</dd><dt>{S["a_rate_student"]}</dt><dd>{S["a_rate_student_v"]}</dd><dt>{S["a_rate_task"]}</dt><dd>{S["a_t_title"]}</dd><dt>{S["a_rate_ver"]}</dt><dd class="num">{S["a_rate_ver_v"]}</dd><dt>{S["a_rate_prompt"]}</dt><dd class="num">{S["a_rate_prompt_v"]}</dd></dl></div>
      <div class="info-sec"><h3>{S["a_rate_crit_h"]}</h3><div class="settings-list">{crit}</div></div>
      <div class="info-sec"><h3>{S["a_rate_reason"]}</h3>{field("", S["a_rate_reason_v"], area=True)}
        <button class="switch {{{{sh}}}}" onClick="{{{{toggleSh}}}}" style="margin-top:10px"><span class="track"></span><span>{S["a_rate_share"]}</span></button>
        <p class="helper" style="margin:8px 0 0">{S["a_rate_note"]}</p></div>
    </div>
    <div class="report">
      <div class="report-head"><strong style="font-weight:500">{S["a_rate_first"]} / {S["a_rate_revised"]}</strong></div>
      <div class="q-item" style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
        <div><span class="q-no">{S["a_rate_first"]}</span><div class="q-answer" style="margin-top:8px">{S["a_idea_v"]}</div></div>
        <div><span class="q-no">{S["a_rate_revised"]}</span><div class="q-answer" style="margin-top:8px;border-color:#9ddcbb;background:#f3fbf6">{S["a_rev_v"]}</div><p class="q-prompt" style="margin:10px 0 0;font-size:13px;color:#616161">{S["a_ref_h"]}: {S["a_ref_v"]}</p></div>
      </div>
      <div class="q-item"><div class="q-top"><span class="q-no">{S["a_rate_turns"]}</span></div>{turns}</div>
    </div>
  </div>
</div>
</div>"""
    return tpage(S, "A-Rate", S["a_titles"]["rate"], body, logic=A_RATE_LOGIC)

ASCREENS = ["A-Dialogue", "A-Revise", "A-Rate"]  # A-Idea merged into A-Dialogue (3 Nov, PM)
ABUILDERS = {"A-Dialogue": a_dialogue, "A-Revise": a_revise, "A-Rate": a_rate}
for _a in ("A-Dialogue", "A-Revise"):
    TO_MOBILE[_a] = _a; TO_PC[_a] = _a

# ---------- write ----------
boards, order = {}, []
titles = ["1 · Course — Feedback LO in the LO list", "2 · Assignment — submit (opened with #second from the returned screen: the second submission)", "3 · Submitted — teacher reviewing (the second submission waits the same way)",
          "4 · Returned — approved feedback (draft 1)",
          "7 · Returned (draft 2) — fixed-since-last-time chips on the cards", "8 · To-do — awaiting resubmission", "9 · Ask AI from a comment — ask-back only (3 Nov)", "4b · Feedback on a draft before submission — not a submission (3 Nov)"]
ROW_Y = {"ja": 0, "en": 1400}
for lang, S in (("ja", JA), ("en", EN)):
    for i, screen in enumerate(SCREENS):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(BUILDERS[screen](S, lang))
        boards[name] = {"x": i * (W + GAP), "y": ROW_Y[lang], "w": W, "h": H,
                        "title": titles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)

# mobile rows
MW, MH, MGAP = 375, 812, 80
MROW_Y = {"ja": 2900, "en": 4100}
mtitles = ["M1 · LO list under the topic", "M2 · Assignment — submit by snap or file / photos, or ask the AI a question first, expanding in place", "M4 · Snap and crop, page by page",
           "M5 · Pages — check & submit", "M5b · Read-check — unconfirmed spans, tap to correct (3 Nov)", 
           "M8 · Submitted — teacher reviewing", "M9 · Returned — tap an underline (the comment sheet opens on tap)", "M11 · Ask AI from a comment — ask-back only (3 Nov)", "M12 · Feedback on a draft before submission (3 Nov)"]
for lang, S in (("ja", JA), ("en", EN)):
    for i, screen in enumerate(MSCREENS):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(MBUILDERS[screen](S, lang))
        boards[name] = {"x": i * (MW + MGAP), "y": MROW_Y[lang], "w": MW, "h": MH,
                        "title": mtitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)

# teacher (Back Office) rows
TW, TH, TGAP = 1440, 900, 80
TROW_Y = {"ja": 5400, "en": 7000}
ttitles = ["T1 · Book detail — the tree, Add LO", "T2 · Add Learning Objective — AI Feedback type, its settings",
           "T3 · Created → LO content — material, rubric", "T4 · LO settings tab — what the dialog collected, read-only",
           "T6 · Course Management — the course list, two courses on one book, Add course, Share Access (join by QR)", "T7 · Course detail — Books tab, the book that carries the dates; ⋮ with Share Access; Student tab, Extend due date (V2)", "T8 · Learning Objectives Availability — start, end and resubmission per LO, per course; an LO with no window yet",
           "T9 · Submission Grading — the queue, filtered to AI Feedback", "T11 · The LO's submissions — same table, one LO", "T12 · Review and return — the grading layout",
           "T14 · Group Dashboard — LO Dashboard, AI Feedback in the student × LO matrix", "T15 · Student Dashboard — one student's AI Feedback",
           "T16 · AI Dashboard — production's AI Tutor Dashboard with AI Feedback as the code has it: feedback snaps, the AI Tutor Assignment, and a thread viewer"]
ttitles.append("T17 · Bulk import of submissions — the teacher-only mode: ZIP / CSV keyed by the external ID, names dropped, AI check auto-starts (3 Nov)")
ttitles.append("T18 · AI Tutor question detail — production's page behind the chat history's Created At link: the info rows, one tab per snapped question, AI Response with the Hint / Solution toggle (27 Nov)")
ttitles.append("N1 · New course flow — a new course: the Syllabus tab is empty, Add syllabus by hand (19 Nov direction)")
ttitles.append("N2 · New course flow — Course › Syllabus: the tree with start / due / end per LO, completion and average score; Edit dates; dates per class")
ttitles.append("N3 · New course flow — Add LO from the tree: type picker, the three dates in the dialog, settings")
ttitles.append("N4 · New course flow — an LO opened from the tree: its dates with class and student overrides (Edit dates), counts, and the students")
ttitles.append("N5 · New course flow — Course › Class: the classes of the course, a join code and QR per class")
ttitles.append("N6 · Student app — joining a class: scan the QR or enter the code, confirm, joined")
ttitles.append("H1 · Hierarchy of dates — today, proposed for AI Feedback, and Moodle and Canvas for comparison")
ttitles.append("K1 · Share to Classroom — the LO: the link students open and the Share to Classroom button; the flow")
ttitles.append("K2 · Share to Classroom — Google's pop-up (wireframe): choose the class, check the pre-filled assignment, post")
ttitles.append("K3 · Share to Classroom — the student: from the Classroom assignment, AI Feedback in Manabie (Google sign-in) and the Google Form are two independent links")
_TT = dict(zip(TSCREENS, ttitles)); _TI = {x: i for i, x in enumerate(TSCREENS)}
TSCREENS[:] = [x for x in TSCREENS if x not in RETIRED]
ttitles = [_TT[x] for x in TSCREENS]
for lang, S in (("ja", JA), ("en", EN)):
    for screen in TSCREENS:
        i = _TI[screen]
        CUR = screen
        name = tfn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(TBUILDERS[screen](S, lang))
        boards[name] = {"x": i * (TW + TGAP), "y": TROW_Y[lang] + (300 if screen == "H-Dates" and lang == "en" else 0), "w": TW, "h": H_DATES_H if screen == "H-Dates" else TH,
                        "title": _TT[screen] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)

# AI Practice rows (24 Sep): the Similar Questions Practice LO across Back Office, PC and mobile
PROW_Y = {"ja": 8800, "en": 10500}
ptitles = ["P1 · Add LO — the Similar Questions Practice type, the required linked source LO",
           "P2 · Source LO settings — Available as practice source, locked once sets exist; Linked by",
           "P3 · Practice LO detail — linked LO, sets created, no completion status, no override",
           "P4 · Student PC — the practice LO: sets, questions done and correct; the CTA follows the selected set",
           "P5 · Student PC — crop the PDF with the Mana AI frames, then 演習をつくる",
           "P6 · Student PC — 切り取った範囲: detected questions, a per-question count capped by the shallowest stock; DEMO no-match",
           "P7 · Student PC — creating (retrieval, not generation)",
           "P8 · Student PC — practice: one attempt per question, explanation, round end",
           "P9 · Student PC — print the set",
           "P10 · Mobile — the practice LO screen", "P11 · Mobile — crop the PDF", "P12 · Mobile — 切り取った範囲", "P13 · Mobile — creating", "P14 · Mobile — practice"]
PSCREENS_ALL = PSCREENS_T + PSCREENS_W + PSCREENS_M
PSIZE = {**{k: (TW, TH) for k in PSCREENS_T}, **{k: (W, H) for k in PSCREENS_W}, **{k: (MW, MH) for k in PSCREENS_M}}
PX = {}
for lang, S in (("ja", JA), ("en", EN)):
    x = 0
    for i, screen in enumerate(PSCREENS_ALL):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(PBUILDERS[screen](S, lang))
        w, h = PSIZE[screen]
        boards[name] = {"x": x, "y": PROW_Y[lang], "w": w, "h": h,
                        "title": ptitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)
        PX[screen] = x
        x += w + 80

NW = 560
MNW = 375
TNW = 640
TNOTES = {
    "tc1": "COURSE MANAGEMENT (PM, 22 Sep: the submission start and due date are managed on the Course Management page; the book is linked to the course; the course's window gates student submissions). This is CourseList as the syllabus squad renders it (CourseList.tsx / CourseTable.tsx): the page title, the keyword search, コースの追加 Add course, and the table — Course Name with its avatar (a link into the course), Teaching Method (個別 Individual / 集団 Group), Course Type, Subject. Two courses carry the statistics book: the Thursday class and a Friday class. Both link the same book (T1), both list the same LOs, and each sets its own dates on T8 — that is the 'multiple schedule management' the move to the course buys, and why the LO dialog (T2) and the LO settings tab (T4) no longer carry dates. Nothing on this board is new for AI Feedback; the AI Feedback LO is just one more learning objective whose window the course sets. JOIN BY QR CODE (comment, 23 Sep: add a way for students to join the class by QR code, the function the AI Tutor page already has): the share icon at the end of each course row is the AI Tutor class list's (ClassListTable.tsx: MIconButtonBase + ShareIcon → AIClassShare), and it opens production's アクセスを共有 Share Access dialog as it is — the QR code the student scans to join (QRCode.toCanvas of the class code, error correction H; here a real QR of the code 7QK4M2) with ダウンロード Download, then コード Code, the same code typed instead, with コピー Copy and its snackbar. Scanning it enrols the student in the course, so the course's LOs — the AI Feedback LO among them — appear on their course tab from each LO's start date (T8). Click the share icon — it works; T7 has the same dialog behind its Share Access button. ADD COURSE (comment, 23 Sep: the add-course UX flow, from production): コースの追加 Add course opens DialogUpsertCourse — a full-screen dialog (MDialogCustom fullScreen) with the form on one paper (CourseForm), the fields in production's order: the course icon (AvatarInputHF, 112px, the camera button), a dashed divider, コース名 Course Name (required), 拠点 Location (SelectLocationInputHF — chips; a location tree dialog behind it), コース指導法種別 Teaching Method (required; 個別 Individual / 集団 Group; changing it later asks for confirmation), コースタイプ Course Type, 科目 Subject, 教材 Book (multiple; production also shows an AI学習 Adaptive switch when that feature setting is on — left out here, PM 23 Sep). It is drawn filled in: a third class of the statistics course, linking the same book — 保存 Save adds it to the list (highlighted, 1-5 / 5) with production's 正常に作成されました snackbar (commonMessage.createdSuccess); キャンセル Cancel closes. The book is linked at creation, or later from ⋮ › Assign Books on T7; the course's dates then follow on T8. Nothing here is new for AI Feedback. Click the first course →",
    "tc2": "CourseDetail (CourseDetail.tsx), landing on its Books tab as production does when the course-book setting is on: breadcrumb コース管理 / course, the course name with its ⋮ (Edit, Assign Books), the tabs 教材 Books · 学習計画 Study Plan · レッスン Lesson · 生徒 Student · クラス Class · 設定 Settings, then the Books tab's own head and the book table (production also shows an info alert here, courseBook.infoMessage, about setting availability dates per book — removed, PM 23 Sep) (CourseBookListTable: one column, Book Name, a link). This is where the book gets linked to the course (Assign Books under ⋮, AssignBooksDialog) — the link the PM's decision rests on. the ⋮ opens production's menu — 編集する Edit, 教材を割り当てる Assign Books — with アクセスを共有 Share Access added as its third item (PM, 23 Sep: in the 3-dot menu, not a button); it opens the AI Tutor class page's QR dialog (AIClassShare.tsx) for this course: the student scans the QR or types the code to join, and sees the course's LOs from their start dates. THE STUDENT TAB (comment, 23 Sep: add the student list here — who joined by code or was added manually). Click 生徒 Student — it works: production's StudentTab.tsx as it is — 生徒情報 Student Info with its 変更 Action menu (assign to class, assign study plans, …), the student-name search with the 学年度 / クラス / 学校 / 拠点 filter chips, and StudentsListTable's columns: Student Name (a link to the student's dashboard, T15), Academic Year, Location, Enrollment Date (yyyy/LL/dd - yyyy/LL/dd, the student's course period), Class, School, Study Plan — production's columns, nothing added. A 参加方法 Joined via column (QR code / code entered / added manually) was drawn and dropped: for AI Feedback nothing downstream depends on how a student got in (PM, 23 Sep: no separate column required). Seven students, five of whom joined by QR or code on the first two Thursdays; the last one has no class yet. NO STUDY PLAN COLUMN (24 Sep: the dates on T8 auto-create the course's study plan in the back end and every enrolled student — QR-joined ones included — is on it, so there is nothing to assign and nothing to show a university tenant; production's Study Plan column is hidden here). EXTEND DUE DATE, A V2 PROPOSAL (24 Sep: per-student extension is common in higher education — Canvas, Moodle — and lives at the study plan's student level, never in the course's dates): the calendar icon at the end of each row opens 期限の延長 for that student — the course's AI Feedback LOs with their window, and one editable end date for this student, the first drawn a week later; the course's dates on T8 do not move. 保存 Save closes it with a snackbar and marks the row 締切延長あり. Click the icon on any row — it works. Click the book →",
    "tc3": "LEARNING OBJECTIVES AVAILABILITY (CourseBookDetail.tsx → CourseBookDetailContent → LOAvailabilityTable), production's page for exactly this: per course, per book, the start and end date of every LO in the book, in one table — Chapter Name, Topic Name, LO Name (with its type icon), Start Date, End Date — with chapter and topic cells merged over their rows, 編集 Edit Date switching every date cell to an input (yyyy/mm/dd, hh:mm) and the actions to キャンセル / 保存, and インポート/エクスポート for CSV (useImportCSVLOAvailability / useExportCSVLOAvailability). Save posts BulkUpdateLOAvailability and shows the success snackbar (click 編集, then 保存 — both work). WHAT THE AI FEEDBACK LOs GET HERE: nothing new in kind — their window is a Start Date and an End Date like any LO's, and the End Date is the due date: the LO shows on the student's course tab from the start date and is not clickable before it; it enters the To-do on the start date; submission and replacement run until the end date; the teacher reviews after it; a late submission is refused unless this end date is extended here (PM, 22 Sep). ONE ADDED COLUMN, A PROPOSAL: 再提出締切 Resubmission Due, shown only for LOs whose 再提出を許可する switch is on (T2/T4) — the PM left 'where the resubmission date lives' open when dates moved to the course, and this is the one place all the LO's dates can sit together; it is drawn to be decided, not decided. DATA SOURCE (PM, 24 Sep: start and end dates should be based on the study plan backend): the Start Date and End Date here are the course's study plan items' available_from / available_to — the same rows Study Plan Management edits — not a separate availability table. Save writes them to the study plan; a change made in 学習計画管理 Study Plan Management shows here, and the student's course tab, To-do and the dashboards all read the same dates. The proposed Resubmission Due would be one more study-plan-item field. AN LO WITH NO WINDOW YET: the last row, 第9回 演習レポート（追加）, was added to the book after the dates were set — its Start and End are empty and a warning line says it is shown to students from publish until dates are entered; in edit mode its inputs are empty. The alert at the top says this book is assigned to two courses, that availability is set per course, and that the dates are the study plan's; the Friday class has its own copy of this page with later dates (T4 lists both). Production's Chapter/Topic/LO values here match T1's tree and T13's dashboard rows; the dates match the student's course tab (screen 1: 第7回 11月6日 公開, 第8回 11月20日から) and the Topic Dashboard's 開始 / 締切 line.",
    "t1": "TEACHER, BACK OFFICE — rebuilt on 19 Sep against the prototype generated from production (school-portal-admin, syllabus squad). This is BookDetail as the code renders it: breadcrumb Book Management / book, the book title with its status chip and Add chapter top-right, chapters as accordions (blue left edge when open, N Topic(s), ↑ ↓ ⋮), topics as accordions inside them, and each learning material as a row with its type tile, the name as a link, the AI Tutor sparkle where that is on, and its publish chip. The nav follows the live LMS 2.0 tenant the PM screenshotted, which carries more squads than the syllabus one. Nothing here is new; + Add LO is where the new type enters →",
    "t2": "DialogCreateLearningMaterial, unchanged in shape: one 900-px dialog, General Info then Settings, Cancel / Confirm. Production chooses the fields by LO type (getVisibleFieldsByLMType) — Learning Objective gets Manual Grading, Practice Mode, AI Tutor…; this is the AI Feedback branch. General Info: type, LO name, External LO ID, the description the student sees. Settings (PM, 19 Sep, then 22 Sep): the dates are GONE from this dialog — the start date, the due date and the resubmission deadline belong to the course (PM, 22 Sep: the submission start and due date are managed on the Course Management page; the book is linked to the course; the course's window gates submissions), so the 公開期間と締切 block is now a pointer to Course Management › Books › Learning Objectives Availability (T8), where one book assigned to two courses runs on two schedules; 再提出を許可する stays as the switch alone, its deadline set with the other dates on the course; 提出方法 — which of file / photos / typed the LO accepts, the 500-character limit riding with typed; 先生の確認 — the teacher-in-the-loop switch; off, a neutral notice says feedback goes out automatically after the due date. Click the type field to see where AI Feedback sits among the six existing types; the switches and checkboxes work. The type is chosen here once: after creation it cannot be changed (PM, 20 Sep) — the edit dialog on T4 shows it as a fixed field. Confirm → AI FEEDBACK BEFORE SUBMISSION (PM, 29 Sep: add a toggle to allow AI feedback before submission, a setting on the feedback LO): a fourth Settings block, 提出前のAIフィードバック — a switch, default OFF; on, the helper says the student gets AI feedback on a draft and can revise before submitting, that it is not teacher-reviewed and does not count as a submission. Click it. The student-side flow it enables is not drawn yet.",
    "t3": "Where Confirm lands (PM, 19 Sep): straight on the new LO's own page, Content tab, with the created snackbar — not back in the tree, because for this type the next thing the teacher does is upload the material. The LO is UNPUBLISHED, as every new learning material is in production; Publish is the action top-right, never part of creation — click it (it works in the prototype, PM 20 Sep): the chip flips to 公開中 Published, the button goes away and a snackbar confirms; T5 shows the tree as it is before that click; the 設定 tab (T4) lists what the dialog collected. The page is the same one a regular LO opens to for authoring its questions; its tabs are Content and Settings only — 提出状況を見る jumps to Course › Submission Grading, where submissions are processed. This is where the pre-submission checklist comes from (PM, 19 Sep: 'extracted from teacher's content'): upload the brief and the marking criteria and the two outputs are generated automatically on upload — no button to press (PM, 24 Sep: no manual trigger; the chip on the file row says アップロード時に自動生成済み, and 生成し直す on the criteria card is the only way to run it again) — so 提出の基本条件 comes back as an editable list where every row carries its source (課題説明 p.1, 評価基準 2.(3)). These are the structural checks the student sees on the submit screen and that run when a file is chosen; the switch on the card turns that check off for an LO that does not need one (PM, 19 Sep) — off, nothing is shown or checked. コメントの観点 (the rubric) is generated by the LLM as LaTeX from the same material and shown as one rendered block the teacher can edit or regenerate (PM, 19 Sep) — not as separate tags. Conditions gate the submission; the rubric shapes the comments. 生徒に表示される画面を見る jumps to the student's assignment screen.",
    "t4": "The LO's SETTINGS tab (PM, 20 Sep: 'add the settings page'). Production shows an LO's settings as what its Add LO dialog collected, read-only, and Edit settings reopens that dialog (DialogCreateLearningMaterial in edit mode) prefilled — so this tab holds exactly T2's fields and nothing new: 基本情報 General Info (type, LO name, External LO ID, the description the student sees), 設定 Settings (公開期間と締切 — no longer a pair of dates but the per-course windows read from Course Management, one line per course this book is assigned to, with コース管理で日程を編集 opening T8 — PM 22 Sep; 再提出 as the switch alone; 提出方法 with the 500-character limit on typed; 先生の確認), and 公開状態 — the Published / Unpublished chip with created and updated stamps. 設定を編集 on each card and top-right opens the same dialog in EDIT mode over this page (click it — it works): prefilled, titled 学習目標を編集, with the LO type shown as a locked read-only field because the type cannot be changed after creation (PM, 20 Sep); everything else is editable, and 保存 closes it. Not here, deliberately: the material, the 提出の基本条件 and the rubric — those are content and stay on the 内容 tab (T3). The two tabs link to each other; 公開する works on this tab too. The course side (T7) shows the same values read-only with ブック管理で編集, which lands back here. 提出前のAIフィードバック (PM, 29 Sep) is listed with the other settings — 許可しない / Off for this LO — and is edited in the same dialog.",
    "t5": "The tree afterwards, reached from the breadcrumb: the new LO sits under 7-1 with its own type tile (a review-comment icon, distinct from the sparkle, which on this tree means AI Tutor), highlighted as just-created and marked Unpublished. It stays that way until the teacher publishes it, from the row's ⋮ menu or from the LO page. Clicking the row reopens T3.",
    "t6": "THE SPLIT (PM, 19 Sep): Book Management sets the LO up; it does not process student submissions. Those live under Course › 提出物の採点 (Submission Grading, ToReviewListPage), production's existing home for submissions waiting on the teacher, reused rather than given a new menu item (PM, 19 Sep) and aligned to its format (PM, 19 Sep): Submissions / Learning Objectives tabs (production's Invalid Markers export, which sits top-right on the real page, is left off this board — PM, 20 Sep: nothing to do with AI Feedback), search + Filters + Bulk Action, the status segments with counts, and the wide table (select, #, Submission ID, LO, student, username, ext. ID, course, book, reviewer, status, comments, submitted / reviewed / returned dates) — here with LO Type: AI Feedback applied. STATUSES, in the marking tones: 未確認 Not Reviewed (default) · 確認中 In Review (warning) · 返却済み Returned (success) · 差し戻し Sent Back (error), plus a secondary chip like production's Need Approval: 自動返却 Auto-returned for LOs with teacher review off, 再提出 Resubmitted for a second attempt. Submission ID → review; LO name → its overview. HIGHLIGHTED (PM, 20 Sep): a submission the teacher picked as an example for the class carries an orange ★ before its ID. The ★ 注目のみ / Highlighted only filter is an option inside フィルター / Filters (PM, 20 Sep: under Filters, not a chip in the bar) — open Filters, tick it, and the table narrows to those rows with a 注目: あり chip among the applied filters; it works in the prototype. The panel's other fields (LO Type, Status, Reviewer) are production's, static here.",
    "t7": "The LO's submission page under Course › To Review, Overview tab. The three cards are the analysis cards from the AI Tutor assignment detail (Started / Snaps / Completed in production), re-cut for this flow: 提出済み, 確認待ち — the queue the teacher-review switch creates — and 返却済み. Below, the settings as a read-only list, the Back Office's key-value pattern, so the dates and the review setting can be checked without reopening the dialog; the window row names the course it belongs to (PM, 22 Sep: dates are the course's), コース管理で日程を編集 opens the course's LO Availability page (T8) and ブック管理で編集 opens the LO's Settings tab (T4). Two count rows — 提出条件 5件, コメントの観点 6件 — were removed (PM, 20 Sep: not useful here; the conditions and the rubric are read on the LO's Content tab). The header's own ブック管理で編集 and ⋮ were removed too (PM, 20 Sep): the card's button is the one way back, and the ⋮ had nothing behind it.",
    "t8": "The LO's Submissions tab: the same Submission Grading table scoped to one LO (no LO, course or book columns), with its own status counts, and the same ★ marker and the 注目のみ / Highlighted only option inside Filters (PM, 20 Sep) so the teacher can pull up the few examples chosen for the class. Submission ID opens the review. Bulk Action is production's: contained, disabled until rows are selected — the teacher, not the model, returns the feedback, and a bulk return is a deliberate act on chosen rows.",
    "t9": "The teacher in the loop, on GradingScorePage's layout: title = LO with the status chip (確認中 In Review once opened), actions top-right (クラスで紹介する — a text button that stars this submission as an example to show the class and asks for a few-word reason, PM 20 Sep, which the dashboards then count, mark ★ and list with that reason —, 差し戻す outlined, 承認して返却する contained, and production's ⋮ kebab — asked about by the PM (20 Sep) and given its items: this student's submission history, download the original file, regenerate the draft, preview what the student sees; click it). Left, the info panel: a PREVIOUS / NEXT pager around the submission ID — 3 / 12, stepping through the LO's submissions in the list's order, Not Reviewed first, so a teacher clearing the queue never goes back to the table (PM, 20 Sep; in the prototype both arrows reload this submission) — (a 生徒には未公開 / Not visible to the student chip sat beside the ID and was removed, PM 20 Sep: the 確認中 status and the report's 下書き header already say it), Reviewer Info (reviewer, auto-return off), Submission Info (student, course, submitted, file), and the teacher's own ひとこと — which the student sees at the top of the returned screen. A Comments count section (drafts 3, edited 1, criteria 6) closed the panel and was removed (PM, 20 Sep: not useful when the comments themselves are in the report beside it; the edited mark sits on the comment). Right, the report: the recognised submission first, then each draft comment as an item with its criterion, the passage it points at, the comment, and Edit / Delete; an edited one is marked. 承認して返却する is the only thing that makes the feedback exist for the student; 差し戻す sends it back for another submission. With the switch off this screen is skipped and the row shows 自動返却. The drawer's AIグレーディング / AI Grading item under Course was removed (PM, 30 Sep: remove this menu) — the paper LO's grading lives under 提出物の採点 Submission Grading, the same menu as AI Feedback.",
    "t10": "DASHBOARD (PM, 20 Sep: fit the AI Feedback overview into the group and student dashboards). This is GroupDashboard in TOPIC DASHBOARD mode, production's default view and where the Dashboard menu lands — Course / Book / Filters / Apply, the Enrollment and Duration chips (FILTERS opens production's panel — 在籍状況 Enrollment status, 期間 Duration — with an AI Feedback section added, PM 20 Sep: 開始日 start-date and 締切日 due-date ranges that keep only the feedback LOs falling inside them; the applied ranges show as chips beside Enrollment and Duration — AIフィードバック 開始日: 11/01 – 11/30, 締切日: 11/06 – 11/30 (PM, 20 Sep: show the selected ranges here); click Filters, it opens; same panel on the LO and Student dashboards), the paper with search and the Topic / LO Dashboard toggle, then production's topic table: Chapter Name, Topic Name (a link that opens the LO Dashboard for that topic, T11 →), Average Score as the progress bar over the topic's scored LOs (quizzes; -- where there is none) and Completion as the number of students who completed the topic. ADDED FOR AI FEEDBACK (PM, 20 Sep: the topic dashboard, per production, but for AI Feedback data): one column, AIフィードバック, with the topic's feedback LO (a link to its overview), its 開始 start and 締切 due dates under the name (PM, 20 Sep; since 22 Sep these are the course's dates from T8, not the LO's own) and its counts — 提出 12/30, 確認待ち 8 (a link into the LO's submissions when there are any), 返却済み 3 — and the ★ number of submissions the teacher picked to show the class. Topics without a feedback LO (6-1, 8-1) were shown with “no AI Feedback LO” and are left off the board for a clearer demo (PM, 20 Sep); in the product every topic of the book is listed, as production does. Counts, never rates (PRD §1.6.4); no score is invented for a feedback LO, so Average Score stays what production computes from the quizzes. 6-2, 7-1 and 7-2 carry the three feedback LOs the LO Dashboard shows. INSIGHTS (PM, 20 Sep: merged here from the LO Dashboard's overview paper, which is gone; the 詳しく Details expansion that opened the full insight with quotes and counts was then removed too — PM, 20 Sep: the teacher checks the submissions themself, the line only has to alert them; then broadened, PM 20 Sep, from strictly 'what the class missed' to insights of several kinds — 見落とし what was missed, 良い傾向 what is going well, 紹介候補 what is worth showing the class, 提出状況 how submissions stand — with the LLM ranking them and the top one shown per LO): under each feedback LO's counts, one line with its kind as a tag, read by an LLM pass over that LO's submissions and their generated draft feedback along the rubric — 6-2 良い傾向: 21/30 compare before and after the outlier; 7-1 見落とし: 有意性の検定に進まない下書きが 8/12件, 次回冒頭の候補; 7-2 紹介候補: 4 asked a question of their own — nothing more: no expansion, no quotes, no counts on this board (the LO's overview and submissions are one click away). It is generated from the submissions and their draft feedback, so it is there before anything is returned (PM, 20 Sep), refreshes itself whenever a submission or a draft changes (a Regenerate button was tried and removed, PM 20 Sep: no reason a teacher should have to ask), and is teacher-facing only. The rubric is the prompt's structure; every claim must trace to a count in the data. PRACTICE BLOCK (PM, 27 Sep: add similar question LO stats here as well): under 7-1's feedback LO, the topic's practice LO in the same shape — name (a link to P3), NO DATE LINE (PM, 27 Sep: remove the date — it is unconfirmed whether a similar-questions practice LO will have a start and due date concept at all; T8 shows its row with empty date cells for the same reason; and remove the no-due-date — in general, when there is not going to be something, do not state it; the same rule then took the \"no completion status\" caption, the \"no re-practice\" aside, the hidden-fields alert on P1, the \"not printed\" footer on P9 and the \"no set is created\" line on P6 off the boards), TWO chips (PM, 27 Sep: keep just students with sets, remove the others, add students who completed their sets): セットのある生徒 5人/30人 = students who created at least one set; セットを完了した生徒 3人/30人 = students who finished every set they themselves generated (on T14: 佐藤 4/4 and 田中 6/6 are complete, 山田 8/10 and 伊藤 2/6 are not, one student below the fold is complete). The sets-created / answered / correct chips drawn earlier that day are gone from this board; T14 keeps the per-student done ・ correct, one 見落とし insight naming the source question with the lowest accuracy (Q3 相関と因果 45%; a link to LO mode), (the ad hoc widget line was drawn and removed — PM, 28 Sep: not required). Practice sets only; no completion, no max score, no rate invented beyond correct/done.",
    "t11": "GroupDashboard in LO DASHBOARD mode, reached from a topic name on T10 or from the toggle. This is GroupDashboard as production renders it — the same filter row and chips, the paper with search, the Topic / LO Dashboard toggle and, in LO mode, the student × LO matrix for the topic (a Topic select above the matrix was tried and removed, PM 20 Sep: not in production; the Latest Score / Highest Score toggle keeps production's labels — a rename to Latest / Best Submission was tried and reverted (PM, 20 Sep) because a feedback LO has nothing to rank by, so its cells ignore the toggle and always show the latest submission's status; and the whole toggle — Latest Score and Highest Score — is greyed out when nothing in the matrix carries a score (PM, 20 Sep) — as here; it comes back live when a quiz or other scored LO is in view. For a clearer demo the matrix shows only AI Feedback LOs (PM, 20 Sep): the Session 6 report (all returned, one 差し戻し, two 再提出), the Session 7 report and the weekly reflection, so all four statuses and both secondary chips are on screen; instead a ★ marks a submission the teacher picked as an example to show the class (PM, 20 Sep: a requirement, so the teacher can find a few quickly) — set from the review screen's クラスで紹介する / Highlight for class action, counted in the LO's header, and the ★ 注目のみ / Highlighted only chip beside the score toggle narrows the matrix to students with a highlighted submission (PM, 20 Sep; it works — click it); sticky student column; regular LOs show 完了 Completed or a score with the AI Tutor sparkle and the history icon; a red tint means not done or failed). A tile row (production's Questions Solved via AI, then AI Feedback count tiles) was tried and removed (PM, 20 Sep: not required). In its place, on the PM's 'try it' (20 Sep), an OVERVIEW PAPER was built from the PRD — the three C10.3a jobs, B2's revision outcome and the §1.6.4 rules — and then taken apart block by block, so that this board is the matrix alone: (1) 未提出 Not submitted was here as counts and names per LO and was removed (PM, 20 Sep): the matrix header's 提出 12/30 and the tinted -- cells already carry it; (2) 先生の確認待ち Waiting on you — drafts awaiting approval per LO with the oldest one's age — was tried and removed as well (PM, 20 Sep: not required; the matrix header's 確認待ち count and Submission Grading carry it); (3) 今週クラスが見落とした点 What the class missed: first a templated sentence over the criteria counts; then, on the PM's 'try it' (20 Sep), an INSIGHT written by an LLM pass over the week's SUBMISSIONS AND THEIR DRAFT FEEDBACK grouped by rubric criterion (PM, 20 Sep: not the returned comments — the teacher opens this dashboard after the due date, before anything is returned, so the basis is every draft the checks produced; a returned comment counts the same, and the teacher's edits flow in once made) — what the recurring mistake actually is (8 of 12 drafts stop before the significance test, 3 read r ≈ 0.4 as causation) and one recap point — grounded two ways: the criterion counts stay beneath it as the anchor, and two quoted passages link into the submissions they come from. Teacher-facing only, one call per LO per week, the rubric as the prompt's structure; it refreshes itself when the drafts change (a Regenerate button was tried and removed, PM 20 Sep). It is also a review aid: it tells the teacher what the drafts are about to say to the class before they approve them. The PM's question that led here: is the criterion just a count (yes: drafts with an improvement comment per criterion) and could a generic agent read the feedback against the rubric instead (this is that); (4) フィードバックを活かした Acted on the feedback — resubmitted, points resolved, rewrote in their own words — was tried and removed (PM, 20 Sep: not required); (5) ★ Highlighted for class — the teacher's picks with the few-word reason typed when highlighting, each a link into the submission — was a block here and was MERGED INTO THE MATRIX (PM, 20 Sep): a highlighted cell now shows that reason under the status with a small ★ before it (★ 外れ値の扱いが的確, ★ 相関と因果を区別している…; the separate ★ icon beside the status was dropped as redundant, PM 20 Sep) and opens the submission's review screen, the LO header keeps the ★ count, and the ★ 注目のみ chip narrows the matrix to those students — and block 3 itself, What the class missed, was merged into the Topic Dashboard (T10, PM 20 Sep), one line per feedback LO with the full insight in an expanded row; so the overview paper is gone. Not shown, deliberately: score or completion-rate tiles, per-student comparisons, average time to return. Block 3 depends on criterion keys being fixed per assignment (PRD §1.6.5, U22); block 5 is collectable today. THE MATRIX below is the drill-down: in it, an AI Feedback LO carries the review-comment tile, its header reads 提出 / 確認待ち / 返却済み instead of Avg. Score / Comp. Rate / AI-answered (確認待ち links to the LO's submissions), and each cell is the submission status in the marking tones with a 再提出 secondary chip where the submission is a resubmission (the 自動返却 Auto-returned chip was shown too and removed, PM 20 Sep: not needed in the matrix — it stays in Submission Grading and on the student dashboard rows; a per-cell comment count was tried and removed, PM 20 Sep: use case unclear — it stays in Submission Grading); the cell opens the LO's submissions. Two insight panels below the matrix — comments by rubric criterion and the requirements that stopped a submission at the pre-check — were tried and removed (PM, 20 Sep: not required). Student name → the student dashboard.",
    "t12": "StudentDashboard as production renders it: the Student List (add-student icon, name and year, the selected one marked with the blue bar), the student's name, Course / Book / Filters / Apply, and the chapter / topic table with Study Date, Average Score and Completion, expandable to the LO rows (Learning Objective / Latest Submission / Latest Score / Highest Score). AI Feedback LOs sit in those rows with -- under Latest Score and Highest Score (a feedback LO has none; 再提出 1回 sat there first and was moved under the submission date, PM 21 Sep: it describes the submission, not a score). WHAT IS NEW is in the LO table itself (PM, 20 Sep: merged into the existing matrix rather than a table of its own; then, PM 20 Sep, fitted as columns rather than a detail row — the submission date was already a column): three feedback columns after production's four — 状態 Status (for every LO, PM 21 Sep: production writes 完了 Completed into the score columns of a video or slide deck, which read as statuses in score columns once a Status column existed, so 完了 moved here and the score columns show -- for anything unscored; for a feedback LO the status chip with its 再提出 / 自動返却 secondary chip and the date it was reached beneath, PM 21 Sep: a column of its own rather than sitting where a score would be), 指摘された観点 Flagged criteria — the rubric criteria that drew an improvement comment, with 再提出で修正済み where the resubmission fixed them (a コメント count column — 3, 良い点 1 ・ 改善点 2 — sat between and was dropped, PM 21 Sep: not useful; where the student stumbles is, and it is here), and 確認する / 見る into the review — the feedback LO's name a link to its overview (T7, PM 20 Sep), with the ★ reason under it where the teacher highlighted it; other LO rows show -- there. A separate paper below the table — count tiles, a submissions table and a by-criterion profile — was built first and removed in the merge. 7-2 is expanded so the weekly reflection shows too. PRACTICE ROW (24 Sep; PM, 28 Sep): the 類題演習 LO row reads 最新スコア 6/8 = questions correct / answered across the student's sets so far, no label (PM: remove \"correct\", it is understood), and 最高スコア 5/6 = the student's best single set (PM: add highest score) — Set 1 5/6, Set 2 1/2 so far; Status 途中 with the sets line; no flagged criteria; セット一覧 opens LO mode.",
    "t13": "AI DASHBOARD (PM, 6 Oct: implement the AI Dashboard in the prototype from the Back Office code and the production screenshot; v1 of AI Feedback reports inside it. Then, on this board: the AI feedback code on the aigrading repo is not linked to the LO — replace with what is actually available in the AI feedback code; and there is no user-generated feedback in the AI feedback feature). PRODUCTION FIRST: AIDashboardContainer as the syllabus squad renders it — the Dashboard tabs with AI Dashboard active, the AI Tutor Dashboard title with 生徒の追加 Add Student (SearchStudentDialog: the students on this board are the ones added, 10 here), AIDashboardForm (Lens = the subjects, start and end date, a divider, Apply), one paper: AIDashboardOverview (the 期間 Period line; Number of Students / Total Questions Asked / Total Likes / Total Dislikes) and the Student Usages table (count in the title, Last Updated from the sync time, search by student name, index column, expand chevron, Student Name → the student, User Name, Total Questions, Likes in green, Dislikes in red), the expanded row showing AIInteractionHistoryTable (Created At → the thread, Lens, Item Overview, No. of Questions, Feedback Type, Comments). WHAT AI FEEDBACK IS IN THAT CODE (backoffice branch): not an LO. It is the AI Tutor's FEEDBACK SNAP — AITutorgraphType FEEDBACK beside TUTOR (Snap-to-ask): the student photographs their own work and the AI responds to it — optionally tied to an AI TUTOR ASSIGNMENT (AITutorAssignment: title, subject, overall question, acceptance criteria / rubric content generated by AI, publish with a due date; the student taps Mark as Complete; analysis Started / Snaps / Completed from AssignmentReportProgress), counted on this dashboard by GetStudentUsageAnalytics.total_feedback_generated (production's Feedbacks generated card, shown under the syllabus.ai_tutor.ai_feedback flag), every snap a tutoring-session thread whose detail page (AIDashboardDetailGeneralInfo + QuestionTabPanel) shows the item overview and the AI response. SO ON THIS BOARD: (1) the overview = production's five cards in one row — Number of Students, Total Questions Asked, Total Likes, Total Dislikes and Feedbacks generated (the card production shows under the AI Feedback flag; here the feedback snaps in the period). The AI Feedback caption with the assignment and its due date, the assignment's Started / Snaps / Completed cards and the similar-questions practice row were all removed on the PM's comments (7 Oct); (2) two per-student columns — feedback snaps in the period, and the student's status on the assignment (Completed / Started / Not started); (3) the expanded row keeps the Snap-to-ask chat history and lists the student's FEEDBACK SNAPS beneath it: created at, lens, the assignment it was tied to (or 課題なし free snap), item overview, 見る View — no like / dislike or comments column: the PM confirmed (6 Oct) the feedback flow has no user-generated feedback, the thumbs and comments (UpsertQuestionFeedback) belong to Snap-to-ask only; (4) View opens a DRAWER with the thread IN THE LEARNER APP'S AI FEEDBACK FORMAT (PM screenshots, 6 Oct: use these as the format): Extracted text and Feedback SIDE BY SIDE (PM, 6 Oct: side by side instead of a toggle); Extracted text, left = the work as read, with numbered markers and dashed underlines — teal for a strength, red for a point to improve — on the passages the feedback points at; Feedback, right = a Summary card, then one numbered card per point with the criterion chip, the quoted passage and the comment (the app's Ask AI link is not shown here — PM, 6 Oct: it is the student's action), the numbers matching the markers in the text; the link to the thread page that sat in the drawer header was removed (PM, 6 Oct). SUBJECT, not Lens, is the label on the feedback-snap rows and in the drawer, and QUESTION OVERVIEW (the AI Tutor Assignment's own i18n key) rather than Item Overview on the feedback-snap rows (PM, 6 Oct); production's form and chat history keep Lens and Item Overview. EXPORT CHAT (PM, 7 Oct: an export chat function per AI feedback class): the button beside the search opens a dialog with one read-only line naming the exported columns (the class, assignment and period fields were removed — PM, 8 Oct; the export follows the dashboard's own filters, which the dialog does not repeat) (PM, 7 Oct: the chips-and-explanation block and the preview table were removed, then the columns asked for back as one line), the file name and row count in the footer — one row per feedback snap with the columns User ID / Student Name / Class / Title / Subject / Question / Chat (PM, 8 Oct; Title = the AI Tutor Assignment's title, empty for a free snap; Question = the question overview; Chat = the thread's AI / student messages in order, the AI's feedback being the first message, so there is no separate Feedback column; sample file and format rules for the developers in PRDs/samples/ai_feedback_chat_export.md) and confirms with a snackbar naming the file and the row count. ITEM OVERVIEW (PM question, 6 Oct) is the thread's question_overview, written by the AI when the snap is processed and only rendered by the Back Office; what it says for a feedback snap is a prompt decision — drawn as a one-line summary of the work in the photo (task or topic, what the student produced), without the verdict and without repeating the assignment name. What was here before (the AI Feedback LO's submissions per student, the returned feedback and the Review-and-return viewer) is removed from this board: the LO's data stays on T13–T15 and in Submission Grading. Try: expand 山田 花子, View the three snaps — the Session 7 assignment, the free snap on the hypothesis test, the Session 6 assignment. Counts only, no rates. UPDATED 27 Nov (PM: remove all the likes and dislikes from the dashboard): the Total Likes / Total Dislikes cards, the two per-student columns and the Feedback Type and Comments columns of the chat history are removed; production still stores the ratings, the board no longer shows them. UPDATED 27 Nov (2) (PM: the assignment status is not relevant to AI snap to ask, move it one level lower): the Assignment column left Student Usages; the status now sits in the expanded row, per feedback snap, beside the assignment it belongs to (-- for a free snap). UPDATED 27 Nov (3) (PM: rename to Snapped Questions): Total Questions (column) and Total Questions Asked (card) now read Snapped Questions — the Snap-to-ask count only; AI Feedback chat questions are not in it. UPDATED 27 Nov (4): the Created At links of the chat history open T18, the question detail page. UPDATED 27 Nov (5) (PM: remove No assignment, there will most likely be no feedback without an assignment going forward): every feedback snap now belongs to an assignment; the former free snaps sit under a third assignment and the No assignment (free snap) value is gone.",
}
TNOTES["t14"] = "TEACHER-ONLY IMPORT (3 Nov; PRD A2 / C2 — the PM assigned the teacher-only mode to AI Feedback; DLSC spec F1). Students never touch Manabie: staff or the teacher upload the reports exported from the external LMS (KULeD) as a ZIP of PDF / Word or an XLSX / CSV with one row per report, into a named batch. The field mapping fixes the external ID, submission time, return due date, the four answers, and the optional past grade and comment; names and student numbers are dropped on import and only the external ID is kept. Unreadable files are listed; the AI check starts right after import and the batch lands on Submission Grading ordered by return due date (T9's Due segment). The page reuses the AI Grading import layout (G4) — one import module, two shapes."
TNOTES["t2"] = TNOTES["t2"] + " REMOVED 30 Nov (PM: keep settings to a minimum, no answer level dial): the AI answer level control is gone from this dialog and from the Settings tab. AI Feedback never gives the answer, in the feedback or in the chat; that is a fixed rule of the feature, not a setting (PRD v1.23, C3)."
TNOTES["t2"] = TNOTES["t2"] + " CHANGED 30 Nov (PM comments, PRD v1.24): (1) the start, due and end dates are set in this dialog directly; the note pointing to Course Management is gone. (2) The 'How students submit' options are removed: every AI Feedback LO accepts a file, photos or a typed answer, with no per-LO choice."
TNOTES["t2"] = TNOTES["t2"] + " CLEANED 30 Nov (PM: remove all internal comments): the explanatory text inside the dialog is gone — the lines under the three dates, the resubmission note and the info boxes under Teacher review and AI feedback before submission. The same lines are gone from the Add LO dialog on N3. What each date does: start = students see the LO from then; due = the deadline shown to students, later work is marked late; end = submissions close."
TNOTES["t3"] = TNOTES["t3"] + " REMOVED 30 Nov (PM: we don't need evaluation items, it is just pre-submission feedback and returned feedback; PRD v1.25): the Evaluation items panel is gone. The page is the material and one rubric, generated from the upload and edited by the teacher; the same rubric drives the AI feedback before submission and the returned feedback."
for _k, _a in {"t2": " UPDATED 3 Nov (PRD v1.18): 提出前のAIフィードバック is now ON BY DEFAULT — unlimited drafts until the due date, a tenant may cap it, the teacher sees each student's count; the typed limit is 2,000 characters (Env default, Tenant-level). ADDED 3 Nov — AI ANSWER LEVEL (PRD C3; universities memo's 0–3 dial, Okayama, Kindai 10/22): a per-LO setting under Settings — 0 ask back only · 1 hints and where to look (default) · 2 a pattern on another topic · 3 full explanation; the tenant cap (2 here) greys out the levels above it. It applies to the feedback comments and to the Ask AI chat.", "t3": " UPDATED 3 Nov (PRD v1.18): the 提出の基本条件 paper is REMOVED — the PM dropped the structural checks (a page-count rule cannot apply to a workbook); what the teacher wants checked goes into the evaluation items and comes back as a verdict per criterion, and the student's hint path is the pre-submission AI feedback. ADDED 3 Nov — EVALUATION ITEMS (PRD C3 criteria fidelity; Kyushu Sangyo demo #1–3, DLSC F6, Okayama): the teacher's own numbered list, ★ on the key items, between the requirements and the rubric; 'Generate rubric from items' writes exactly one criterion per item in the teacher's order — never merges, drops or adds — and the rubric header now reads '6 criteria · from 6 items · version 1'. Regenerating after adding files replaces the text (the 21 Oct 'Generate ignored the new files' bug is the negative case). Feedback uses this rubric as-is; the learner side never makes its own.", "t4": " UPDATED 3 Nov (PRD v1.18): 提出前のAIフィードバック reads 許可する ・ 回数制限なし / On · unlimited drafts, and 直接入力 carries the 2,000-character limit. ADDED 3 Nov — the Settings tab lists the AI answer level ('1 · Hints and where to look (tenant cap 2)') with the other per-LO settings.", "t6": " ADDED 3 Nov — DUE-DATE VIEW (DLSC F2, Kindai): a second segment beside the status counts — All · Due this week · Overdue — and a Due column at the end of the table, so a teacher who grades in batches against the return date can work the queue in due order without leaving the page.", "tc2": " ADDED 3 Nov — REFERENCE LIBRARY tab (change list P2; Kindai T2 / Q4, DLSC F7, Okayama): the course's textbook (page / line index), lecture PDFs and the faculty's report-writing guide, each with two switches — Grounding (the feedback cites page and line from it) and Quote check (a deterministic, character-level match of quoted passages). One entity, two uses; an LO picks from it. The textbook text needs the publisher's permission first (open).", "t9": " ADDED 3 Nov — VERDICT PER COMMENT (PRD C3 feedback shape): each draft comment carries ✓ Needs work or ― No issue beside its criterion, the same verdict the student sees. CORRECT THE AI (PRD C2 phase 1, 3 Nov; DLSC F5, Okayama, universities memo): Dismiss ▾ on every comment with a reason (not an issue · too strict · wrong criterion · wrong location) greys it and tags it; Add a missed issue at the report head opens passage / criterion / note and appends it as a teacher-added comment; the info panel counts them as pending criteria changes, and Approve changes (v2) is the phase-2 action that makes the rubric version 2 for every generation from then on. Past comments keep their version.", "t12": " ADDED 3 Nov — VERSIONS LINE: under a feedback LO's status the student's latest version, its time, the chat questions and the draft-check count ('v2 · 16 Nov 14:02 · 4 questions · 2 draft checks' — PRD v1.18: the teacher sees how many pre-submission checks each student used), so the teacher sees iterations without the student pressing Complete (Kindai 2-2 A, Kyushu #8, DLSC F3).", "t13": " ADDED 3 Nov — EXPORT SHAPES (PRD C7): the export dialog gains a Shape switch — Chat and feedback · Results per criterion · Usage — the columns line follows the shape, and every file ships with a data dictionary and the period, filters and rubric version stamped (Kindai D, DLSC F8–F9, Okayama, universities memo)."}.items():
    TNOTES[_k] += _a
MNOTES = {
    "m5b": "READ-CHECK (3 Nov; Kyushu Sangyo demo requirements #5, Okayama brief's confirm-and-correct step, PRD C3 'OCR / image uncertainty is never the student's error'). After the pages are set, the app shows what it read: low-confidence spans are dashed and marked unconfirmed; tapping one opens the reading candidates and a free correction; spans left unconfirmed are excluded from typo, format and character-count findings, and a figure the pipeline cannot read is reported as unread, not judged. 'Looks right · get feedback' continues to the waiting screen. Handwritten and photographed input only — a file upload skips this step.",
    "m1": "MOBILE. Same LMS hierarchy: this is the LO list under Topic 7-1 (Figma Home/Course-ChapterList/TopicList: navigate header, primary banner, 343-wide LO cards, bottom nav). AI Feedback is the new LO type, with the yellow sparkle and the due chip. Tap the row →",
    "m2": "Assignment on the phone: same criteria chips, same 提出条件 list, and three ways to submit. 撮影して提出 is the primary option — the snap flow from unifiedapp (Snap → Crop → Review), adapted from 'ask about a question' to 'submit a handwritten answer'. File / photos and typed input are the other two (per the PC decisions of 18 Sep). Tap 撮影して提出 →",
    "m3": "Camera, as in the unifiedapp Snap tab: full-bleed dark viewfinder, scrim, blue 68-px shutter with gallery (left) and flash (right), close top-left. New here: a corner-bracket page guide and a page counter (1ページ目), because a handwritten answer is photographed one page at a time. Tap the shutter →",
    "m4": "Crop, the unifiedapp CropScreen adapted: dark stage, the photo with veils outside the frame, a blue band with four corner handles. For a paper answer the band is a rectangle that should hug the page edges, so 自動で合わせる snaps it to the paper (tap it — works in the prototype; handles are static here, draggable in the product). Thumbs strip below with ページを追加 → back to the camera for page 2. 次へ →",
    "m5": "Pages review (unifiedapp ReviewScreen shape, light theme): thumbnails in page order, hold to reorder, add a page, big preview. The basic-requirements check that ran here was REMOVED (PM, 3 Nov; PRD v1.18); the card now explains the pre-submission AI feedback instead. Continue → the read-check (M-Read), then feedback.",
    "m6": "The file / photos path, reached from ファイル・写真を選ぶ on M2. Same upload block as PC: choose a file, or choose several photos at once — the picked state shows them as numbered thumbnails in page order (tap 答案の写真を選ぶ to see it). The submit button goes live once something is picked. UPDATED 3 Nov (PRD v1.18, PM's answers to C2 / C3): the 提出の基本条件 list is gone; the pre-submission AI feedback card (unlimited drafts until the due date, 'Get feedback on this draft' once a file is picked) stands in its place.",
    "m7": "The typed-answer path, reached from 直接入力する on M2, for short pieces like the weekly reflection. Type into the box (it counts up to the 500-character limit), then 回答を確定する — the checks run on the confirmed text, not while typing (PM, 18 Sep), and 編集する reopens the box. Which of the three paths an assignment offers is a Back Office setting on the Feedback LO.",
    "m8": "Waiting state on the phone: identical rules to PC — no AI mentioned, teacher gives the feedback after the due date, notification when returned, pages viewable / replaceable until the due date. Steps are vertical for the narrow screen. DEMO pill →",
    "m9": "Returned, on the phone: teacher's note (with the ★ line when the teacher chose this work as an example for the class, PM 20 Sep), summary, then the recognised text of the answer with the same underlines. One layout for every submission type (PM, 18 Sep). Tapping an underline — or one of the three comment chips — opens the bottom sheet for that point (PM, 18 Sep) and highlights the passage. Resubmit and PDF export at the end.",
    "m10": "The same screen with comment ② open: the bottom sheet carries exactly what the PC card carries (badge + criterion tag, quoted passage, comment, lecture reference) plus 前へ / 次へ to step through the three points; the underline behind it is highlighted and scrolled to centre. Tap the scrim or × to close.",
}
notes = {
    "title": {"x": 0, "y": -300, "text": "AI Feedback — student experience on PC (Kindai 地域環境統計学, teacher-in-the-loop, revise loop) · 日本語", "kind": "title1", "maxW": 8 * W + 7 * GAP},
    "title_en": {"x": 0, "y": ROW_Y["en"] - 240, "text": "Same flow in English — the 日本語 / English toggle in every header jumps to the matching screen", "kind": "title1", "maxW": 8 * W + 7 * GAP},
    "n1": {"x": 0, "y": H + 60, "w": NW, "maxH": 260, "text":
        "Entry from the course, following the LMS hierarchy Book → Chapter → Topic → LO (Book Management PRD): the book is named on the course card, sessions are chapters, topics sit under them, and each row is an LO with its LO type as a small chip. AI Feedback is a NEW LO type (yellow chip + sparkle) alongside Learning Objective / Flashcard / Recording / Practice / External Content / Paper Submission; the assignment is created at the LO level. A course-level 'AI Feedback 対応' chip sat on the course card and was removed (PM, 19 Sep): the LO type chip already says which LOs have it. NAMING (PM, 19 Sep): 'AI' is gone from every student-facing label — the LO type reads フィードバック / Feedback, as do the screen titles and To-do rows — because the teacher may review the draft and return it as their own endorsed feedback. AI Feedback stays the internal / Back Office name. The two AI words a student still sees are the 生成AIリテラシー rubric criterion (Kindai's own, about the student's AI use) and AI演習 / AI Practice, a different product. Week 8 is dimmed: its start date has not passed. Click the 第7回 演習レポート row →"},
    "n2": {"x": 1 * (W + GAP), "y": H + 60, "w": NW, "maxH": 300, "text":
        "Two additions here. (a) 提出前チェック — structural checks only (chart present, coefficient stated, test stated, lecture material cited, page count), a separate 提出条件 field on the assignment in Back Office, not the rubric; for Kindai Correspondence this becomes the 13-rule check that would have removed 36% of resubmissions. (b) A lock line under the criteria stated the L0 boundary ('AI never writes your answer'); it was reworded on 19 Sep to drop the AI mention and then removed entirely (PM): once the student is not told AI is involved, the line answers a question nobody asked. The boundary itself is unchanged — it belongs in the teacher's brief and the PRD, not on the submit screen. An AI-use declaration was here and was removed on 18 Sep (PM decision: self-report is not evidence); the 生成AIリテラシー criterion stays the professor's to judge. (c) Upload accepts PDF / Word / Excel / PowerPoint and photos (PM, 18–19 Sep) — office files go in as they are rather than being exported to PDF, which matters for the Kindai exercise because the Excel-skill criterion is judged on the workbook itself; photos are picked several at a time and kept in page order (click 答案の写真を選ぶ to see that state), and photo submissions go through the AI Grading OCR path (PRD C1) before feedback. (d) A 直接入力 / Type-your-answer mode (PM, 18 Sep) for short pieces like the weekly reflection: textarea with a live count against a 500-character limit shown under the box (PM, 18 Sep: a target line in the header was tried and removed), then a 回答を確定する / Confirm answer step — the basic-requirements checks run on the confirmed text, exactly as they run on a chosen file (PM, 18 Sep), and 編集する reopens the box; which modes an assignment accepts is a Back Office setting on the Feedback LO. Choose a file, or type, to see the checks run. MERGED 3 Nov (PM: apply the simplifications): the second-submission board (old 5) is folded in — Revise and resubmit on the returned screen opens this board with #second: the header chip reads Second submission · due Nov 20, the button Submit second draft, and the returned feedback sits first in the list of feedback received. UPDATED 3 Nov (PRD v1.18, PM's answers to C2 / C3): the BASIC-REQUIREMENTS CHECKS ARE REMOVED — a page-count rule cannot apply to a workbook, and the hint path is now the AI FEEDBACK BEFORE SUBMISSION card in their place (with, under it, the list of feedback already received on earlier drafts — PM, 3 Nov: 'show the list of previous feedback received from previous submitted answers' — each row opening that draft's feedback; returned feedback joins the list after submission): on by default per LO, unlimited drafts until the due date (a tenant may cap it), never teacher-reviewed, never a submission; once a file is picked or the text confirmed, 'Get feedback on this draft' opens the draft-feedback screen (X3). The typed limit is 2,000 characters (Env default, Tenant-level) and an unfinished answer is saved on the device."},
    "n3": {"x": 2 * (W + GAP), "y": H + 60, "w": NW, "maxH": 280, "text":
        "The waiting state. Still no AI content (PRD C3), and the copy no longer mentions AI at all (PM, 18 Sep): to the student, the teacher gives the feedback — no review step, no teacher name (PM, 18 Sep). A generic line says the student will be notified when the review is done — no date, no SLA countdown (PM decision 18 Sep: a teacher-set expected-return line was tried and removed). The file can be viewed or replaced until the due date (PM decision 18 Sep); the teacher reviews only after the due date, so the copy says so. The black DEMO pill simulates approval →"},
    "n4": {"x": 3 * (W + GAP), "y": H + 60, "w": NW, "maxH": 300, "text":
        "Draft-1 return. UPDATED 3 Nov: every card carries an 'Ask AI (asks you back)' link that opens board 9 — the ask-back-only chat on that comment (Okayama's requirement). Every card now carries its Kindai criterion as a grey tag (統計処理, 解釈…) — no level, no number — which is the data the professor's 'what did the class miss' view needs. A 次の一歩 card was tried and removed (PM, 18 Sep): an AI-written next step prescribes the class flow, which is the teacher's — the guidance now lives inside each 改善点 card and in the teacher's own note. 修正して再提出 now leads to a real second-submission screen with its due date. コメントを PDF で保存 is the portable-structure proof for Correspondence/KULeD. The ★ line in the teacher's note card (PM, 20 Sep) appears only when the teacher chose this submission as an example to show the class — set from the Back Office review screen — so the student is told before it comes up in class."},
    "n7": {"x": 4 * (W + GAP), "y": H + 60, "w": NW, "maxH": 300, "text":
        "Draft-2 return. The 前回からの変化 / Since last time block (fixed ③, fixed ②, one new comment, the own-words line) was here and was FOLDED INTO THE CARDS (PM, 3 Nov: 'can't this just be in the feedback card itself as content?'): each card now carries a chip — 前回の② ― 直りました / Last time's ② — fixed on the two strengths, 新しいコメント / New comment on the new 改善点 — and the comment text itself says the passage was rewritten as a direct answer to last time's question. The own-words line is gone with the block (it was the positive case only; there was never an accusatory counterpart). New cards: two strengths on the fixed passages, one new 改善点 on structure. No resubmit CTA — the teacher's note says one sentence completes it. No AI next-step card (PM, 18 Sep)."},
    "n8": {"x": 5 * (W + GAP), "y": H + 60, "w": NW, "maxH": 240, "text":
        "To-do now carries the state between return and resubmission: 再提出待ち ・ 11月20日まで with the return date, linking to the feedback where the resubmit CTA lives. Overdue in red, upcoming items held until their start date."},
    "n4b": {"x": 7 * (W + GAP), "y": H + 60, "w": NW, "maxH": 360, "text": "FEEDBACK ON A DRAFT (PRD v1.18 C3 pre-submission row; requirement trace 3 Nov). This is what 'Get feedback on this draft' on boards 2 and 5 opens: the same engine, the same rubric, the same summary, verdict strip and cards as the returned screen (4), with a 'Draft 2 · not a submission' chip, no teacher note, no ★ line and no Revise-and-resubmit; the one action goes back to the assignment to submit. Unlimited until the due date (a tenant may cap it); never teacher-reviewed; never a submission; the teacher sees only the count. Until 3 Nov that button opened the Kindai Excel trial board X3 — a different assignment (Session 9 Regression), a different rubric and the AI Tutor surface — which the trace flagged as the one structural error in the flow."},
    "n9": {"x": 6 * (W + GAP), "y": H + 60, "w": NW, "maxH": 420, "text": "ASK AI FROM A COMMENT (PM, 3 Nov: 'the chat icon should be in the feedback cards as a way to allow students to interact with the AI on ask back only interaction' — Okayama's requirement; PRD C3 answer level, [S33] the four moves, [S34]). Every comment card on the returned screens (4, 7, M9 / M10) now carries an Ask AI link that opens this chat with that comment as the context — the badge, the criterion and the quoted passage pinned at the top. ASK-BACK ONLY: the AI never gives the answer; each turn is a question about direction and strength, about what in the student's own data would separate correlation from causation, about a third variable — and 'Just tell me the answer' gets a question about the missing condition (click the chips; type a question). A textbook source line rides with the first reply (the materials, not the answer). The dialogue is visible to the teacher (the thread view on the AI Dashboard, the questions count on the versions line) and is logged per turn with the prompt and model version. Same chat UI as the AI Grading Ask AI (Q6), different rule: that one explains, this one asks back."},
    "n_lang": {"x": 0, "y": ROW_Y["en"] + H + 60, "w": 700, "maxH": 220, "text":
        "Language toggle: a segmented 日本語 / English control in the header, left of the bell. In the prototype it is a link to the twin screen, so the language holds as you click through (each artboard keeps its own state). In the product this would be the account's language setting."},
    "n_dev": {"x": 760, "y": ROW_Y["en"] + H + 60, "w": 700, "maxH": 220, "text":
        "PC / Mobile switch (18 Sep): the black pill in the bottom-left corner of every artboard jumps to the same step on the other device — PC ⇄ the mobile row below. Since 19 Sep it also carries 先生（BO）, which opens the teacher's Back Office (the row at the bottom of the canvas), so the two sides of the same setting can be read against each other. Prototype-only control, like the DEMO pill; in the product the device is simply whatever the student opened."},
    "title_m": {"x": 0, "y": MROW_Y["ja"] - 300, "text": "Mobile — snap a handwritten answer: LO list → assignment → camera → crop → pages → submit → returned (bottom sheet) · 日本語", "kind": "title1", "maxW": 8 * MW + 7 * MGAP},
    "title_m_en": {"x": 0, "y": MROW_Y["en"] - 240, "text": "Same mobile flow in English", "kind": "title1", "maxW": 8 * MW + 7 * MGAP},
    "title_t": {"x": 0, "y": TROW_Y["ja"] - 300, "text": "Back Office — inside Book Management, as production renders it: book tree → Add LO dialog with the AI Feedback type and its settings → LO content · then Course › Submission Grading: queue → overview → submissions → review and return · then Dashboard: group (topic → LO) and student · 日本語", "kind": "title1", "maxW": 8 * TW + 7 * TGAP},
    "title_t_en": {"x": 0, "y": TROW_Y["en"] - 240, "text": "Same Back Office flow in English", "kind": "title1", "maxW": 6 * TW + 5 * TGAP},
    "n_role": {"x": 1520, "y": MROW_Y["en"] + MH + 60, "w": 700, "maxH": 240, "text":
        "Teacher / student switch (19 Sep): the bottom-left pill on the Back Office boards flips to the student's screen, so the same setting can be read from both sides — the dates on T2 against the waiting copy on screen 3, the checklist on T3 against 提出前チェック on screen 2. Prototype-only, like the DEMO and PC / Mobile pills."},
}
for _k, _a in {"m9": " ADDED 3 Nov — VERDICT PER CRITERION (PRD C3 feedback shape; Kyushu Sangyo #6, DLSC F3): a card under the Summary lists every rubric criterion with ✓ Needs work or ― No issue — all six, not only the commented ones — and each comment sheet carries the same verdict beside its criterion."}.items():
    MNOTES[_k] += _a
MNOTES["m11"] = "Mobile twin of board 9. ASK AI FROM A COMMENT (PM, 3 Nov: 'the chat icon should be in the feedback cards as a way to allow students to interact with the AI on ask back only interaction' — Okayama's requirement; PRD C3 answer level, [S33] the four moves, [S34]). Every comment card on the returned screens (4, 7, M9 / M10) now carries an Ask AI link that opens this chat with that comment as the context — the badge, the criterion and the quoted passage pinned at the top. ASK-BACK ONLY: the AI never gives the answer; each turn is a question about direction and strength, about what in the student's own data would separate correlation from causation, about a third variable — and 'Just tell me the answer' gets a question about the missing condition (click the chips; type a question). A textbook source line rides with the first reply (the materials, not the answer). The dialogue is visible to the teacher (the thread view on the AI Dashboard, the questions count on the versions line) and is logged per turn with the prompt and model version. Same chat UI as the AI Grading Ask AI (Q6), different rule: that one explains, this one asks back."
MNOTES["m12"] = "Mobile twin of board 4b: the AI feedback on a DRAFT, before submission (PRD v1.18 C3; trace 3 Nov). Same engine, same rubric and cards as the returned screen, with a 'Draft 2 · not a submission' chip, no teacher note, no ★ and no resubmit; the one action goes back to the assignment to submit. Until 3 Nov the LO's 'Get feedback on this draft' opened the Kindai Excel trial board (X3) — a different assignment, rubric and surface; that link is gone."
MNOTES["m2"] = MNOTES["m2"] + " MERGED 3 Nov (PM: apply the simplifications): the file / photos board (old M6) and the typed-answer board (old M7) are folded in — tap Choose a file or photos, or Type your answer, and the mode expands in place (upload block with the picked file or numbered photos; the 2,000-character box with its counter and Confirm); the submit button appears under the pre-submission card once something is picked or confirmed. Snap and submit still opens the camera flow (M4). What the old notes said — M6: " + MNOTES["m6"] + " M7: " + MNOTES["m7"]
for i, key in enumerate(["m1", "m2", "m4", "m5", "m5b", "m8", "m9", "m11", "m12"]):
    notes[key] = {"x": i * (MW + MGAP), "y": MROW_Y["ja"] + MH + 60, "w": MNW, "maxH": 420, "text": MNOTES[key]}
for i, key in enumerate(["t1", "t2", "t3", "t4", "tc1", "tc2", "tc3", "t6", "t8", "t9", "t11", "t12", "t13", "t14"]):
    pass
TNOTES["t8"] = "OVERVIEW FOLDED IN (3 Nov, PM: apply the simplifications): the Overview tab (T10 in the old numbering) is gone; its three counters sit above the table and are computed from the same rows, so they can no longer disagree (they did: 12 / 30 against All 5); its read-only settings list lives on T4 and T8. " + TNOTES["t7"] + " SUBMISSIONS: " + TNOTES["t8"]
TNOTES["t11"] = "TOPIC MODE FOLDED IN (3 Nov, PM: apply the simplifications): the Topic Dashboard board (T13 in the old numbering) is gone; its per-topic table with the feedback LO's counts and the one insight line is this board's Topic mode, behind the live Topic / LO toggle — click it. " + TNOTES["t10"] + " LO MODE: " + TNOTES["t11"]
for i, key in enumerate(["t1", "t2", "t3", "t4", "tc1", "tc2", "tc3", "t6", "t8", "t9", "t11", "t12", "t13", "t14"]):
    notes[key] = {"x": i * (TW + TGAP), "y": TROW_Y["ja"] + TH + 60, "w": TNW, "maxH": 460, "text": TNOTES[key]}
TNOTES["t15"] = "AI TUTOR QUESTION DETAIL — production's page behind the Created At link of T16's Snap-to-ask chat history (PM, 27 Nov: 'Draw production's separate detail page as its own board and link to it'). REDRAWN 27 Nov FROM THE PM'S PRODUCTION SCREENSHOTS ('for the ai tutor explanation please follow the production screens with the hint / solution toggle'): breadcrumb AI Dashboard / time; the time as the title with a previous / next pager; the info rows (Student Name, Lens, Created On); Item Overview; then a box with one tab per SNAPPED QUESTION (PM: questions are the snapped questions, not the chat messages). Each tab: Overview, and the AI Response panel with a Hint / Solution toggle — Hint 1 to 3; Step 1 to n and Final Answer. Click a tab or the toggle. DIFFERENCES FROM PRODUCTION, on purpose: Total Likes, Total Dislikes and Total Comments are left out (PM, 27 Nov: remove all likes and dislikes from the dashboard); no emoji in the hints (Kindai survey, 20 Nov); and the chat on a question, which production's page does not show, is kept under the AI Response."
notes["t15"] = {"x": 14 * (TW + TGAP), "y": TROW_Y["ja"] + TH + 60, "w": TNW, "maxH": 460, "text": TNOTES["t15"]}
TNOTES["t16"] = "NEW COURSE FLOW, N1 to N4 (PM, 27 Nov: redraw the new course flow; Weekly AI Direction Discussion of 19 Nov — Koki, Bunsuke, Takuya, Trieu). These four boards REPLACE the flow on T1 (book tree in Book Management), T6 / T7 (course list and the Books tab) and T8 (Learning Objectives Availability); those boards are kept for reference until the new flow is reviewed. DECIDED ON 19 NOV AND DRAWN HERE: no shortcut flow, the standard tree; the tree replaces the Books tab inside the course, no new Assignment tab; 'Book' reads Syllabus (a tenant label); a blank course starts with a manual Add syllabus, nothing is auto-created; the UI is optimised for one syllabus per course; the button is Add LO and opens the LO type picker; three dates per LO — start, due (soft target, shown to students as the deadline) and end (hard close) — reusing the study plan's dates, edited on this screen, with no separate study plan tab and LO Availability deprecated; dates apply to everyone with overrides per class and per student; a class is a student group inside the course; assigning an LO to one class only is not in the first version; every tree row shows completion and average score; clicking an LO lists the students. N1: the empty Syllabus tab."
TNOTES["t17"] = "N2: the Syllabus tab with the tree. Click Edit dates to turn the three date columns into inputs (Save shows the confirmation). Click Friday class to see the dates that class actually has: the Session 7 exercise report carries a class override, one day later. Add LO on a topic row opens N3; the name of an AI Feedback LO opens N4. STILL OPEN FROM 19 NOV, not decided here: the final label (Syllabus or Curriculum); whether completion and scores sit on this tab or a second tab (drawn on the same tab, Bunsuke's preference); how the date columns and the per-class and per-student overrides are laid out (drawn as a 'Show dates for' selector plus an override chip); whether a study plan is created automatically when an LO is created; where the dates appear in the learner app."
TNOTES["t18"] = "N3: Add LO opened from a topic row. One dialog: LO type (click it for the picker; the flow is generic, AI Feedback is the first type enabled), name, description, where it is added, the three dates with what each one does, and the main switches. Confirm creates the LO unpublished and continues to the existing LO content board (T3: material, evaluation items, rubric). Moodle sets its dates on the assignment form in the same way ('Allow submissions from', 'Due date', 'Cut-off date'). The contents of the AI Feedback form itself were not discussed on 19 Nov; the mandatory uploads and instructions of 12 Nov stay on T3."
TNOTES["t18"] = TNOTES["t18"] + " REMOVED 30 Nov (PM comment): the Accept resubmission switch. There is no resubmission setting on the LO; whether a student may submit again before the end date is then a fixed rule, not yet confirmed."
TNOTES["t18"] = TNOTES["t18"] + " CHANGED 10 Dec (PM): the Scoring switch is a total score after submission, not a score per criterion. The AI proposes one total with the draft and the teacher edits it before return."
TNOTES["t19"] = "N4: an LO opened from the tree. Its start, due and end; submitted, returned and average score; and the students with class, status, submitted time, score and the due date each one actually has. Friday-class students show the class override; one student shows a personal extension (the ⋮ menu on a row offers 'Change dates for this student'). Use the class buttons to filter. Review / View go to the existing review board (T12). The score column follows the 18 Nov decision to score per criterion; whether students see the score is still open (PRD C11.20)."
for _i, _k in enumerate(["t16", "t17", "t18", "t19"]):
    notes[_k] = {"x": (15 + _i) * (TW + TGAP), "y": TROW_Y["ja"] + TH + 60, "w": TNW, "maxH": 460, "text": TNOTES[_k]}
TNOTES["t20"] = "N5 (PM, 30 Nov: where does a student join a class, and how does a class relate to an LO). The Class tab of the course. A class is a group of students inside the course; it holds no content. PROPOSAL, NOT YET DECIDED: each class has its own join code and QR, so one scan puts the student in the course and in the class. Click Share QR code on a row for that class's dialog; the ⋮ menu carries rename, move students, add by CSV and delete. HOW A CLASS RELATES TO AN LO: the LO belongs to the course's syllabus, so every student of the course gets every LO; the class only changes the dates (an override per class, N2) and what the teacher filters by (N4, dashboards). Assigning an LO to one class only is not in the first version (19 Nov). This replaces T6's drawing of the Thursday and Friday classes as two separate courses. OPEN: one QR per class (drawn) versus one QR per course with the teacher sorting students afterwards; whether a student may be in two classes of one course; what happens to a student in no class."
TNOTES["t21"] = "N6: the student side of N5, three steps of the learner app drawn side by side. 1 — scan the QR the teacher shared, or type the join code. 2 — the app names the course, the class and the teacher before anything is saved. 3 — joined; the course's LOs appear in To-do with the dates of that class (the Friday class sees its own due date for the Session 7 report). A student who is already in the course and scans another class's code is moved to that class after a confirmation (not drawn)."
TNOTES["t20"] = TNOTES["t20"] + " DECIDED 30 Nov (PM): the join code is one-to-one with the class, and a student who joins with it inherits that class's dates. So the first open point is closed: one code per class, not one per course. Proposed mapping to the study plan (to confirm with Carlo and Diem): each class is its own study plan in the course; joining with the code assigns the student to that plan, and the student's items take the plan's dates, which is how study plan assignment already works. A class's dates are then that plan's dates, not an override stored somewhere else."
TNOTES["t21"] = TNOTES["t21"] + " DECIDED 30 Nov (PM): the dates the student sees after joining are the dates of the class the code belongs to (step 3 shows the Friday class's due date)."
TNOTES["t20"] = TNOTES["t20"] + " CHANGED 30 Nov (PM comment): the Date overrides column is now Dates with a View dates link, which opens the Syllabus tab (N2) showing that class's dates."
TNOTES["t17"] = TNOTES["t17"] + " CHANGED 30 Nov (PM comments): dates are no longer shown or edited on this tab. Every course has at least one class, and a class's dates are set on the Class tab (N5). The tree keeps completion and average score."
TNOTES["t20"] = TNOTES["t20"] + " REDRAWN 30 Nov (PM comments: a course has at least one class; use the Class tab for dates): the tab now shows one class at a time. Pick the class at the top; the card gives its student count, join code and Share QR code; below is every LO with this class's start, due and end. Edit dates turns the cells into inputs; Save shows the confirmation. Copy dates from another class is for setting up a second class. The View dates link and the Not in a class row are gone."
TNOTES["t20"] = TNOTES["t20"] + " ADDED 30 Nov (PM comment: a class has default dates and the LO dates per class can override): the class now has one default start, due and end. Every LO follows it, shown in grey and marked Default, unless the LO has its own dates for this class, shown in black and marked Custom. In Edit dates an empty cell means follow the default; Reset to default clears an LO's own dates. Changing the class default moves every LO that is still on Default."
_M = " FOLLOW MOODLE (PM, 30 Nov; supersedes today's earlier 'dates on the Class tab' and 'class default dates'): dates belong to the LO. A class can have different dates for one LO (Moodle's group override) and so can one student (user override); a student's own dates win over the class's, which win over the LO's. A class is Moodle's group; its join code is Moodle's group enrolment key."
TNOTES["t17"] = TNOTES["t17"] + _M + " This tab shows each LO's dates again. Edit dates edits the dates for everyone; Show dates for shows what one class actually has, with a Class chip where it differs."
TNOTES["t19"] = TNOTES["t19"] + _M + " Click Edit dates (or Change dates for this student in a row's ⋮ menu): one dialog with the dates for everyone, a switch per class to give that class its own dates, and the students who have their own."
TNOTES["t20"] = TNOTES["t20"] + _M + " This tab is the list of classes again: students, join code, Share QR code, and how many LOs have different dates for the class (the link opens the LO, N4). Kept from earlier today: every course has at least one class, so there is no Not in a class row; Moodle itself allows a course with no groups."
_R = " RENAMED 30 Nov (PM: follow the study plan's date names): Start date, Target deadline (was Due: the date students are asked to submit by; later work is marked late) and Due date (was End: submissions close). These are the study plan item's own names."
for _k in ("t17", "t18", "t19"):
    TNOTES[_k] = TNOTES[_k] + _R
_C = " ADDED 2 Dec (PM: update the boards to the proposed hierarchy, H1): the course's own Start–End is shown as Course period beside the course title on N1, N2, N3 and N5, with an edit icon, and beside the LO's dates on N4. It is the outer window: the course and its LOs are hidden from students outside it, and an LO's dates cannot open earlier or close later. The levels below it were already drawn: the LO's dates (N2, N3), class and student overrides (N4), a join code per class (N5)."
for _k in ("t16", "t17", "t19"):
    TNOTES[_k] = TNOTES[_k] + _C
TNOTES["t17"] = TNOTES["t17"] + " The edit icon beside Course period on this board opens the dialog that sets the course's Start and End date."
for _k in ("t16", "t17", "t18", "t19"):
    notes[_k]["text"] = TNOTES[_k]   # pick up the notes appended after the boards were placed
for _i, _k in enumerate(["t20", "t21"]):
    notes[_k] = {"x": (19 + _i) * (TW + TGAP), "y": TROW_Y["ja"] + TH + 60, "w": TNW, "maxH": 460, "text": TNOTES[_k]}
TNOTES["t22"] = "H1 (PM, 2 Dec: chart the hierarchy of dates). SOURCES: Carlo Israel's review and answers in Slack on 1 Dec (course-level Start and End exist today and hide the course and its LOs outside the window — JPREP's terms; LO availability is exclusive to the book flow, set per course per book, used by jukus for group teaching, and does not interact with study plans; few partners use classes, Renseikai is one); the study plan PRDs read on 30 Nov (item Start Date and Due Date, Target Deadline specified but not built, a per-student copy); and the PM's decisions of 30 Nov (dates on the LO, class and student overrides, join code per class). The right-hand column is a proposal: it has not been reviewed by Carlo or Diem. NOT SETTLED BY THE CHART: whether AI Feedback's LO dates are stored as LO availability, as study plan items, or as something new; Carlo's point that dates at class level are more flexible but some partners have no classes is answered here by keeping the LO's dates as the default for everyone."
TNOTES["t22"] = TNOTES["t22"] + " UPDATED 2 Dec (PM comment): LO availability dates are set per course per book, so the question of a book that already exists or is used by several courses is closed — each course has its own set of LO dates. It is removed from the open list and stated in the LO box."
TNOTES["t22"] = TNOTES["t22"] + " CORRECTED 2 Dec (PM comment): the two existing LO-level dates do different jobs. LO availability only shows or hides the LO in a date range. Study plan item dates are when the student can open and submit; outside them the LO is still visible but cannot be opened or submitted. AI Feedback needs both behaviours: Start date as visibility, Due date as the close."
TNOTES["t22"] = TNOTES["t22"] + " CORRECTED 2 Dec (PM comment): Target Deadline is already in production on the study plan item; the Confluence page read on 30 Nov still showed it as Ready for Development."
TNOTES["t22"] = TNOTES["t22"] + " DECIDED 2 Dec (PM comment): nothing is overridden for existing clients; the new hierarchy works on top of the existing ones. So remote schools and jukus keep their study plan and LO availability behaviour unchanged, and the exclusion of remote schools is no longer an open point; what remains is to confirm the API and CSV integrations are untouched."
TNOTES["t22"] = TNOTES["t22"] + " REMOVED 2 Dec (PM comment): the Open, from Carlo's review panel is off the board. The four points it held are kept here: confirm the API and CSV integrations are untouched; only Content Manager can create content today, so professors may need a new role; how the per-row stats differ from the Dashboard; three CSVs exist today (course, book structure, course–book link)."
TNOTES["t22"] = TNOTES["t22"] + " ADDED 2 Dec (PM comment): Moodle's and Canvas's date hierarchies below the two columns, for comparison. They are written from product knowledge of Moodle 4.x / 5.x and Canvas, not re-checked against their documentation on the day; confirm before quoting them to a client. The main differences from the proposal: in both products Due is the soft date (ours is the hard one, following the study plan's names); their course dates do not hide the course by default; both control visibility separately from the submission window; Canvas can assign an assignment to only some sections."
TNOTES["t22"] = TNOTES["t22"] + " DECIDED 4 Dec (PM): where a Feedback LO also carries LO availability or study plan dates, both apply and the stricter one wins — the later start and the earlier close. Added as step 5 of Which date a student gets."
TNOTES["t22"] = TNOTES["t22"] + " UPDATED 9 Dec (PM, after the 8 Dec feedback meeting where Diem Quynh asked how LO availability and the new LO dates rank): LO availability is now its own box in the proposed column, between the course and the LO's open-and-submit dates. It is unchanged and decides only whether the student sees the LO; Start date and Due date decide only whether a visible LO can be opened and submitted. This replaces the earlier reading that Start date also shows the LO. Visibility is resolved first (course period, then LO availability), then the open-and-submit window (student, class, LO). LO availability has no class or student version, so an extension past its end needs that date moved too."
TNOTES["t22"] = TNOTES["t22"] + " REMOVED 9 Dec (PM): the step saying study plan dates and LO dates both apply with the stricter one winning. The two flows will not co-exist on one LO and will eventually merge (PBT-4464, Phase 2), so the 4 Dec rule no longer applies to study plan dates."
notes["t22"] = {"x": 22 * (TW + TGAP), "y": TROW_Y["ja"], "w": TNW, "maxH": 460, "text": TNOTES["t22"]}
PNOTES = {
    "P-Dialog": "AI PRACTICE — the Similar Questions Practice LO (jamessim-source/AIpractice: docs/prototype-plan.md, docs/c10-finalized-logic.md = PRD C10 as decided by the PM on 24 Sep; the clickable prototype on branch `prototype`). Redrawn here on this canvas's production components and fitted into the Kindai course: the practice LO sits in Topic 7-1 beside the AI Feedback LO, linked to the Session 7 lecture slides PDF, so Book Management, Course Management, the dashboards and the student app all show it as one more LO. THIS BOARD: DialogCreateLearningMaterial with the new frontend sub-type chosen (a plain LEARNING_OBJECTIVE with ai_practice=true, like Random Activity or Paper Submission — not a new proto type). Type name decided: Similar Questions Practice LO (JA 類題演習 LO is a placeholder; Random Activity already uses AI演習). General Info as for any LO; Settings = the required リンク元の LO picker, fed by the book's LOs whose 演習の元として利用可 switch is on — one here — with the empty-state copy (turn the switch on a PDF LO first); the note of the fields hidden for this type; the flag + tenant-setting gate. Creation and linking are one save. One eligible LO may be linked by several practice LOs. Confirm → P3. T2's type menu also lists this type (click it).",
    "P-Source": "THE SOURCE LO (C10.3): the Session 7 lecture slides — a Learning Objective with a study-guide PDF, the only supported source type in v1 — on its Settings tab. Production's read-only settings, then the eligibility switch 演習の元として利用可 Available as practice source: shown only for supported types, default off; ON here, and LOCKED with the reason (students already have practice sets) — disabled with the reason, never an error on save. Below it, リンクされている類題演習 LO: the practice LOs pointing at this LO (one), with its set count. T1's tree marks this LO with a small 演習の元 chip.",
    "P-Detail": "THE PRACTICE LO's PAGE (C10.3): Settings shows ONLY the linked source LO (a link to P2) — PM, 24 Sep: \"Show only linked source LO\". What was on the page before and now lives here as record: the prepared source questions (three; the stock is never shown to students), the sets students created (7, by 5 of 30 students — the dashboard button in the header leads there), its availability (drawn first as a start date from Course Management with no end date; since 27 Sep no date anywhere — PM: unconfirmed whether the type will have a start/due concept; T8 shows its row with empty date cells), no completion status (C3), and no teacher/admin override (sets cannot be deleted, altered or regenerated). The \"Visible to students as\" paper (the ✦ card with the set count only, no completion chip) was drawn and removed the same day (PM: remove this section) — the student card is on Main / M-Main. Header: ダッシュボードで見る, 編集する (reopens the dialog; the type is locked).",
    "P-Sets": "STUDENT, PC (C10.4 screen 2 — Koki's prototype adopted, the PRD's rules trimming it): the practice LO opened from the course tab. StatBox 問題数 8/10 · 正解数 6 with the done-ratio bar and the round line (1回 10問ずつ). SETS: one selectable row per set — ring x/N, 完了 / 未完了 chip, 正解 k問 and the PRINT icon on every set — a generated set can be printed at any point, finished or not (PM, 24 Sep); tapping a row selects it and the bottom CTA follows (セット1 → 印刷する; セット2 → つづきから始める 2/4 with 印刷する beside it; default = the topmost unfinished set). ＋ 演習を追加する always at the end (sets accumulate; creation is never blocked by an unfinished set). 学習履歴: one row per finished round. NO crown, no LO-level completion, no delete, no edit mode, no re-practice (C3). Click a row, then the CTA.",
    "P-Crop": "CROP IN PRACTICE MODE (screen 3): the linked LO's study-guide PDF with the existing 'Mana AI' crop — up to five frames, may span pages — its confirm pill relabelled 演習をつくる →, enabled once a frame exists. Click the exercises on p.12–14 to frame them (numbered); the panel counts them and names the destination (the practice LO). With one linked LO the crop opens directly; more than one would show a chooser sheet first. No cross-book, no cross-LO practice.",
    "P-Setup": "切り取った範囲 (screen 4): at Next the frames were uploaded and MATCHED (RAG against the prepared bank) — so NO_MATCH surfaces here, before a count is chosen, and creates nothing. One row per detected question (page, 問題 tag), the read-only 追加先 line, then ONE number per question: a slider 1..max where max = the shallowest remaining stock among the cropped questions (2 here: stock 4/3/2), shown as a stated maximum — 1問につき 最大 2問 — with the live total 全部で 6問つくります; stock totals are never shown. DEMO pill top-right flips to NO_MATCH: the committed copy (PBT-3825: 'Please ensure your crop contains the question in full and try again'), もう一度 切り取る, no set. STOCK_EXHAUSTED is a distinct message (not drawn). 演習を作る → P7.",
    "P-Wait": "WAIT STATE (screen 5), for creation only — never for read-only transitions: 類題を集めています… (retrieval, not generation: RISO is generation-off; the mock calls the similar_question graph so the flow is clickable today). Failure → toast, no partial set left behind. DEMO → the set list with the new set selected.",
    "P-Practice": "PRACTICE (screen 6): the AI Tutor web app's existing MCQ practice module (modules/practice) mounted in a webview via a new ai-practice/embed route — so app and Flutter web share it and LaTeX/JSXGraph keep rendering. One attempt per question: pick an option → the correct one is marked ✓, a wrong pick ✗, the explanation box appears; 次へ →; the last question of the round ends with この回を終える → the round-end screen 演習 おわり！ N問のうち k問 正解, back to the sets. Rounds of 10 (config, pending TL), one history row per finished round. Answers are persisted per question so a reconnect resumes at the first unanswered one — this set resumes at 3/4. A completed set opens read-only; no Try Another. Click an option.",
    "P-Print": "PRINT (screen 7): the whole set as a sheet — question and options only; the source question and stock counts are never printed; re-rendered on demand, the file is not stored (GET /sets/{id}/print). Print is RISO's primary use, so it sits on every generated set — finished or not (PM, 24 Sep) — and on the CTA. Real PDF rendering, page caps and JSXGraph print fidelity are the TL's C8 items.",
    "M-PSets": "MOBILE (the learner app; the practice screens reuse manabie_ui and the existing BookFlowLOHorizontalCard, not the Duolingo-style redesign): the practice LO screen — the same StatBox, set rows, ＋ row, history and the fixed bottom CTA that follows the selected set. Reached from M1's new ✦ card (set count only, no completion chip).",
    "M-PCrop": "Mobile crop in practice mode: the existing study-guide screen (LearningVideoAndStudyGuideLMSV2Screen) with CropToAskEnabledBuilder forced on and the confirm action relabelled 演習をつくる →; the CTA is fixed at the bottom and stays disabled until a frame exists. Tap the exercises to frame them.",
    "M-PSetup": "Mobile 切り取った範囲: the same rows, destination line, the per-question slider bounded by the shallowest stock and the live total. DEMO pill → NO_MATCH with もう一度 切り取る. 演習を作る → the wait screen.",
    "M-PWait": "Mobile wait state — 類題を集めています… — creation only. DEMO → back to the practice LO with the new set.",
    "M-PPractice": "Mobile practice: the same web MCQ module in ManabieAITutorWebView (a new practice source mode), one attempt per question, the explanation under the options, 次へ / この回を終える, the round-end screen, back to the sets. Tap an option.",
}
for screen in PSCREENS_ALL:
    w = TNW if screen in PSCREENS_T else (NW if screen in PSCREENS_W else MNW)
    notes["p_" + screen] = {"x": PX[screen], "y": PROW_Y["ja"] + PSIZE[screen][1] + 60, "w": w, "maxH": 520, "text": PNOTES[screen]}
notes["title_p"] = {"x": 0, "y": PROW_Y["ja"] - 300, "text": "AI Practice — the Similar Questions Practice LO, fitted into the same course: Back Office set-up (Add LO → source LO → practice LO) → student PC (sets → crop → count → create → practice → print) → mobile · 日本語", "kind": "title1", "maxW": 12800}
notes["title_p_en"] = {"x": 0, "y": PROW_Y["en"] - 240, "text": "Same AI Practice flow in English", "kind": "title1", "maxW": 12800}

# ---- AI Grading row (30 Sep) ----
GROW_Y = {"ja": 12300, "en": 14000}
gtitles = ["G1 · Add LO — the Paper Submission type: Manual Grading fixed On, approval workflow, Allow student to submit",
           "G2 · Paper LO in Book Management — upload Question and Answer PDFs, Process, the flat question list beside the sheet, SAVE; optional AI rubrics with weights",
           "G3 · Submission Grading, Learning Objectives tab — paper and feedback LOs with their progress; ⋯ Bulk Import",
           "G4 · Bulk Import Submissions — sheet layout, the copier's PDFs straight to storage, counts, Start processing",
           "G5 · Bulk import — the background job's stages, then the editable result table with the rows that need attention",
           "G6 · Submission list with confidence triage — Needs review / Likely fail / Likely pass boxes, threshold preset, bulk confirm with spot checks, AI verdict, reason and confidence per row",
           "G7 · Marking review — students, the scan or the transcript with evidence highlighting, per-question ○ △ ✕ and feedback, Confirm and Next",
           "G8 · Compare by question — every answer to one question side by side, ✕ / △ / ○ columns, similar answers flagged"]
GX = {}
for lang, S in (("ja", JA), ("en", EN)):
    x = 0
    for i, screen in enumerate(GSCREENS):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(GBUILDERS[screen](S, lang))
        boards[name] = {"x": x, "y": GROW_Y[lang], "w": TW, "h": TH,
                        "title": gtitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)
        GX[screen] = x
        x += TW + TGAP
GNOTES = {
    "G-Dialog": "AI GRADING — the Paper Submission LO (source: the AI Grading prototype, claude.ai/artifact/Y4bgKxLmeTo86Zi8cBBzvn — US-1 to US-8; PM, 30 Sep: review these screens for Book Management and Submission Grading and fit them into the prototype). Redrawn on this canvas's production components and fitted into the Kindai course: the Session 7 確認クイズ becomes the paper LO — a 10-point quiz sat on paper in class, scanned on the copier, imported, AI-marked, reviewed, returned; the 9/10 the dashboards already show. THIS BOARD: DialogCreateLearningMaterial with 紙提出物（AI採点） as one more type (NEW, after the practice type in the T2 menu). General Info as for any LO plus レポート回 Paper Count. Settings: 添削指導 Manual Grading with なし shown but disabled and あり fixed (the source's rule; its info box was removed on request); 添削の承認フローを適用する as a switch; ★ NEW 生徒による提出を許可する, default OFF — off, the teacher submits on the student's behalf (bulk scan); on, the student starts and submits in the learner app; the help text follows the switch; ON for this LO since 30 Sep, because the student boards (Q1–Q12) submit it from the app; 合格点 / 上限点 / パスワード as on the Learning Objective type. Not shown for this type, per the source: Rules, URL tracking, Practice Mode, Enforce answer checking, AI Tutor, Adaptive retry. Click the switches. OPEN (from the source): OQ-B does the approval workflow stay available with Allow student to submit on; OQ-C should Score to Pass / Capped Score stay editable when AI writes the first-pass score; OQ-D is Paper Count meaningful here; OQ-F AI Feedback as a separate LO type (as this canvas has it) rather than an option on this dialog — this canvas answers F: separate types.",
    "G-Detail": "THE PAPER LO's CONTENT TAB IN BOOK MANAGEMENT (US-3 upload, US-4 flat question list) — PM, 30 Sep: the question and answer key belong in Book Management, as T3 does for AI Feedback; Submission Grading keeps the student PDFs (G4, G5), the submission list (G6) and the submission detail (G7). Reached from the tree (T1: the 確認クイズ row carries the purple pencil disc and the 紙提出物 chip); 提出状況を見る leads to its submissions under Submission Grading. ONE upload area for the Question sheet and the Answer key — after 読み取りを開始 Process each file shows what AI classified it as (問題 / 解答); the source superseded its earlier two-box design with this. QUESTION LIST: the uploaded sheet on the left (38%, paginated, zoom) so the teacher checks the original against the extraction without scrolling; on the right the flat grid — 問題番号 Question index · 正答 Correct Answer · 配点 Max Score · タグ Tag — no 大問 / 小問 nesting, no question-content column (the wording is read from the paper beside it), cells AI could not read stay EMPTY rather than invented (4(1), 4(2) here). Per-row +, ▲▼; header select-all for bulk delete; totals and per-tag pills (知 / 考 summing Max Score) recalculate live. ✓ 保存 SAVE — click it — turns into a 保存済み chip; the saved list is what marking runs against (the draft banner above the list was removed — PM, 30 Sep). Tags come from the tenant's Question Tag master (US-5, out of this canvas's scope). RUBRICS (PM, 30 Sep: add a section for rubrics with weights generated by AI from the uploaded material — a list, editable, removable, addable; optional, with an option to generate them upon uploading): a third card, 採点基準（ルーブリック）, marked 任意 Optional. Empty until generated — AIで採点基準を生成する (click it) — or generated at Process time when the new switch under the upload area, 読み取り時に採点基準も生成する, is on (default off). The list: 評価項目 criterion (text, with the AI's one-line description and an AI生成 tag) and 比重 weight in % — NO question mapping (PM, 30 Sep: the LLM judges which rubric applies when grading) (type a number — the total follows and turns red unless it is 100%), delete per row, ＋ 項目を追加 adds a blank row, 再生成 regenerates, 保存. Four rubrics for this quiz (30 / 25 / 15 / 30). Marking (G7) uses them with the answer key; the student's per-question comments (Q4, Q6) are written against them. OPEN: whether weights are % of the LO score or a multiplier on the question's Max Score; whether a rubric can change the per-question Max Score; NEW against the source (US-4 has only the answer key). OPEN: OQ-G AI extracts and stores the question text but it is not editable here — if a mis-read has to be fixable it needs a home (expandable row / side panel).",
    "G-LOs": "SUBMISSION GRADING › 学習目標 Learning Objectives tab (the second tab of T9, now live): one row per LO with submissions, with the type disc and chip — the paper LOs with 添削済 marked / total and a progress line, the AI Feedback LOs with returned / total — under the 添削待ち To Mark / 添削済 Marked segments (click them). The LO name opens the paper LO's submissions — the Overview (G6) — or the feedback LO's overview (T10); the question list is in Book Management (G2, PM 30 Sep). The ⋯ menu carries 紙提出物の一括取り込み Bulk Import Submissions (US-6) — click ⋯. On T9 the ⋯ opens it directly. The Submissions tab (T9) keeps the AI Feedback queue; a paper LO's rows would list there too with 得点 Raw / Final Score, Marker and Approver columns from the source — not drawn, to keep T9 the feedback demo.",
    "G-Import": "BULK IMPORT SUBMISSIONS (US-6), a full screen with a breadcrumb back, not a modal. 用紙レイアウト Layout: A4片面 Single-sided (Phase 1 · MVP — 1 page = 1 submission, the header carries test_id = External LO ID and student_id = username as a QR) or A4両面 Double-sided (multi-page policy — one sheet both sides, the ID on the front only, the back matched to the front scanned just before it; a missing back surfaces as a question-count error). ⓘ opens the explanation on both cards; click the cards. The dropzone takes the copier's PDFs — 100+ pages, 100+ MB per file — uploaded straight to storage (presigned multipart; the app server is not in the path). Two files listed as uploaded, then the counts: 30 pages → 30 submissions expected (the layout decides the ratio) and what is read from every page. Cancel / 処理を開始 Start processing → G5. OPEN: OQ-H the layout guardrail's granularity (per file or per batch); OQ-I duplicate-submission detection — a student legitimately spans several rows on a multi-page layout, so repeats are not flagged.",
    "G-Process": "THE JOB, THEN THE RESULT (US-6). PROCESSING runs in the background — ジョブ id, a progress bar, the pipeline stages with their counts (30ページを読み込み, 3件の傾きを補正, 0件の白紙を除外, QR/OCR 30/30, 問題数を照合 29/30 running, the two matching stages to come); the stage the layout does not need (裏面の対応づけ) is greyed; この画面を離れて通知を受け取る Leave and notify me. DEMO：完了 finishes it. RESULT: one editable row per detected submission — # · ☑ · ユーザーネーム · 生徒名 · 学習項目外部ID · 学習目標 · 開始ページ (a link into the PDF at that page, with n/N 問 · ページ beneath); red rows carry the reason in the cell — a username the QR/OCR could not read (required; click to type or pick a student), a sheet where only 7 of 8 question indexes were found (the LO presets 8 — re-scan, not a typo); nothing is invented into an empty field. 要対応の行のみ表示 filters to those rows (click it); the floating bar deletes the selected rows; AIで採点する AI-mark is enabled for the clean rows (28) and disabled while a selected row is red. Rows a teacher edits by hand turn blue. OPEN: OQ-K the blank-page filter's confidence threshold; OQ-L progress transport (WebSocket vs polling); OQ-M PDF retention and access.",
    "G-Overview": "CONFIDENCE TRIAGE (deck S27 slides 10, 13, 15, 23 and the p.27 grading queue; PM, 30 Sep: implement the confidence triage for the AI grading LO): three boxes — 要確認 Needs review (judgment needed), 不合格見込み Likely fail (reasons and comments drafted), 合格見込み Likely pass (incl. the spot checks) — click one to filter the list. The THRESHOLD preset — ゼロミス / 慎重 / 標準 — is the per-course setting the deck promises (slide 15: 'from zero misses to standard'); it belongs on Course Management and is switchable here only to show rows re-bucket (zero misses puts everything in Needs review). 合格見込みを一括確認 confirms every likely pass that is not a spot check (the toast says how many, and that the spot checks stay Not Confirmed); 抜き取り確認を開く opens the held-out ones on G7. Per row: the AI verdict with its REASON in words (a split verdict, an unclear read, a similar answer, below the pass mark), the CONFIDENCE bar, then status, total and the per-question scores; rows ordered needs-judgment first. The footer shows the false-pass counter against the course's limit — the stop rule on slide 23: over the limit, the course drops back to full review. Confidence and thresholds are 'in development' on the deck (p.42): the values here are illustrative. ORIGINAL OVERVIEW (US-7), the paper LO's page under Submission Grading — its 提出一覧 list of submissions (PM, 30 Sep: Submission Grading holds the student PDFs, the list and the detail; the question list moved to Book Management, ブック管理で編集 in the header). 基本情報 Basic info: 教材 Book · コース Course · 学習項目外部ID · 添削担当 Marker (-- until the first marker, then the most recent + N others). 承認フロー Approval workflow switch and the 講師 / 管理者 Teacher / Admin view switch (prototype-only: who is looking): approval OFF — both see 生徒に一括返却 Bulk Return To Students; approval ON — the teacher sees 添削を一括で終了する Bulk Finish Marking with Return disabled (hover for the reason), the Admin sees 添削を一括で承認する Bulk Approve Marking. Click both switches. THE CLASS MATRIX: only students with a submission; frozen 生徒 (username beneath) and ステータス — 未確認 Not Confirmed grey / 確認済 Confirmed green / 返却済み Returned outlined — then 合計点数 Total Score and one column per question index with 得点 / 配点 in green (full) · red (zero) · amber (partial); コース平均 Course average as the last row. Student name → G7 marking review; 添削を開始 Start Marking → the first Not Confirmed student. Shozemi runs approval OFF, Ohzora ON (source D6). OPEN: OQ-AA / OQ-AB what 返却済み means under each approval setting.",
    "G-Compare": "COMPARE BY QUESTION (deck S27 p.26 'Side-by-side', slide 10 'answers to the same question are compared, so equal content gets an equal verdict'): pick a question in the segment control; every student's answer box, as the AI read it, sits in one of three columns — ✕ differs from the key, △ needs review (partial or an uncertain read), ○ matches — with the AI mark, the confidence bar and the ○ △ ✕ buttons; two answers that match each other carry a 類似 chip (問5: 伊藤 and 渡辺). The key and the rubric for the question sit above the columns. Opens from G6's header and from G7's viewer. A mark changed here updates that student's review (not wired in the prototype). NEW against the source (US-8 is one student at a time).",
    "G-Mark": "MARKING REVIEW (US-8), a full-screen overlay over the Overview. LEFT: the students with a status dot (green confirmed, grey not) and the 確認済 / 未確認 counts; pick any student to jump — nothing is lost. MIDDLE: the scanned sheet (paginated, pinch-zoom; the original question wording is read here, not repeated on the right) with the AI's first pass — ○ / ✕ beside each answer; AI marks only ○ or ✕. RIGHT: one row per question — Max, the 得点 score box, ○ / △ / ✕: ○ awards the max, ✕ zero, △ is the TEACHER's partial credit (seeded at half marks to the nearest 0.5; AI never awards it); a row the teacher changed turns blue and the header counts the edits (the tint is derived — revert and it goes). 合計 Total live. No whole-submission comment field (the per-question feedback below is the comment). 閉じる Close · 確定して次へ Confirm and Next — confirms this student and opens the next 未確認 one; back on the Overview the statuses are updated. Click ○ △ ✕, then Confirm and Next. Terminology still to standardise (source): ユーザーネーム vs ユーザー名, 採点 vs 添削. EVIDENCE (deck S27 p.28 'Evidence, rubric and draft comments on one review screen'): the viewer has two modes — スキャン the photo, and 読み取りテキスト the transcript, the default: for each question the answer as the AI read it, coloured 一致 green / 要確認 blue / 不足・不一致 red against the key, the reason line under it, the key and the rubric beside it, and an AIメモ where the models split (鈴木's 問2(1)) or a similar answer was found (伊藤, 渡辺). The header carries the AI verdict and the confidence for the student on screen, and the AIとの対話 count where the student used Ask AI (山田). この設問を並べて見る opens G8. PER-QUESTION FEEDBACK (PM, 30 Sep: show the per question feedback here, editable, removable, addable; maximum one per question): under each question's score controls, the AI's one-line comment against the answer key and the rubrics (G2) in an editable text box, with ✕ to remove it and ＋ フィードバックを追加 to add one back — never more than one per question. What is confirmed here is what the student reads on Q6 / Q12 as the per-question feedback. The one hint under the list says so. RETURN FOR RESUBMISSION (PM, 30 Sep): the red 再提出を求めて返却 button beside Confirm and Next returns the sheet to this student with the questions to redo (the per-question feedback is the request); the student's branch is Q8–Q11. The second version comes back as a new row on G6 and a second sheet here (not drawn).",
}
for screen in GSCREENS:
    notes["g_" + screen] = {"x": GX[screen], "y": GROW_Y["ja"] + TH + 60, "w": TNW, "maxH": 560, "text": GNOTES[screen]}
notes["title_g"] = {"x": 0, "y": GROW_Y["ja"] - 300, "text": "AI Grading — the Paper Submission LO fitted into the same course: Book Management (Add LO → the paper LO's question list) → Submission Grading (Learning Objectives tab → Bulk Import → job → result → Overview → marking review) · 日本語", "kind": "title1", "maxW": 10600}
notes["title_g_en"] = {"x": 0, "y": GROW_Y["en"] - 240, "text": "Same AI Grading flow in English", "kind": "title1", "maxW": 10600}

# ---- AI Grading, the student side (30 Sep) ----
QROW_Y = {"ja": 15800, "en": 17500}
qtitles = ["Q1 · Student PC — the paper LO: instructions, submission details, the three steps, Submit Your Work",
           "Q2 · Student PC — take or upload a photo, the photo tips; DEMO the two analysis errors",
           "Q3 · Student PC — the pages, Add More (5 photos or 1 PDF), Confirm & Analyze → analyzing",
           "Q4 · Student PC — analysis results: strengths / to improve / suggested fix, Ask AI, the AI's ○ / ✕ on the sheet, the question breakdown (read-only), Submit to Teacher",
           "Q5 · Student PC — submitted: the AI's first pass, awaiting teacher review; DEMO → returned (pass) or returned (resubmit)",
           "Q6 · Student PC — returned (pass): the teacher's △ on Q5, 9/10, the summary and the per-question feedback",
           "Q7 · Student PC — Ask AI: a question about the feedback, the answer guided along the textbook, suggested questions, the teacher can see the dialogue",
           "Q8 · Student PC — returned for resubmission (the other branch): the teacher's request on Q5, the deadline, Q5 flagged, Redo Q5 and resubmit",
           "Q9 · Student PC — resubmit: last time's comments as a checklist, photograph the rewritten page",
           "Q10 · Student PC — check your revision: what changed v1 → v2, the AI's criteria check, the history, version 2 marked 10/10, Submit to Teacher",
           "Q11 · Student PC — returned (version 2): pass, the submission history, the row that changed",
           "Q12 · Mobile — the paper LO", "Q13 · Mobile — take or upload", "Q14 · Mobile — pages, Confirm & Analyze", "Q15 · Mobile — analysis results with the summary and Ask AI",
           "Q16 · Mobile — submitted", "Q17 · Mobile — returned (pass)", "Q18 · Mobile — Ask AI",
           "Q19 · Mobile — returned for resubmission", "Q20 · Mobile — resubmit photo with the checklist", "Q21 · Mobile — check your revision", "Q22 · Mobile — returned (version 2)"]
QSIZE = {**{k: (W, H) for k in QSCREENS_W}, **{k: (MW, MH) for k in QSCREENS_M}}
QX = {}
for lang, S in (("ja", JA), ("en", EN)):
    x = 0
    for i, screen in enumerate(QSCREENS_ALL):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(QBUILDERS[screen](S, lang))
        w, h = QSIZE[screen]
        boards[name] = {"x": x, "y": QROW_Y[lang], "w": w, "h": h,
                        "title": qtitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)
        QX[screen] = x
        x += w + 80
QNOTES = {
    "Q-Detail": "AI GRADING, THE STUDENT SIDE (source: jamessim-source/aigradingv1, apps/frontend/src/screens/student — the deprecated student SPA that is the acceptance spec: ClassDetail → AssignmentDetails → HomeworkSubmission → HomeworkSubmissionPreview → SubmissionAnalysisResult → SubmissionConfirmation → SubmissionReview; PM, 30 Sep: review the ai grading student interface from this repo and integrate the student experience into the student web and app). Redrawn on this canvas's student components and fitted into the Kindai course: the Session 7 確認クイズ (the paper LO of G1–G7) now has a row on the course tab (Main, M1) and in To-do (8) with the pencil disc and the 紙提出物 chip — it appears to students only because the LO's Allow student to submit (G1) is ON; off, the teacher bulk-scans and the student sees nothing until the return. THIS BOARD = AssignmentDetails: the LO, 指示 Instructions (the LO description from G1), 提出の詳細 Submission details (8問 · 10点満点 · photos or PDF), the three steps the AI Feedback assignment also shows (photo → AI marks → submit to the teacher), 課題を提出 Submit Your Work. The source's My Classes / Add Class by QR or code and the class card list are NOT drawn — the LMS course and the course QR (T6) already do that.",
    "Q-Submit": "HomeworkSubmission: 写真を撮る Take Photo or アップロード Upload (images or PDF, max 10 MB, at most 1 PDF, up to 5 photos — the source's limits), the four photo tips. On the phone Take Photo opens the camera (the AI Feedback M3 pattern); on PC both land on the pages screen. The bottom error popup the source shows when the analysis rejects the upload — 誤った課題 Wrong assessment (the sheet does not match the LO's questions) and 写真が不鮮明です Photo unclear — is raised by the DEMO buttons; 了解 closes it and the student retakes.",
    "Q-Preview": "HomeworkSubmissionPreview: the pages as a carousel (‹ ›, the page pill, delete on the page), the thumbnails, さらに追加 Add More until 5 photos or 1 PDF (a PDF cannot be mixed with photos; one PDF counts as all pages), N / 5 ページ, the tips again, 確認して分析 Confirm & Analyze → the 課題を分析中… state with its progress bar (the source polls the analysis job), then 分析結果を見る to the results (the source navigates on its own; here a link, so the board stays put). Click Confirm & Analyze to run it; the DEMO pill skips ahead.",
    "Q-Result": "FEEDBACK DISPLAY (deck S27 p.30 'Feedback splits into strengths, issues and fixes'): above the sheet, the headline (もう一歩 · 8問中7問正解 · 8/10点) and three cards — 強み Strengths, 改善点 To improve, 提案する修正 Suggested fix as a strike-through and a replacement — with the AIに質問する Ask AI button to Q7. Then, as before: the banner AIがあなたの解答を採点しました, the sheet with the AI's ○ / ✕ per question (○ / ✕ only; a △ is the teacher's, G7), 設問ごとの結果 Question Breakdown with the 合計スコア Total Score badge and per question the score / max in green (full) · amber (partial) · red (zero), the source's colour rule, and under each score the AI's ONE-LINE FEEDBACK for that question against the LO's answer key / marking guide (G2's 正答 column; PM, 30 Sep: per-question feedback based on the rubrics generated for the LO, in place of the question tag, which is the teacher's classification and meant nothing to a student) — the source has no per-question feedback for students, only the teacher's free text per submission, so this is NEW — READ-ONLY: the student never edits a score (PM, 30 Sep: don't allow editing by student). The source's self-marking mode — the Onigroup SOW's 'configure student self-marking toggle' on the assignment and 'Student can remark' on this screen, built as allowSelfMarking (default off) — is NOT carried, so no such setting goes on G1. 先生に提出する Submit to Teacher sends it. The AI's first pass on 山田's sheet is 8/10 (Q5 ✕): this is the same sheet the teacher opens on G7. OPEN: does the student see the AI's score before submitting at all (the source shows it; the AI Grading BO prototype shows the result only after the return).",
    "Q-Chat": "ASK AI (deck S27 p.30 'Ask AI on the spot — guides thinking along the textbook, not answers'): reached from the AIに質問する button on Q4 / Q6. The context card names the question being discussed (問5 and its improvement point) and says the teacher can see the dialogue. The thread: the student's question, the AI's answer with its textbook source line (第7回 §3 擬似相関), a nudge to summarise in the student's own words, then suggested questions as chips — click one, or type and send, and the exchange appends (the first chip has a written answer, the others a generic textbook pointer). The dialogue count shows on G7's header for the teacher. NEW against the source (no chat there); the deck lists AI Q&A chat and logs as available.",
    "Q-Resub1": "RETURNED FOR RESUBMISSION — the paper LO's other branch (deck S27 slide 16 'revise and resubmit'; PM, 30 Sep: add the flow for the returned submission and the resubmission). Alternative to Q6: on G7 the teacher presses 再提出を求めて返却 instead of giving △ on 問5. The student sees the red banner with the request and the resubmission deadline, the headline 再提出が必要 · 8/10点, the teacher's note (what to add), the breakdown with 問5 flagged 再提出 and every other row confirmed, the improvement and suggested-fix cards, Ask AI, and the CTA 問5 を書き直して再提出する. The LO row on the course would read 要再提出 (not drawn — Main keeps the first-submission state). OPEN: the resubmission deadline is the LO's end date on the course (T8), which the paper LO does not carry yet; whether the teacher can name the questions to redo or only return the whole sheet.",
    "Q-Resub2": "RESUBMIT: last time's comments as a checklist to tick off (the AI Feedback 06 pattern), then 写真を撮る / アップロード for the rewritten page only — the other pages are kept from version 1. Same limits and tips as Q2.",
    "Q-Resub3": "CHECK YOUR REVISION (deck p.30, third phone): 変わった点 what changed, version 1 → 2, as a strike-through and replacement read from the new photo; 基準チェック（AI） the criteria check — 問5 improved, the rest still met; 履歴 the history of both versions with the note that the teacher sees the changes and the AI dialogue; the sheet with the AI's marks on version 2 (問5 now ○, the box reads 相関≠因果 気温); the breakdown 10/10 with the changed row labelled; 先生に提出する（2回目）.",
    "Q-Resub4": "RETURNED, VERSION 2: pass — 合格 · 10/10点, the strengths line, the submission history (1回目 8/10 返却（再提出）, 2回目 10/10 合格), the sheet, the breakdown with the teacher-reviewed badge. On the teacher's side the second version is one more row on G6 and a second sheet on G7 (not drawn); the dashboards would show the latest score 10/10 and, with the Latest / Highest toggle, the history.",
    "MQ-Resub1": "Mobile returned for resubmission: the banner and deadline, the teacher's note, the suggested fix, Ask AI, the breakdown with 問5 flagged; the CTA fixed at the bottom.",
    "MQ-Resub2": "Mobile resubmit: the checklist, then take a photo of the rewritten page.",
    "MQ-Resub3": "Mobile check your revision: what changed, the criteria check, the history, the version-2 sheet and breakdown; 先生に提出する（2回目） fixed at the bottom.",
    "MQ-Resub4": "Mobile returned, version 2: pass, the history, the sheet, the breakdown.",
    "Q-Done": "SubmissionConfirmation: the green check, 提出が完了しました！, the LO card with the instructions, 提出時間 Submission Time and 正解した設問 Questions Correct (the AI's 8/10, marked AI — the teacher's review can change it), コースに戻る / 提出の詳細を表示. Two DEMO pills: 返却済み → the pass branch (Q6), 返却（再提出） → the resubmission branch (Q8–Q11). From here the submission is in Submission Grading: a row on G6 with status Not Confirmed, and the sheet on G7 for the teacher's review. The LO row on the course shows 先生の確認待ち. DEMO → the returned state.",
    "Q-Review": "SubmissionReview, AFTER the return — with the same summary cards (headline よくできました · 9/10点, teacher-confirmed) and Ask AI above the sheet: the LO with the 提出済み badge, the course, 提出日 Submitted Date, the sheet now with the teacher's marks, 設問ごとの結果 with the 先生の確認済み Teacher reviewed badge, the read-only scores with the per-question feedback (the teacher's review edits these lines on G7) — the row the teacher changed is labelled (先生が修正 · AI 0) — 9/10 (the teacher's △ on Q5 from G7, seeded at half marks). The whole-submission 先生のフィードバック Teacher Feedback card the source had was removed (PM, 30 Sep: not needed for now) — the per-question feedback is the comment. This 9/10 is the score T14 and T15 show for the quiz. Before the return the same screen shows the AI's 8/10 with 先生の確認待ち and no feedback.",
    "MQ-Detail": "MOBILE (the learner app; the paper LO's screens reuse manabie_ui and the AI Feedback M2–M5 patterns, not the source's Tailwind SPA): the paper LO from M1's new row — instructions, submission details, the three steps, 課題を提出.",
    "MQ-Submit": "Mobile take or upload: 写真を撮る opens the camera as M3 does; アップロード the file picker (photos or a PDF). The tips. DEMO raises the two analysis errors.",
    "MQ-Preview": "Mobile pages: the carousel and thumbnails, さらに追加 and 確認して分析 fixed at the bottom; Confirm & Analyze runs the analyzing state in place.",
    "MQ-Result": "Mobile analysis results: the banner, the marked sheet, the read-only breakdown with the total; 先生に提出する fixed at the bottom.",
    "MQ-Chat": "Mobile Ask AI: the context card, the thread, the suggested-question chips, the input fixed at the bottom.",
    "MQ-Done": "Mobile submitted: the check, the LO card with time and the AI's score, 提出の詳細を表示 / コースに戻る. DEMO → returned.",
    "MQ-Review": "Mobile returned: the teacher-reviewed breakdown (9/10, the changed row labelled) with the per-question feedback, the marked sheet.",
}
for screen in QSCREENS_ALL:
    w = NW if screen in QSCREENS_W else MNW
    notes["q_" + screen] = {"x": QX[screen], "y": QROW_Y["ja"] + QSIZE[screen][1] + 60, "w": w, "maxH": 560, "text": QNOTES[screen]}
notes["title_q"] = {"x": 0, "y": QROW_Y["ja"] - 300, "text": "AI Grading, the student side — the Paper Submission LO in the student web and app when Allow student to submit is on: details → take or upload the photo → pages → Confirm & Analyze → the AI's marks → Submit to Teacher → submitted → returned with the teacher's marks and per-question feedback · 日本語", "kind": "title1", "maxW": 10600}
notes["title_q_en"] = {"x": 0, "y": QROW_Y["en"] - 240, "text": "Same student flow in English", "kind": "title1", "maxW": 10600}

# Excel assignments for the Kindai sociology trial (8 Oct): BO assignment with the model answer, the app upload, the app feedback
XROW_Y = {"ja": 19200, "en": 20700}
xtitles = ["X1 · BO — AI Tutor › Assignments: the class, the assignment list, New Assignment with .xlsx / .pptx attachments, Generate by AI making the rubric out of the uploaded question, the Gem tone in Your message",
           "X2 · Mobile — AI Feedback: choose a file beside the camera, the workbook with every sheet read, Get AI feedback, the note on the final submission",
           "X3 · Mobile — AI Feedback result for an Excel submission, simplified for the trial: Extracted text = the workbook and its sheet names only / Feedback (Summary in the Gem's three-part tone, cards against the model answer naming the sheet and cell)",
           "X4 · Learner web (PC) — X2's upload on the desktop: choose a file (no camera), the workbook with every sheet read, Get AI feedback",
           "X5 · Learner web (PC) — X3's result on the desktop: Extracted text (workbook + sheet names) and the Feedback side by side, Upload a fixed version"]
XSIZE = {"X-Assign": (TW, TH), "X-Upload": (MW, MH), "X-Feedback": (MW, MH), "X-UploadPC": (W, H), "X-FeedbackPC": (W, H)}
XX = {}
for lang, S in (("ja", JA), ("en", EN)):
    x = 0
    for i, screen in enumerate(XSCREENS):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(XBUILDERS[screen](S, lang))
        w, h = XSIZE[screen]
        boards[name] = {"x": x, "y": XROW_Y[lang], "w": w, "h": h,
                        "title": xtitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)
        XX[screen] = x
        x += w + 80
XNOTES = {
    "X-Assign": "KINDAI SOCIOLOGY TRIAL — EXCEL (PM, 8 Oct: the trial wants Excel for the teacher's rubrics and for the student's submission; least dev effort for app and BO). What the 10/8 meeting settled: every assignment is an Excel workbook the student fills in (4 sheets; the one the PM attached is Exercise 09 Regression — regression line, R², partial correlation); the Excel 'rubric' is NOT a criteria list but the teacher's MODEL-ANSWER workbook, the AI returns the gaps (UPDATED 3 Nov, requirement trace: the Rubric content on this board now reads as the 21 Oct decision — model-answer gaps only, the correct value never shown, written questions advised only on request, no score or level; the withdrawn 0–3 / 5 levels and the readability / analysis criteria are gone; the Completed card became Pre-checked, since Mark as Complete is gone and the pre-check is the signal); slides (Session 16) use the 6-criterion rubric already received; the student pre-checks in Manabie and submits the final in Google Classroom, so logs must show without Mark as Complete. THIS BOARD is ClassAssignmentPage + CreateAssignmentDialog as the Back Office code renders them (AI Tutor › Assignments: class cards, the assignment list, the detail; the dialog's Title, Subject, Your message, the optional rubric section with Question overview, Upload files, Rubric content, Generate by AI, Set a due date). The least-effort additions, marked NEW: (1) the upload accepts .xlsx and .pptx beside PDF / PNG / JPG; (2) NO role per file (PM, 8 Oct: no need to define a role) — the files are plain attachments as the code has them; (3) Generate by AI makes the rubric out of the uploaded question — it reads the attachments (the exercise workbook, and the model answer and criteria when attached) and writes the session's check into Rubric content (no score — 21 Oct); (4) Your message carries the Gem instructions (friendly TA, 400–600 characters, praise → question → steps, never the finished work, cite the materials) — the existing field, so the teacher can edit the tone (C6). Everything else is the code as it is. LAYOUT (PM, 8 Oct: follow the production screenshot exactly): the admin view of ClassAssignmentPage — the class name and its subject chip as the page header, no class-card row, the + New button at the top of the assignment column on the left, the assignments listed as name + status dot (green = published, grey = draft, red = past due), a vertical divider, and the detail beside it with the edit pencil and Open / Close, the auto-close line when published, Question overview, Attached files, Rubric Content with View Less, and the Analysis cards. CREATE (PM, 8 Oct: enable the Create button so it lists the assignment): the button does what the page's create handler does in the code — the 'Created successfully' snackbar, the dialog closes, the list is refetched with the new assignment selected, and the detail panel shows it in production's layout (title and subject, the edit pencil and the Publish action for a draft, Question overview, Attached files, Rubric Content with View Less, then the Analysis cards Started 0 / 150, Snaps 0, Completed 0 / 150 with production's captions). The page opens with the list, as production does; + New opens the dialog, Cancel or the X closes it without creating. No new screen — the teacher stays on Assignments; Publish is the separate action that makes it visible in the app.",
    "X-Upload": "THE STUDENT'S SIDE, least effort: the feedback snap keeps its flow, with a file where the photo was. Assignment (the open one), Take a photo / CHOOSE A FILE (NEW: .xlsx, .pptx, PDF, photos), the chosen workbook with every sheet listed and read (F1: all sheets, no PDF conversion — the 10/8 worry that a 4-sheet book prints as 4 pages or shrinks), the previous-version line (versions are the iterations the dashboard counts), Get AI feedback, and a note that the final is submitted the way the teacher asks — the product never names Google Classroom (PM, 8 Oct: a competitor), though the trial's agreed two-step flow is that the final goes there. Backend: the workbook is read sheet by sheet into text (cell ranges, values and formulas) and handed to the existing feedback graph together with the model-answer workbook; pptx likewise slide by slide.",
    "X-UploadPC": "LEARNER WEB (PC) TWIN OF X2 — asked for on the X3 board (3 Nov: 'create the desktop web version as well'); PRD C9.1 / C2 make PC web submission a Must for universities (Kindai 10/22 'in development', Okayama browser-only, DLSC / universities memo Word). Same flow and the same data as the phone: the assignment with its due line, Upload your work with Choose a file (no camera on PC — photos go through the app), the picked workbook with every sheet read, the previous-version line, the note on the final submission, Get AI feedback. The phone / PC toggle at the bottom switches between the two. Remove the file to see the empty drop zone.",
    "X-FeedbackPC": "LEARNER WEB (PC) TWIN OF X3. The phone's two segments become two panes: Extracted text (the workbook and its SHEET NAMES only, the X2 list — the same trial simplification as the phone, no cell contents) on the left, and the Feedback on the right — the Summary in the Gem's three-part tone and one card per point with the criterion, the sheet and cell in words, teal = matches the model answer, red = a gap. The one action, top-right, is 'Upload a fixed version (version 2)' (PM, 3 Nov: 'how can the student resubmit after reading the feedback?' — a plain link back to X4; the next upload is the next version, compared with the same model answer, every version kept for the teacher). Mark as Complete was here and was removed (PM, 3 Nov: the actual submission is the real signal). Nothing new to build on the backend: the same payload, laid out for a 1280-px window.",
    "X-Feedback": "THE FEEDBACK, simplified for the trial (PM, 8 Oct: showing the sheets accurately would take dev and evaluation effort, and the trial starts in a week). Extracted text = the workbook and its SHEET NAMES only (PM, 8 Oct: show the sheet tab names instead of hiding the tab) — the same list X2 draws, with each sheet's used range and 'read'; no cell contents, so no table renderer in the app and no cell markers for the AI to place and for us to evaluate. Feedback = the view the app already has, unchanged: the Summary in the Gem's three-part tone (specific praise → a question that prompts reflection → concrete next steps, 400–600 characters, the materials cited at the end) and one card per point with the criterion from the rubric content, the sheet and cell it refers to written in words, and the comment (teal = matches the model answer, red = a gap). The sheet / cell reference is plain text the prompt returns; nothing in the app maps it onto the workbook — the student checks it in their own Excel. On this sample the gap is real: the partial correlation comes out at 1.01 (a coefficient cannot exceed 1 — a cell reference in the formula); the feedback says where to look and never the model value (PM, 21 Oct). UPDATED 3 Nov (requirement trace): the red 考察 / Analysis card on the R² sheet was removed — written questions get advice only when the student asks (10/22) and the six criteria do not apply to the weekly Excel check (21 Oct); the Excel-skills card no longer adds an unprompted interpretation sentence; the model value 0.58 is gone from the summary and the cards; X2 / X4 say the check is optional and unlimited, not required. Footer: 'Upload a fixed version (version 2)' — a plain link back to X2 (PM, 3 Nov: make the resubmission path visible from the result; the next upload is the next version). Mark as Complete (the AI Tutor Assignment's own action in the code) was the footer and was removed (PM, 3 Nov: the actual submission is the real signal; the feedback, versions and chat are logged on every AI check, so Completed adds nothing); no 'check again' button (PM 8 Oct; another upload from the assignment is the next version); no Google Classroom button, it is a competitor — the final goes wherever the teacher says. Dev effort left on this board: the Extracted text tab lists the sheet names the backend already reads (the X2 list component again); the rest is prompt work (gaps against the model answer, name the sheet and cell, Gem tone). Not drawn: an indicative score per criterion (F5, Want) and memory of earlier sessions' feedback (F6, Want) — both prompt work, no UI.",
}
for screen in XSCREENS:
    w = TNW if screen == "X-Assign" else (NW if screen.endswith("PC") else MNW)
    notes["x_" + screen] = {"x": XX[screen], "y": XROW_Y["ja"] + XSIZE[screen][1] + 60, "w": w, "maxH": 600, "text": XNOTES[screen]}
notes["title_x"] = {"x": 0, "y": XROW_Y["ja"] - 300, "text": "Kindai sociology trial — Excel assignments on the AI Tutor Assignment and the feedback snap: the model-answer workbook as the Excel rubric, the student's workbook as the submission, the feedback against it · 日本語", "kind": "title1", "maxW": 2600}
notes["title_x_en"] = {"x": 0, "y": XROW_Y["en"] - 240, "text": "Same in English", "kind": "title1", "maxW": 2600}
# ask-back row (3 Nov): three student boards at PC width, the teacher's rating board at BO width
AROW_Y = {"ja": XROW_Y["ja"] + 3000, "en": XROW_Y["en"] + 3000}
atitles = ["A1 · Ask-back — the task, the FIRST IDEA (or a teacher-prepared viewpoint) locked in place, then the Socratic dialogue: questions only (level 0), each turn tagged with its move",
           "A2 · Ask-back — the revised explanation beside the first idea, the reflection, Submit → the student's record with the teacher's shared rating; four fields stored under the task ID with prompt and model versions",
           "A3 · BO — rating an ask-back task: first idea vs revision, the turns cited as evidence, a level per criterion with Unrated apart from zero, criteria version stamped, share with the student"]
ASIZE = {"A-Dialogue": (W, H), "A-Revise": (W, H), "A-Rate": (TW, TH)}
AX = {}
for lang, S in (("ja", JA), ("en", EN)):
    x = 0
    for i, screen in enumerate(ASCREENS):
        CUR = screen
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(ABUILDERS[screen](S, lang))
        w, h = ASIZE[screen]
        boards[name] = {"x": x, "y": AROW_Y[lang], "w": w, "h": h, "title": atitles[i] + (" (EN)" if lang == "en" else " (JA)"), "is_interactive": True}
        order.append(name)
        AX[screen] = x
        x += w + 80
ANOTES = {
    "A-Dialogue": "MERGED 3 Nov (PM: apply the simplifications): the first-idea board (old A1) is folded in — the idea is written and LOCKED IN PLACE on the left (click Lock), and the dialogue pane opens only then; a student with no idea yet picks one of the teacher-prepared viewpoints (Okayama brief: no-hypothesis start). What the old A1 note said: ASK-BACK MODE (3 Nov; PRD A2 — the PM assigned the ask-back dialogue mode to AI Feedback; Okayama Gen-AI brief [S33], Ask-Back AI for Universities memo [S34]). Not a free chat: a task-anchored worksheet. The task carries its learning goal, the materials (here the bus / library table from the Okayama lesson example), and 'the part the student must think through'. The student writes a FIRST IDEA and locks it before any dialogue — locking is what makes the core measurement possible: comparing the first idea with the revised explanation on the same task. The level chip shows AI answer level 0 (PRD C3): questions only, never an answer, a result or finished text. Boards A1–A3 are PC width because the prefecture requires a browser, no install (Chrome OS, Windows, iOS Safari). THE DIALOGUE: the locked idea and the task stay on the left; on the right every AI turn asks — which numbers were compared, which conditions differ, what can be claimed and what has not been checked — and is tagged with its move (1 frame the task · 2 give evidence · 3 consider another view · 4 revise). 'Just tell me the answer' and 'assume I'm right' get a question about the missing condition, never the answer; a student who is stuck is pointed back to the teacher's materials. Every turn is stored with its ID, input method, and the prompt and model version, so the partner's response test can be re-run after any change. Level 0 here; a university course may set 1 (hints and where to look).",
    "A-Revise": "REVISE AND REFLECT: the first idea (read-only) beside the revised explanation, then the reflection — what changed and what still cannot be claimed. Submit stores the four fields (first idea, dialogue, revision, reflection) as separate records under the task ID, not a flat chat log, so the teacher can later pull 'how this student's thinking on this task changed'. The chip on the right is the submitted state the task list shows ('Reflected').",
    "A-Rate": "TEACHER RATING (BO): first idea vs revised explanation side by side, the dialogue turns with the ones the teacher ticks as evidence, a level per school-defined criterion (here the four initial candidates: making the question concrete, evidence-backed explanation, considering another view, revising one's thinking) with UNRATED as its own state apart from zero, the reason citing turn numbers, and 'share this rating with the student'. The criteria version and the prompt / model version are stamped on the rating; a changed criteria definition becomes a new version and results across versions are never compared as equal. Not auto-grading — if an AI rating is ever shown it is a candidate with an accept / reject trail.",
}
for screen in ASCREENS:
    notes["a_" + screen] = {"x": AX[screen], "y": AROW_Y["ja"] + ASIZE[screen][1] + 60, "w": TNW, "maxH": 600, "text": ANOTES[screen]}
notes["title_a"] = {"x": 0, "y": AROW_Y["ja"] - 300, "text": "Ask-back dialogue mode — the Okayama / universities shape of AI Feedback on the same engine: first idea → questions → revised explanation → reflection, and the teacher's rating against versioned criteria · 日本語", "kind": "title1", "maxW": 3 * W + TW + 3 * 80}
notes["title_a_en"] = {"x": 0, "y": AROW_Y["en"] - 240, "text": "Same in English", "kind": "title1", "maxW": 3 * W + TW + 3 * 80}

for _k in ("t1", "t2", "tc1", "tc2", "tc3"):
    notes.pop(_k, None)
canvas = {
    "v": 3,
    "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
    "title": "AI Feedback — Back Office + Student Prototype",
    "launch": {"view": "canvas"},
    "pages": [],
    "boards": boards,
    "order": order,
    "notes": notes,
    "designSystems": [],
    "attachments": {},  # the live copy carries this key; keep it so a republish is a clean superset
}
with open(os.path.join(ROOT, "canvas.json"), "w", encoding="utf-8") as f:
    json.dump(canvas, f, ensure_ascii=False, indent=2)

print("wrote", len(order), "artboards")
for n in order:
    print(n, os.path.getsize(os.path.join(ROOT, n)), "bytes")

# ---------- standalone site for the prototype server (deploy/public) ----------
# Same artboards, rendered by deploy/public/dc-shim.js instead of the canvas runtime.
# The pages run as the app itself: the artboard fills the window, with no frame
# around it. The PC screens keep a desktop minimum width and scroll sideways
# below it, the way a desktop web app does on a narrow window.
SITE_CSS = """
html,body{height:100%}
body{margin:0;padding:0;display:block;overflow:hidden}
.root{width:100%;min-width:1024px;height:100vh;height:100dvh}
.troot{width:100%;min-width:1180px;height:100vh;height:100dvh}
.mroot{width:100%;max-width:520px;height:100vh;height:100dvh;margin:0 auto}
@media (max-width:1023px){body{overflow-x:auto}}
@media (max-width:1179px){body:has(.troot){overflow-x:auto}}
/* the drawn iOS status bar belongs to the artboard, not to a live page */
.sb{display:none}
.ctop{top:0}
"""

HOME_ICON = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink:0;display:block">'
             '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/>'
             '<rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>')

def to_static(text, lang):
    """Turn one .dc.html artboard into a standalone page served by deploy/public."""
    title = re.search(r"<title>(.*?)</title>", text, re.S).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", text, re.S).group(1)
    markup = re.search(r"</helmet>\s*(.*?)\s*</x-dc>", text, re.S).group(1)
    logic = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', text, re.S).group(1)
    markup = markup.replace('.dc.html"', '.html"')      # links between screens
    # Drop the artboard's fixed size; the stylesheet gives it the window instead.
    markup = re.sub(r'\s*style="width: (?:1280|375|1440)px; height: (?:800|812|900)px;"', "", markup, count=1)
    # Fold an index link into the prototype-only device pill, so no page chrome is needed.
    home = "一覧" if lang == "ja" else "All"
    markup = re.sub(r'(<div class="dev[^"]*" role="group"[^>]*>)',
                    r'\1' + f'<a class="dev-i" href="/" aria-label="{home}">{HOME_ICON}<span class="dl">{home}</span></a>', markup, count=1)
    dark = "mroot dark" in markup
    bg = "#000" if dark else ("#fff" if 'class="troot"' in markup else "#f2f2f4")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="{"#000000" if dark else "#ffffff"}">
<link rel="icon" href="data:,">
<title>{title}</title>
{helmet}
<style>{SITE_CSS}
body{{background:{bg}}}</style>
</head>
<body>
<div id="dc-root"></div>
<template id="dc-template">{markup}</template>
<script src="/dc-shim.js"></script>
<script>
{logic}
window.__dcBoot(Component);
</script>
</body>
</html>
'''

def site_index():
    def links(screens, lang, titles):
        out = ""
        for i, screen in enumerate(screens):
            step, label = titles[i].split(" · ", 1)
            out += (f'<a class="step" href="{fn(screen, lang)[:-8]}.html">'
                    f'<span class="n">{step}</span><span class="l">{label}</span></a>')
        return out
    rows = [
        ("PC ・ 日本語", "1280 × 800", links(SCREENS, "ja", titles)),
        ("PC · English", "1280 × 800", links(SCREENS, "en", titles)),
        ("モバイル ・ 日本語", "375 × 812", links(MSCREENS, "ja", mtitles)),
        ("Mobile · English", "375 × 812", links(MSCREENS, "en", mtitles)),
        ("先生（バックオフィス）・ 日本語", "1440 × 900", links(TSCREENS, "ja", ttitles)),
        ("Teacher (Back Office) · English", "1440 × 900", links(TSCREENS, "en", ttitles)),
        ("AI演習（類題演習 LO）・ 日本語", "BO 1440 ・ PC 1280 ・ モバイル 375", links(PSCREENS_ALL, "ja", ptitles)),
        ("AI Practice (Similar Questions Practice LO) · English", "BO 1440 · PC 1280 · Mobile 375", links(PSCREENS_ALL, "en", ptitles)),
        ("AI採点（紙提出物 LO）・ 日本語", "BO 1440", links(GSCREENS, "ja", gtitles)),
        ("AI Grading (Paper Submission LO) · English", "BO 1440", links(GSCREENS, "en", gtitles)),
        ("AI採点 — 生徒側（写真で提出）・ 日本語", "PC 1280 ・ モバイル 375", links(QSCREENS_ALL, "ja", qtitles)),
        ("AI Grading — student side (photo submission) · English", "PC 1280 · Mobile 375", links(QSCREENS_ALL, "en", qtitles)),
        ("近畿大学 総合社会学部トライアル — Excel 課題 ・ 日本語", "BO 1440 ・ モバイル 375 ・ PC 1280", links(XSCREENS, "ja", xtitles)),
        ("Kindai sociology trial — Excel assignments · English", "BO 1440 · Mobile 375 · PC 1280", links(XSCREENS, "en", xtitles)),
        ("問い返しモード（最初の考え → 対話 → 書き直し → 先生の評価）・ 日本語", "PC 1280 ・ BO 1440", links(ASCREENS, "ja", atitles)),
        ("Ask-back mode (first idea → dialogue → revision → teacher rating) · English", "PC 1280 · BO 1440", links(ASCREENS, "en", atitles)),
    ]
    blocks = "".join(
        f'<section class="row"><h2>{name}<span>{size}</span></h2><div class="steps">{body}</div></section>'
        for name, size, body in rows)
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:,">
<title>AI フィードバック — 生徒プロトタイプ</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&amp;display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;padding:48px 20px 64px;background:#f2f2f4;color:rgba(28,30,44,.87);font-family:'Noto Sans JP',system-ui,sans-serif}}
main{{max-width:880px;margin:0 auto;display:flex;flex-direction:column;gap:28px}}
h1{{font-size:24px;line-height:36px;margin:0}}
.lead{{font-size:14px;line-height:22px;color:rgba(28,30,44,.6);margin:6px 0 0}}
.row h2{{font-size:16px;line-height:24px;margin:0 0 12px;display:flex;align-items:center;gap:10px}}
.row h2 span{{font-size:12px;font-weight:400;color:rgba(28,30,44,.6)}}
.steps{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}
a.step{{display:flex;align-items:center;gap:12px;background:#fff;border-radius:8px;box-shadow:0 8px 16px rgba(0,0,0,.1);padding:14px 16px;text-decoration:none;color:inherit}}
a.step:hover{{background:#fafbff;box-shadow:0 8px 16px rgba(57,90,210,.18)}}
a.step .n{{display:inline-flex;align-items:center;justify-content:center;min-width:30px;height:30px;padding:0 8px;border-radius:1000px;background:#eef1ff;color:#395ad2;font-size:12px;font-weight:700;flex:0 0 auto}}
a.step .l{{font-size:14px;line-height:20px;font-weight:500}}
footer{{font-size:12px;line-height:20px;color:rgba(28,30,44,.6);border-top:1px solid rgba(28,30,44,.12);padding-top:16px}}
</style>
</head>
<body>
<main>
  <header>
    <h1>AI フィードバック — プロトタイプ</h1>
    <p class="lead">近畿大学「地域環境統計学」の演習レポートを題材に、先生がバックオフィスで課題を設定し、生徒が提出し、先生が確認して返却するまでの流れを描いた試作です。実装ではありません。<br>
    各画面のヘッダーで 日本語 / English、左下のピルで PC / モバイル、バックオフィスでは 先生 / 生徒 を切り替えられます。待機画面の DEMO ピルは、先生が確認して返却したところまで進めます。<br>
    <span lang="en">A prototype of AI Feedback — the teacher's Back Office setup and the student's submission and return — not an implementation. Every screen has a Japanese / English toggle in the header and a device or role switch in the bottom-left corner.</span></p>
  </header>
  {blocks}
  <footer>社内検討用。外部への共有はご遠慮ください。 ・ 仕様は <code>PRDs/ai-feedback-university-prd.md</code>。<br>
  <span lang="en">Internal review only. The specification is in the repository's PRD.</span></footer>
</main>
</body>
</html>
'''

for lang in ("ja", "en"):
    for screen in SCREENS + MSCREENS + TSCREENS + PSCREENS_ALL + GSCREENS + QSCREENS_ALL + XSCREENS + ASCREENS:
        name = fn(screen, lang)
        with open(os.path.join(ROOT, name), encoding="utf-8") as f:
            src = f.read()
        with open(os.path.join(SITE, name[:-8] + ".html"), "w", encoding="utf-8") as f:
            f.write(to_static(src, lang))
with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f:
    f.write(site_index())
print("wrote", len(order) + 1, "pages to deploy/public")
