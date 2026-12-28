"""Draws the profile graphics. Standard library only, no network access.
Edit NAME, ABOUT or PROJECTS below; the workflow redraws everything."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

NAME = "Divyesh"
ABOUT = "Electronics and Computer Engineering undergraduate"
PROJECTS = [  # (file name, title, tag, description)
    ("toolpress", "Toolpress", "macOS 27+", "Free, offline-first toolkit for Apple silicon Macs with 42 video, audio, image, PDF and file tools."),
    ("mp3-player", "mp3-player", "ESP12E", "Breadboard MP3 player with an SD card reader, OLED display and amplifier."),
    ("fes-labs", "fes-labs", "C", "Embedded systems lab work, firmware experiments and hardware interfacing."),
    ("dsd-labs", "dsd-labs", "Verilog", "Digital system design labs and RTL experiments."),
]
THEMES = {
    "dark":  dict(bg="#0f2a24", line="#2f5d50", text="#eef5ee", soft="#a9c4b8", hot="#e0b04a"),
    "light": dict(bg="#f3f7f4", line="#b5cdc0", text="#12352b", soft="#4d6b60", hot="#9a6a08"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
OUT = Path(__file__).resolve().parent.parent / "assets"
TODAY = datetime.now(timezone(timedelta(hours=5, minutes=30))).date()  # IST

def text(x, y, s, fill, size=14, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="{font}" {extra}>{escape(s)}</text>'

def svg(w, h, body, c, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="{c["bg"]}" stroke="{c["line"]}"/>{body}</svg>')

def header(c):
    day = TODAY.timetuple().tm_yday
    total = TODAY.replace(month=12, day=31).timetuple().tm_yday
    b = ["<style>.p{stroke-dasharray:14 400;animation:run 5s linear infinite}"
         "@keyframes run{from{stroke-dashoffset:414}to{stroke-dashoffset:0}}"
         "@media(prefers-reduced-motion:reduce){.p{display:none}}</style>"]
    for i, y in enumerate((40, 80, 120, 160)):  # traces to each project
        d = f"M455 100 H{480+i*8} L{520+i*8} {y} H640"
        b.append(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="3"/>')
        b.append(f'<path class="p" d="{d}" fill="none" stroke="{c["hot"]}" stroke-width="3" style="animation-delay:-{i*1.2}s"/>')
        b.append(f'<circle cx="640" cy="{y}" r="6" fill="{c["bg"]}" stroke="{c["hot"]}" stroke-width="3"/>')
        b.append(text(658, y+5, PROJECTS[i][1], c["text"], 14, MONO))
    b.append(text(32, 70, NAME, c["text"], 44, SANS, 'font-weight="700"'))
    b.append(text(32, 100, ABOUT, c["soft"], 15))
    # today's day of the year as a 9-bit register
    for i, bit in enumerate(f"{day:09b}"):
        fill = c["hot"] if bit == "1" else "none"
        b.append(f'<rect x="{32+i*22}" y="134" width="14" height="14" rx="3" fill="{fill}" stroke="{c["hot"]}" stroke-width="1.5"/>')
    b.append(text(32, 176, f"Day {day} of {total}, in binary. Updated {TODAY:%d %b %Y}.", c["soft"], 12, MONO))
    return svg(820, 200, "".join(b), c, f"{NAME}, {ABOUT}. Day {day} of {TODAY.year}.")

def card(c, title, tag, desc):
    b = [text(20, 34, title, c["text"], 18, MONO, 'font-weight="700"'),
         text(380, 34, tag, c["hot"], 12, MONO, 'text-anchor="end"')]
    b += [text(20, 62+i*20, line, c["soft"], 13) for i, line in enumerate(wrap(desc, 56))]
    return svg(400, 120, "".join(b), c, f"{title}: {desc}")

OUT.mkdir(exist_ok=True)
for mode, c in THEMES.items():
    (OUT / f"header-{mode}.svg").write_text(header(c), encoding="utf-8")
    for slug, title, tag, desc in PROJECTS:
        (OUT / f"{slug}-{mode}.svg").write_text(card(c, title, tag, desc), encoding="utf-8")
