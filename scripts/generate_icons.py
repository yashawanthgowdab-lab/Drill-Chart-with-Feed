#!/usr/bin/env python3
"""Draw company-specific PNG launcher icons without third-party dependencies."""
import math
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def chunk(tag, payload):
    return struct.pack('>I', len(payload)) + tag + payload + struct.pack('>I', zlib.crc32(tag + payload) & 0xffffffff)

def png(path, n, maskable=False):
    rows = bytearray()
    for j in range(n):
        y = (j + .5) / n
        rows.append(0)
        for i in range(n):
            x = (i + .5) / n
            dx = max(abs(x - .5) - .32, 0)
            dy = max(abs(y - .5) - .32, 0)
            inside = dx * dx + dy * dy <= .18 * .18
            if not inside and not maskable:
                c = (0, 0, 0, 0)
            else:
                c = (14, 48, 68, 255)
            # Metallic drill shank, flute and tapered cutting point
            if .28 <= x <= .47 and .16 <= y < .33:
                c = (229, 238, 244, 255)
            if .28 <= x <= .47 and .33 <= y < .80:
                width = .095 * min(1., max(.15, (.86-y)/.10))
                if abs(x - .375) < width:
                    c = (221, 237, 246, 255)
                    phase = (y - .33) * 16.0
                    if abs((x-.375) - .07 * math.sin(phase)) < .024:
                        c = (74, 132, 158, 255)
            if .80 <= y <= .87 and abs(x - .375) < max(0, .47 * (.87-y)):
                c = (221, 237, 246, 255)
            # Downward feed arrow, with gold shaft and chevron head
            if .66 <= x <= .70 and .17 <= y <= .66:
                c = (247, 188, 67, 255)
            if .61 <= y <= .77 and abs(x - .68) <= (y - .61) * .55:
                c = (247, 188, 67, 255)
            rows.extend(c)
    payload = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>2I5B', n, n, 8, 6, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b'')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(payload)

web = os.path.join(ROOT, 'www', 'icons')
for name, size, mask in [('icon-192.png', 192, False), ('icon-512.png', 512, False), ('maskable-512.png', 512, True)]:
    png(os.path.join(web, name), size, mask)
android = os.path.join(ROOT, 'android', 'app', 'src', 'main', 'res')
for density, size in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    mip = os.path.join(android, 'mipmap-' + density)
    for name in ['ic_launcher.png', 'ic_launcher_round.png', 'ic_launcher_foreground.png']:
        png(os.path.join(mip, name), size, name == 'ic_launcher_foreground.png')
print('Generated PWA and Android launcher icons.')
