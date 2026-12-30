"""Draws the cycloidal disc layout used on robot-arm.html.

Geometry comes from the gearbox plan: ring pin circle R = 30 mm, 16 pins of 4 mm,
eccentricity e = 1.25 mm, 15-lobe disc, 0.10 mm profile clearance per side,
six output pins of 4 mm on a 20 mm radius through 6.8 mm disc holes, 6801 bearing (21 mm OD).

Run from the repo root:  python3 _src/figures/cycloidal_disc.py
Needs: pip install cairocffi
"""
import math
import os
import cairocffi as cairo

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "img")

# geometry, mm
R, N, PIN_D, E, C = 30.0, 16, 4.0, 1.25, 0.10
OUT_R, OUT_N, OUT_PIN_D, OUT_HOLE_D = 20.0, 6, 4.0, 6.8
BEARING_OD = 21.0

PAPER, INK, MUTED, RULE, ACCENT = (0.969, 0.965, 0.949), (0.086, 0.094, 0.114), (0.42, 0.44, 0.48), (0.80, 0.78, 0.74), (0.706, 0.325, 0.165)


def disc_profile(phase=0.0, steps=3000):
    """Standard cycloidal disc equations, offset by the pin radius plus clearance."""
    rr = PIN_D / 2 + C
    pts = []
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        psi = math.atan2(math.sin((1 - N) * t), R / (E * N) - math.cos((1 - N) * t))
        x = R * math.cos(t) - rr * math.cos(t + psi) - E * math.cos(N * t)
        y = -R * math.sin(t) + rr * math.sin(t + psi) + E * math.sin(N * t)
        # rotate by phase
        pts.append((x * math.cos(phase) - y * math.sin(phase), x * math.sin(phase) + y * math.cos(phase)))
    return pts


def draw(path, W=1600, H=1000, cx=560, labels=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    g = cairo.Context(s)
    g.set_source_rgb(*PAPER); g.paint()
    cy, k = H / 2, 12.5 * H / 1000      # drawing center (px) and scale (px per mm)
    P = lambda x, y: (cx + x * k, cy - y * k)

    def circle(x, y, r, stroke=INK, width=2.0, fill=None, dash=None):
        g.new_path(); g.arc(*P(x, y), r * k, 0, 2 * math.pi)
        if fill: g.set_source_rgb(*fill); g.fill_preserve()
        g.set_source_rgb(*stroke); g.set_line_width(width); g.set_dash(dash or [])
        g.stroke(); g.set_dash([])

    def poly(pts, stroke, width, fill=None, dash=None, alpha=1.0):
        g.new_path(); g.move_to(*P(*pts[0]))
        for p in pts[1:]: g.line_to(*P(*p))
        g.close_path()
        if fill: g.set_source_rgba(*fill, alpha); g.fill_preserve()
        g.set_source_rgb(*stroke); g.set_line_width(width); g.set_dash(dash or []); g.stroke(); g.set_dash([])

    # centerlines
    g.set_source_rgb(*RULE); g.set_line_width(1.2); g.set_dash([18, 5, 3, 5])
    for (x0, y0, x1, y1) in [(-38, 0, 38, 0), (0, -38, 0, 38)]:
        g.move_to(*P(x0, y0)); g.line_to(*P(x1, y1)); g.stroke()
    g.set_dash([])
    circle(0, 0, R, RULE, 1.2, dash=[6, 6])
    circle(0, 0, OUT_R, RULE, 1.2, dash=[6, 6])

    # disc 1, offset +e along x
    d1 = [(x + E, y) for x, y in disc_profile()]
    # disc 2: disc 1 turned 180 deg about the input axis, ghosted
    d2 = [(-x, -y) for x, y in d1]
    poly(d2, MUTED, 1.4, dash=[7, 5])
    poly(d1, ACCENT, 3.0, fill=ACCENT, alpha=0.10)
    for i in range(OUT_N):
        a = 2 * math.pi * i / OUT_N + math.pi / 2
        circle(E + OUT_R * math.cos(a), OUT_R * math.sin(a), OUT_HOLE_D / 2, ACCENT, 2.2, fill=PAPER)
    circle(E, 0, BEARING_OD / 2, ACCENT, 2.2, fill=PAPER)
    circle(E, 0, 6.0, ACCENT, 1.2, dash=[4, 4])                # 6801 bore / eccentric
    circle(0, 0, 2.5, INK, 1.6)                                 # motor shaft

    # output pins (fixed to the output, on the input axis)
    for i in range(OUT_N):
        a = 2 * math.pi * i / OUT_N + math.pi / 2
        circle(OUT_R * math.cos(a), OUT_R * math.sin(a), OUT_PIN_D / 2, INK, 1.6, fill=(0.78, 0.79, 0.81))
    # ring pins
    for i in range(N):
        a = 2 * math.pi * i / N
        circle(R * math.cos(a), R * math.sin(a), PIN_D / 2, INK, 1.8, fill=(0.62, 0.64, 0.67))

    if not labels:
        s.write_to_png(path); return
    # callouts
    def label(text, x, y, size=24, color=INK, bold=False, mono=False):
        g.select_font_face("DejaVu Sans Mono" if mono else "DejaVu Sans", 0, 1 if bold else 0)
        g.set_font_size(size); g.set_source_rgb(*color); g.move_to(x, y); g.show_text(text)

    def leader(xmm, ymm, tx, ty):
        g.set_source_rgb(*MUTED); g.set_line_width(1.3)
        x0, y0 = P(xmm, ymm); g.move_to(x0, y0); g.line_to(tx - 12, ty - 8); g.stroke()
        g.arc(x0, y0, 3.5, 0, 2 * math.pi); g.fill()

    tx = 1040
    label("15:1 CYCLOIDAL REDUCER", tx, 170, 22, ACCENT, True, True)
    label("How the disc meshes", tx, 210, 30, INK, True)
    rows = [
        ("Ring pins", "16 fixed steel pins"),
        ("Disc", "15 lobes, wobbles around the pins"),
        ("Clearance", "Sets the backlash"),
        ("Output pins", "Carry the slow rotation out"),
        ("Disc bearing", "Rides on the eccentric shaft"),
        ("Second disc", "Half a turn out, cancels vibration"),
    ]
    y = 290
    for name, val in rows:
        label(name.upper(), tx, y, 16, MUTED, False, True)
        label(val, tx, y + 30, 24, INK)
        y += 82
    leader(R * math.cos(math.radians(22.5)), R * math.sin(math.radians(22.5)), tx, 290 + 8)
    leader(E + 28.0, 4.0, tx, 290 + 82 + 8)
    leader(OUT_R * math.cos(math.radians(-30)), OUT_R * math.sin(math.radians(-30)), tx, 290 + 3 * 82 + 8)
    label("Drawn to scale from the v1 design.", 70, 960, 17, MUTED)
    s.write_to_png(path)


if __name__ == "__main__":
    import subprocess
    png = os.path.join(OUT, "arm-cycloidal-disc.png")
    draw(png)
    from PIL import Image
    im = Image.open(png).convert("RGB")
    im.save(os.path.join(OUT, "arm-cycloidal-disc.jpg"), quality=88)
    os.remove(png)
    draw(png, 1200, 900, 600, labels=False)          # card thumbnail, 4:3, disc only
    Image.open(png).convert("RGB").save(os.path.join(OUT, "arm-cycloidal-disc-thumb.jpg"), quality=88)
    os.remove(png)
    print("wrote img/arm-cycloidal-disc.jpg")
