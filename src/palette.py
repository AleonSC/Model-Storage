"""Shared colour palette. Every model uses this one palette texture, so the whole
library can share a single material and be recoloured by swapping one PNG.

Only append new colours at the end: a colour's slot number is baked into model UVs.
"""
import struct
import zlib

COLS, ROWS, CELL = 16, 16, 8  # 256 slots, 128x128 px

_M = dict(m=0.55, r=0.38)  # default metal look


def _g(hexes, **kw):
    out = []
    for pair in hexes.split():
        name, h = pair.split(":")
        out.append((name, h, kw))
    return out


# name:hex, m = metallic, r = roughness, e = emissive strength, a = alpha
_ALL = (
    _g("white:f2f2ee snow:e9f1f7 lightgray:c4c8cc gray:8d9298 darkgray:5a5f66 charcoal:383c42 black:1d1f23")
    + _g("wood:9a6a3f wood_dark:6b4628 wood_light:c6935a bark:5e4632 birch:ddd6c6 plank:b07f4c leather:8a5433 "
         "leather_dark:553320 dirt:7b5a3c mud:574130 sand:e2c98f sandstone:cfa96d clay:b5694a")
    + _g("grass:79b04a grass_dark:578a3a leaf:5d9c3f leaf_dark:3f7a35 leaf_light:93c256 pine:2f6345 moss:6f8241 "
         "olive:6a6b3a lime:a6dc3c green:3aa655 mint:9fe0bd")
    + _g("yellow:f6cf3b orange:ef8a2e amber:e0a02b straw:dcbf6a wheat:e6c65c cream:f4e6c6 "
         "red:d13b3b red_dark:8e2630 brick:a7523f pink:f2a0b5 hotpink:e6508f rose:c9546b maroon:642231")
    + _g("blue:3b78c9 blue_dark:28508f navy:22304f sky:86c5ea cyan:3cc6d6 teal:23867f purple:7d4bb0 violet:a274d8 "
         "lavender:cbb7ea water:3f93cf ice:bfe6f2")
    + _g("stone:8f918c stone_dark:63666a stone_light:b9b9b0 marble:e4e1da slate:4c5666 cobble:7b7a74 "
         "concrete:a9a8a2 asphalt:45484d plaster:e9dfc9")
    + _g("iron:787c82 steel:b4bcc4 silver:d8dde2 gold:eebb3a bronze:b0773c copper:c9713f brass:cfa349 "
         "cobalt:3f66b8 obsidian:3b2c52 gunmetal:474c55 rust:9a5230 chrome:dfe5ea", **_M)
    + _g("skin1:f6d3b8 skin2:e3ae86 skin3:bf8357 skin4:8c5a3a skin5:5b3a28 skin_green:7fa650 skin_gray:9fa79a "
         "bone:ece3cb hair_brown:59391f hair_black:25201f hair_blond:e0b95a hair_red:b24f25 hair_gray:b3b3b3")
    + _g("glow_yellow:ffe36b glow_orange:ff9a3c glow_red:ff4b3e glow_blue:4c8dff glow_cyan:62f0ff glow_green:6dff7a "
         "glow_purple:b56bff glow_white:fff8e6 glow_pink:ff6bc6 lava:ff6a1f", e=1.0)
    + _g("glass:cfe8f2 glass_dark:2b3a48 glass_blue:4aa3e8 glass_green:58d070 glass_red:e84c4c glass_amber:f0a838 "
         "glass_purple:a860e0", a=0.5, r=0.08)
    + _g("bread:d89a4e crust:a9652c meat:c65a50 meat_cooked:7d432a cheese:f5c444 chocolate:4f2d1c tomato:d9402f "
         "lettuce:8ccb4a yolk:f8b62d salmon:f29270 grape:6c3a86 carrot:ee7d25 pumpkin:e2761d frosting:fbd3e0")
    + _g("screen:24507a", e=0.6)
    + _g("rubber:26282b", r=0.95)
)

SLOT = {name: i for i, (name, _, _) in enumerate(_ALL)}
assert len(SLOT) == len(_ALL) <= COLS * ROWS, "duplicate colour or palette full"
GLASS = {i for i, (_, _, k) in enumerate(_ALL) if k.get("a", 1) < 1}


def uv(slot):
    return ((slot % COLS + 0.5) / COLS, (slot // COLS + 0.5) / ROWS)


def _png(rows, channels):
    raw = b"".join(b"\0" + bytes(r) for r in rows)
    w, h = len(rows[0]) // channels, len(rows)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))

    head = struct.pack(">IIBBBBB", w, h, 8, {3: 2, 4: 6}[channels], 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def _image(pixel, channels):
    rows = []
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            i = r * COLS + c
            row += list(pixel(_ALL[i]) if i < len(_ALL) else (0,) * channels) * CELL
        rows += [row] * CELL
    return _png(rows, channels)


def _rgb(entry):
    return tuple(bytes.fromhex(entry[1]))


def textures():
    """(base colour RGBA, metallic-roughness RGB, emissive RGB) as PNG bytes."""
    return (
        _image(lambda e: (*_rgb(e), round(e[2].get("a", 1) * 255)), 4),
        _image(lambda e: (0, round(e[2].get("r", 0.85) * 255), round(e[2].get("m", 0) * 255)), 3),
        _image(lambda e: tuple(round(x * e[2].get("e", 0)) for x in _rgb(e)), 3),
    )
