"""Build a monochrome font from the locally maintained source icon catalog."""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

import cv2
import numpy as np
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

ROOT = Path(__file__).resolve().parent
icons = ROOT / 'assets'
catalog = json.loads((ROOT / 'dist/icons.json').read_text(encoding='utf-8'))
names = [item['source'] for item in catalog]
glyphs = {}
mapping = {}
units = 1000
for name in names:
    path = icons / name
    if not path.is_file(): raise RuntimeError(f'Missing icon: {name}')
    pen = TTGlyphPen(None)
    if path.suffix == '.svg':
        svg = ET.parse(path).getroot()
        x, y, w, h = map(float, svg.attrib['viewBox'].split())
        if (x, y, w, h) != (0, 0, 24, 24): raise RuntimeError(f'Unexpected viewBox: {name}')
        paths = [node for node in svg.iter() if node.tag.endswith('}path')]
        if len(paths) != 1 or 'transform' in paths[0].attrib: raise RuntimeError(f'Unexpected SVG: {name}')
        quad = Cu2QuPen(pen, max_err=1, reverse_direction=True)
        parse_path(paths[0].attrib['d'], TransformPen(quad, (units/24, 0, 0, -units/24, 0, 900)))
    else:
        alpha = np.asarray(Image.open(path).convert('RGBA').getchannel('A').resize((256,256), Image.Resampling.LANCZOS))
        mask = (alpha >= 128).astype('uint8')
        contours, hierarchy = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        if hierarchy is None:
            print(f'Skipped empty image: {name}')
            continue
        for i, contour in enumerate(contours):
            if abs(cv2.contourArea(contour)) < 1: continue
            pts = cv2.approxPolyDP(contour, .35, True).reshape(-1,2)
            if len(pts) < 3: continue
            points = [(round(int(px)*units/256), round(900-int(py)*units/256)) for px,py in pts]
            depth, parent = 0, hierarchy[0][i][3]
            while parent >= 0:
                depth += 1
                parent = hierarchy[0][parent][3]
            area = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(points, points[1:]+points[:1]))
            if (area > 0) == (depth % 2 == 0): points.reverse()
            pen.moveTo(points[0])
            for point in points[1:]: pen.lineTo(point)
            pen.closePath()
    glyph = pen.glyph()
    if glyph.numberOfContours <= 0: raise RuntimeError(f'Empty glyph: {name}')
    index = len(mapping)
    key = f'source{index:03d}'
    glyphs[key] = glyph
    mapping[name] = 0xe000 + index

fb = FontBuilder(units, isTTF=True)
order = ['.notdef'] + list(glyphs)
fb.setupGlyphOrder(order)
fb.setupCharacterMap({code: f'source{index:03d}' for index, code in enumerate(mapping.values())})
fb.setupGlyf({'.notdef': TTGlyphPen(None).glyph(), **glyphs})
fb.setupHorizontalMetrics({name:(units,0) for name in order})
fb.setupHorizontalHeader(ascent=900, descent=-100)
fb.setupNameTable({'familyName':'insAIder Source Icons','styleName':'Regular','uniqueFontIdentifier':'insAIder Source Icons 1.0','fullName':'insAIder Source Icons','psName':'insAIderSourceIcons','version':'Version 1.0'})
fb.setupOS2(sTypoAscender=900,sTypoDescender=-100,usWinAscent=900,usWinDescent=100)
fb.setupPost()
fb.setupMaxp()
fb.font.flavor = 'woff2'
expected = {item['source']: item['code'] for item in catalog}
if mapping != expected: raise RuntimeError('Glyph mapping changed; update catalog deliberately')
destination = ROOT / 'dist/source-icons.woff2'
fb.save(destination)
print(f'{len(mapping)} glyphs, {destination.stat().st_size} bytes')
