#!/usr/bin/env python3
"""
STL-generator voor de ESP32-C6 remote behuizing.

Eenheden: millimeters. Coordinatenstelsel:
  x = voor->achter (voet 0..30), y = breedte, z = omhoog.
De kop heeft een 45-degrees vlak; positie op dat vlak wordt uitgedrukt in
face-frame (s, d, y) met anker A = (0, 0, 78):
  s = langs het vlak omhoog (u = (0.707, 0, 0.707))
  d = loodrecht het vlak in het deel (n = (0.707, 0, -0.707))
  y = breedte

Delen:
  1. behuizing.stl        kop + voet, een stuk, met ESP-pocket, USB-wedge,
                          achterholte, batterijruimte, schuifgeleiders
  2. achterpaneel_kop.stl 2 mm plaat in de achterholte, 4x M2.5
  3. schuifdeksel_voet.stl schuifplaat onderaan de voet
"""

import os
import numpy as np
import trimesh
from shapely.geometry import Polygon
import trimesh.creation as tc
import trimesh.boolean as tb

C = np.sqrt(0.5)
A = np.array([0.0, 0.0, 78.0])
U = np.array([C, 0.0, C])          # langs het 45-graden vlak omhoog
YH = np.array([0.0, 1.0, 0.0])
N = np.array([C, 0.0, -C])         # in het deel

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = os.path.join(OUT, "preview")
os.makedirs(PREVIEW, exist_ok=True)


def face_box(s0, s1, d0, d1, y0, y1):
    """Box uitgelijnd met het 45-graden vlak van de kop."""
    center = A + ((s0 + s1) / 2) * U + ((d0 + d1) / 2) * N + ((y0 + y1) / 2) * YH
    T = np.eye(4)
    T[:3, :3] = np.column_stack([U, YH, -N])
    T[:3, 3] = center
    return tc.box(extents=[s1 - s0, y1 - y0, d1 - d0], transform=T)


def world_box(x0, x1, y0, y1, z0, z1):
    T = np.eye(4)
    T[:3, 3] = [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]
    return tc.box(extents=[x1 - x0, y1 - y0, z1 - z0], transform=T)


def z_clip(mesh, zmin, zmax=140.0):
    """Beperk een mesh tot z >= zmin via doorsnede met een grote box."""
    big = world_box(-60, 90, -45, 45, zmin, zmax)
    return tb.intersection([mesh, big])


def face_cylinder(s, d0, d1, y, radius, sections=32):
    """Cilinder met as loodrecht op het 45-graden vlak (langs n)."""
    center = A + s * U + ((d0 + d1) / 2) * N + y * YH
    R = trimesh.geometry.align_vectors([0, 0, 1], N)
    T = np.eye(4)
    T[:3, :3] = R[:3, :3]
    T[:3, 3] = center
    return tc.cylinder(radius=radius, height=d1 - d0, sections=sections, transform=T)


def prism_y(poly_pts, y0, y1):
    """Prisma: veelhoek in het xz-vlak, geextrudeerd over y."""
    m = trimesh.creation.extrude_polygon(Polygon(poly_pts), height=y1 - y0)
    M = np.array([[1, 0, 0, 0],
                  [0, 0, 1, y0],
                  [0, 1, 0, 0],
                  [0, 0, 0, 1]], dtype=float)
    m.apply_transform(M)
    return m


TAP_POS = [(20, 22), (20, -22), (44, 22), (44, -22)]


def build_behuizing():
    # Kop: profiel in xz, geextrudeerd over y -28..28
    prof = Polygon([(0, 72), (0, 78), (41, 119), (56.5, 103.4), (30, 72)])
    head = trimesh.creation.extrude_polygon(prof, height=56)
    M = np.array([[1, 0, 0, 0],
                  [0, 0, 1, -28],
                  [0, 1, 0, 0],
                  [0, 0, 0, 1]], dtype=float)
    head.apply_transform(M)

    foot = world_box(0, 30, -22, 22, 0, 74)
    body = tb.union([head, foot])

    cuts = []

    # ESP-pocket in het 45-graden vlak (board 44.5 x 24.55, scherm verzonken)
    cuts.append(face_box(8, 54.5, -2, 16, -13.5, 13.5))

    # USB-wedge: wigvormige uitsparing onderin de kop, 17 mm breed
    cuts.append(prism_y([(-1, 70), (-1, 80), (10, 89.5), (17.5, 71.8)], -8.5, 8.5))

    # Achterholte (gesloten met achterpaneel), niet in de voet zakken
    cuts.append(z_clip(face_box(4, 58, 19, 28, -24, 24), 73.5))

    # Batterijruimte 2x 18650 verticaal
    cuts.append(world_box(4.5, 25.5, -19, 19, 2, 71.6))
    # Verhoogd halsvak: BMS + MAX17048 + draden, opent in de pocketvloer
    cuts.append(world_box(14.5, 25.5, -19, 19, 71.6, 77))

    # Vloer-opening onder het board (header-draden laten zakken),
    # rail over blijft liggen voor y 6..13.5 waarop de headerpinnen rusten
    cuts.append(face_box(9, 54, 15.9, 19.2, -13, 6))

    # Schuifgeleiders voor het deksel (gesloten kanaal, open aan y-zijden)
    cuts.append(world_box(2.6, 4.5, -22, 22, 2.0, 4.2))
    cuts.append(world_box(25.5, 27.4, -22, 22, 2.0, 4.2))
    cuts.append(world_box(2.6, 27.4, 18.5, 22.5, 2.0, 4.2))
    cuts.append(world_box(2.6, 27.4, -22.5, -18.5, 2.0, 4.2))

    # 4x M2.5 zelftappende gaten voor het achterpaneel
    for s, y in TAP_POS:
        cuts.append(face_cylinder(s, 15.0, 19.5, y, 1.1))

    return tb.difference([body] + cuts)


def build_achterpaneel():
    plate = z_clip(face_box(19, 58, 19, 21, -23.8, 23.8), 73.5)
    holes = [face_cylinder(s, 16, 22, y, 1.6) for s, y in TAP_POS]
    return tb.difference([plate] + holes)


def build_schuifdeksel():
    return world_box(3.0, 27.0, -20.7, 20.7, 2.1, 3.9)


def validate(name, mesh):
    print(f"{name}: watertight={mesh.is_watertight} "
          f"winding={mesh.is_winding_consistent} "
          f"volume={mesh.volume:.1f} mm^3 faces={len(mesh.faces)}")
    return mesh.is_watertight and mesh.volume > 0


def render(mesh, path, elev=18, azim=-60, title=""):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection="3d")
    tris = mesh.vertices[mesh.faces]
    normals = mesh.face_normals
    light = np.array([0.4, -0.5, 0.75])
    light = light / np.linalg.norm(light)
    lam = np.clip(normals @ light, 0, 1) * 0.7 + 0.3
    colors = np.stack([0.62 * lam, 0.66 * lam, 0.80 * lam, np.ones_like(lam)], axis=1)
    pc = Poly3DCollection(tris, facecolors=colors, edgecolor="none")
    ax.add_collection3d(pc)

    bmin, bmax = mesh.bounds
    ctr = (bmin + bmax) / 2
    span = (bmax - bmin).max() * 0.55
    ax.set_xlim(ctr[0] - span, ctr[0] + span)
    ax.set_ylim(ctr[1] - span, ctr[1] + span)
    ax.set_zlim(ctr[2] - span, ctr[2] + span)
    ax.set_box_aspect([1, 1, 1])
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    if title:
        ax.set_title(title)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def main():
    parts = {
        "behuizing": build_behuizing(),
        "achterpaneel_kop": build_achterpaneel(),
        "schuifdeksel_voet": build_schuifdeksel(),
    }
    ok = True
    for name, mesh in parts.items():
        ok &= validate(name, mesh)
        mesh.export(os.path.join(OUT, name + ".stl"))
        print(f"  -> {name}.stl  bounds={np.round(mesh.bounds, 1).tolist()}")

    render(parts["behuizing"], os.path.join(PREVIEW, "behuizing_iso.png"),
           elev=16, azim=-55, title="Behuizing - iso")
    render(parts["behuizing"], os.path.join(PREVIEW, "behuizing_voor.png"),
           elev=8, azim=-90, title="Behuizing - voorkant (45 graden vlak)")
    render(parts["behuizing"], os.path.join(PREVIEW, "behuizing_zijkant.png"),
           elev=8, azim=0, title="Behuizing - zijkant")
    render(parts["behuizing"], os.path.join(PREVIEW, "behuizing_achter.png"),
           elev=14, azim=105, title="Behuizing - achterkant (paneel-sleuf)")
    render(parts["achterpaneel_kop"], os.path.join(PREVIEW, "achterpaneel.png"),
           elev=22, azim=-50, title="Achterpaneel kop")
    render(parts["schuifdeksel_voet"], os.path.join(PREVIEW, "schuifdeksel.png"),
           elev=30, azim=-60, title="Schuifdeksel voet")

    # Montage-preview: panelen op hun plek
    plate = parts["achterpaneel_kop"].copy()
    plate.apply_translation(np.zeros(3))
    cover = parts["schuifdeksel_voet"].copy()
    asm = parts["behuizing"].copy() + plate + cover
    render(asm, os.path.join(PREVIEW, "montage_iso.png"),
           elev=16, azim=-55, title="Montage (deksel + paneel geplaatst)")

    if not ok:
        raise SystemExit("VALIDATIE FAALT: niet-watertight deel")
    print("OK: alle delen watertight")


if __name__ == "__main__":
    main()
