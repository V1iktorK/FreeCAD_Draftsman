# -*- coding: utf-8 -*-
"""gen_all4: ИДЕАЛЬНАЯ РАМКА — чистая сетка без единого текста.
Все форматы А0-А4 в обоих положениях (горизонтально/вертикально).
Сетка штампа 185x55 (11x5), линии прерываются (1:1 по образцу):
- полные горизонтали: 0, 15, 40, 55;
- левая полоса 0..65: каждые 5 мм;
- правая зона 135..185: 20, 35;
- вертикали: 7/40/55 — вся высота; 65 — вся высота; 17 — 0..25;
  135 — 15..55; 140/145 (Литера, 3x5) — 20..35; 150/167 (Масса 17/Масштаб 18) — 15..35;
  155 (Лист 20/Листов 30) — 35..40.
Рамка листа: поля 20/5/5/5 (ГОСТ 2.301)."""

FORMATS = {'A0': (841.0, 1189.0), 'A1': (594.0, 841.0), 'A2': (420.0, 594.0),
           'A3': (297.0, 420.0), 'A4': (210.0, 297.0)}  # (короткая, длинная) по ГОСТ 2.301

def build(fmt, W, H, orient):
    L = []
    a = L.append
    a('<svg xmlns="http://www.w3.org/2000/svg" xmlns:freecad="http://www.freecad.org/wiki/index.php?title=Svg_Namespace"')
    a('  version="1.1" width="%.0fmm" height="%.0fmm" viewBox="0 0 %.0f %.0f">' % (W, H, W, H))
    a('  <g id="frame" style="stroke:black; stroke-width:0.7; fill:none">')
    a('    <rect x="20" y="5" width="%.1f" height="%.1f"/>' % (W - 25, H - 10))  # 20/5/5/5
    a('  </g>')

    X0, Y0 = W - 5 - 185.0, H - 5 - 55.0
    def X(mm): return X0 + mm
    def Y(mm): return Y0 + mm

    a('  <g id="stamp" style="stroke:black; stroke-width:0.35; fill:none">')
    a('    <rect x="%.1f" y="%.1f" width="185" height="55" style="stroke-width:0.7"/>' % (X0, Y0))
    for yy in (15, 40):                       # полные горизонтали
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(0), Y(yy), X(185), Y(yy)))
    for i in range(1, 11):                    # левая полоса: каждые 5 мм
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(0), Y(i * 5), X(65), Y(i * 5)))
    for yy in (20, 35):                       # правая зона
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(135), Y(yy), X(185), Y(yy)))
    for mm in (7, 40, 55, 65):                # вертикали на всю высоту
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(mm), Y(0), X(mm), Y(55)))
    a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(17), Y(0), X(17), Y(25)))
    a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(135), Y(15), X(135), Y(55)))
    for mm in (140, 145):                     # Литера: три столбца по 5
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(mm), Y(20), X(mm), Y(35)))
    for mm in (150, 167):                     # Масса 17 / Масштаб 18
        a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(mm), Y(15), X(mm), Y(35)))
    a('    <line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X(155), Y(35), X(155), Y(40)))
    a('  </g>')
    a('</svg>')

    out = 'C:/Users/Ольга/FreeCAD_Draftsman/templates/gost_%s_%s_clean.svg' % (fmt.lower(), orient)
    open(out, 'w', encoding='utf-8').write('\n'.join(L))
    print('WROTE', out)

for fmt, (short, long) in FORMATS.items():
    build(fmt, long, short, 'land')    # горизонтальное (альбомное)
    build(fmt, short, long, 'vert')    # вертикальное (книжное)
print('ALL CLEAN TEMPLATES DONE')
