"""Caught Red-Pawed: a guilty dog in a Santa hat, garland in mouth,
red paw prints leading away from a tilted Christmas tree.
Pure-stdlib PNG renderer (no dependencies)."""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)


def circ(cx, cy, r, c):
    for y in range(cy - r, cy + r):
        for x in range(cx - r, cx + r):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                setp(x, y, c)


def ell(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry):
        for x in range(cx - rx, cx + rx):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                setp(x, y, c)


def tri(x0, y0, x1, y1, x2, y2, c):
    for y in range(min(y0, y1, y2), max(y0, y1, y2)):
        for x in range(min(x0, x1, x2), max(x0, x1, x2)):
            d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                setp(x, y, c)


# room: warm wall and wooden floor
rect(0, 0, 1024, 760, (245, 225, 190))
rect(0, 760, 1024, 1024, (150, 95, 55))
for i in range(0, 1024, 128):
    rect(i, 760, i + 4, 1024, (120, 70, 40))

# Christmas tree, leaning after the incident
tri(190, 90, 60, 430, 330, 430, (25, 110, 55))
tri(205, 260, 40, 620, 380, 620, (20, 95, 48))
tri(220, 430, 30, 790, 420, 790, (15, 80, 42))
rect(185, 780, 255, 860, (100, 60, 30))
for x, y, c in [(190, 200, (220, 40, 40)), (140, 350, (250, 200, 40)),
                (260, 380, (60, 120, 230)), (110, 540, (220, 40, 40)),
                (300, 560, (250, 200, 40)), (180, 660, (230, 90, 160)),
                (320, 700, (60, 200, 200)), (90, 700, (250, 200, 40))]:
    circ(x, y, 22, c)
    circ(x - 7, y - 7, 6, (255, 255, 255))  # ornament shine
circ(190, 80, 28, (255, 215, 0))  # star

# fallen ornaments and cookie crumbs: the evidence
for x, y, c in [(470, 900, (220, 40, 40)), (540, 940, (60, 120, 230)),
                (430, 960, (250, 200, 40))]:
    circ(x, y, 26, c)
for x, y in [(600, 880), (660, 920), (720, 890), (780, 940), (640, 970)]:
    circ(x, y, 10, (190, 130, 70))

# dog body and legs
ell(680, 720, 190, 150, (205, 150, 95))
ell(680, 760, 120, 100, (235, 200, 150))
rect(560, 800, 620, 950, (190, 130, 80))
rect(740, 800, 800, 950, (190, 130, 80))
ell(590, 955, 55, 25, (170, 110, 65))
ell(770, 955, 55, 25, (170, 110, 65))

# head with guilty sideways glance
circ(680, 470, 155, (215, 165, 105))
ell(545, 470, 55, 130, (140, 85, 45))
ell(815, 470, 55, 130, (140, 85, 45))
ell(680, 540, 95, 70, (245, 220, 180))
ell(680, 515, 34, 24, (40, 30, 30))
circ(610, 440, 26, (255, 255, 255))
circ(750, 440, 26, (255, 255, 255))
circ(622, 448, 13, (30, 25, 25))
circ(762, 448, 13, (30, 25, 25))
rect(565, 385, 640, 400, (120, 70, 35))
rect(720, 385, 795, 400, (120, 70, 35))

# Santa hat, slightly askew
tri(560, 380, 800, 380, 880, 220, (210, 35, 45))
rect(545, 365, 815, 410, (255, 255, 255))
circ(885, 215, 42, (255, 255, 255))

# garland still in mouth
for t in range(0, 101, 4):
    x = int(680 + 150 * math.sin(t / 16))
    y = int(580 + t * 2.2)
    circ(x, y, 13, (30, 140, 70) if t % 8 else (220, 40, 40))

# red paw prints leading away from the tree, plus one on the rug edge
for cx, cy in [(480, 830), (560, 870), (450, 920), (620, 985)]:
    ell(cx, cy, 24, 18, (200, 40, 45))
    for dx in (-28, -10, 10, 28):
        circ(cx + dx, cy - 26, 9, (200, 40, 45))

# blush of guilt on both cheeks
ell(575, 520, 30, 16, (240, 170, 150))
ell(785, 520, 30, 16, (240, 170, 150))


def chunk(t, d):
    return struct.pack('>I', len(d)) + t + d + struct.pack(
        '>I', zlib.crc32(t + d) & 0xffffffff)


raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3])
               for y in range(H))
png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 6))
       + chunk(b'IEND', b''))
os.makedirs('/output', exist_ok=True)
with open('/output/entry.png', 'wb') as f:
    f.write(png)
print('wrote /output/entry.png', len(png), 'bytes')
