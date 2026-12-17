"""
Generate museum-grade multi-material PBR .glb 3D models for MARATHA ASTRA
using trimesh and numpy for local Three.js OrbitControls exhibition.
"""
import os
import numpy as np
import trimesh
from trimesh.visual.material import PBRMaterial

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "models")


def make_pbr_material(name: str, rgba: list[int], metallic: float, roughness: float) -> PBRMaterial:
    return PBRMaterial(
        name=name,
        baseColorFactor=rgba,
        metallicFactor=float(metallic),
        roughnessFactor=float(roughness),
    )


def apply_material(mesh: trimesh.Trimesh, material: PBRMaterial) -> trimesh.Trimesh:
    mesh.visual = trimesh.visual.TextureVisuals(material=material)
    return mesh


def build_diamond_blade(length: float, max_width: float, thickness: float, sections: list[tuple[float, float, float]]) -> trimesh.Trimesh:
    """
    Build a diamond-section double-edged blade along +Y from y=0 to y=length.
    sections: list of (t in [0,1], half_width_scale, half_thickness_scale)
    """
    vertices = []
    faces = []
    # 4 vertices per ring: (+X edge, +Z ridge, -X edge, -Z ridge)
    for t, w_scale, th_scale in sections:
        y = t * length
        hw = max(1e-4, 0.5 * max_width * w_scale)
        ht = max(1e-4, 0.5 * thickness * th_scale)
        vertices.extend([
            [hw, y, 0.0],
            [0.0, y, ht],
            [-hw, y, 0.0],
            [0.0, y, -ht],
        ])

    n_rings = len(sections)
    for i in range(n_rings - 1):
        b0 = i * 4
        b1 = (i + 1) * 4
        for j in range(4):
            jn = (j + 1) % 4
            faces.append([b0 + j, b0 + jn, b1 + jn])
            faces.append([b0 + j, b1 + jn, b1 + j])

    # Cap base
    faces.append([0, 2, 1])
    faces.append([0, 3, 2])
    # Cap tip
    top = (n_rings - 1) * 4
    faces.append([top + 0, top + 1, top + 2])
    faces.append([top + 0, top + 2, top + 3])

    mesh = trimesh.Trimesh(vertices=np.array(vertices, dtype=np.float64), faces=np.array(faces, dtype=np.int64), process=True)
    mesh.fix_normals()
    return mesh


def generate_bhala(out_path: str) -> None:
    """Create traditional Maratha cavalry & infantry Bhala (leaf-bladed lance)."""
    steel = make_pbr_material("DamascusSteel", [195, 200, 208, 255], 0.92, 0.24)
    dark_iron = make_pbr_material("ForgedIron", [68, 70, 76, 255], 0.85, 0.42)
    brass = make_pbr_material("AntiqueBrass", [204, 158, 68, 255], 0.90, 0.28)
    teak = make_pbr_material("OiledTeak", [74, 44, 24, 255], 0.05, 0.68)

    scene = trimesh.Scene()

    # Wooden shaft centered vertically along Y (-1.15 to +0.55)
    shaft = trimesh.creation.cylinder(radius=0.022, height=1.70, sections=24)
    shaft.apply_translation([0, -0.30, 0])
    scene.add_geometry(apply_material(shaft, teak), node_name="teak_shaft")

    # Decorative brass grip rings along shaft
    for y_pos in [-0.80, -0.35, 0.15, 0.48]:
        band = trimesh.creation.cylinder(radius=0.0255, height=0.038, sections=24)
        band.apply_translation([0, y_pos, 0])
        scene.add_geometry(apply_material(band, brass), node_name=f"brass_band_{y_pos:.2f}")

    # Socket collar joining shaft to blade
    socket = trimesh.creation.cone(radius=0.032, height=0.14, sections=24)
    socket.apply_translation([0, 0.56, 0])
    scene.add_geometry(apply_material(socket, brass), node_name="brass_socket")

    collar_neck = trimesh.creation.cylinder(radius=0.017, height=0.09, sections=20)
    collar_neck.apply_translation([0, 0.66, 0])
    scene.add_geometry(apply_material(collar_neck, dark_iron), node_name="iron_neck")

    # Leaf-shaped double-edged steel spearhead (0.70 to 1.24)
    blade_sections = [
        (0.00, 0.28, 0.65),
        (0.12, 0.68, 0.95),
        (0.28, 1.00, 1.00),
        (0.55, 0.88, 0.80),
        (0.80, 0.50, 0.52),
        (0.95, 0.16, 0.22),
        (1.00, 0.01, 0.02),
    ]
    blade = build_diamond_blade(length=0.56, max_width=0.11, thickness=0.026, sections=blade_sections)
    blade.apply_translation([0, 0.70, 0])
    scene.add_geometry(apply_material(blade, steel), node_name="spear_blade")

    # Iron butt-spike (sang) at bottom (-1.15 to -1.35)
    butt_collar = trimesh.creation.cylinder(radius=0.024, height=0.06, sections=20)
    butt_collar.apply_translation([0, -1.16, 0])
    scene.add_geometry(apply_material(butt_collar, brass), node_name="butt_collar")

    butt_spike = trimesh.creation.cone(radius=0.022, height=0.22, sections=20)
    butt_spike.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
    butt_spike.apply_translation([0, -1.19, 0])
    scene.add_geometry(apply_material(butt_spike, dark_iron), node_name="butt_spike")

    scene.export(out_path)


def generate_katar(out_path: str) -> None:
    """Create H-frame Indian Katar push dagger."""
    steel = make_pbr_material("WootzSteel", [185, 192, 202, 255], 0.93, 0.22)
    gold_koftgari = make_pbr_material("GoldKoftgari", [214, 173, 72, 255], 0.94, 0.25)

    scene = trimesh.Scene()

    # Triangular armor-piercing blade (+Y from 0.0 to 0.58)
    blade_sections = [
        (0.00, 1.00, 0.95),
        (0.20, 0.82, 0.78),
        (0.50, 0.52, 0.58),
        (0.80, 0.25, 0.45),
        (0.94, 0.11, 0.55),  # thickened armor-piercing tip
        (1.00, 0.01, 0.03),
    ]
    blade = build_diamond_blade(length=0.58, max_width=0.14, thickness=0.028, sections=blade_sections)
    blade.apply_translation([0, 0.02, 0])
    scene.add_geometry(apply_material(blade, steel), node_name="katar_blade")

    # Crossbar bolster at blade base
    bolster = trimesh.creation.box(extents=[0.175, 0.045, 0.038])
    bolster.apply_translation([0, 0.0, 0])
    scene.add_geometry(apply_material(bolster, gold_koftgari), node_name="bolster")

    # Twin parallel side arms extending down (-Y)
    for side in (-1, 1):
        arm = trimesh.creation.box(extents=[0.022, 0.34, 0.030])
        arm.apply_translation([side * 0.076, -0.17, 0])
        scene.add_geometry(apply_material(arm, gold_koftgari), node_name=f"side_arm_{side}")

        finial = trimesh.creation.icosphere(radius=0.018, subdivisions=2)
        finial.apply_translation([side * 0.076, -0.34, 0])
        scene.add_geometry(apply_material(finial, gold_koftgari), node_name=f"finial_{side}")

    # Twin horizontal grip bars inside the H-frame
    for y_grip in [-0.13, -0.22]:
        grip = trimesh.creation.cylinder(radius=0.014, height=0.145, sections=20)
        grip.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 0, 1]))
        grip.apply_translation([0, y_grip, 0])
        scene.add_geometry(apply_material(grip, steel), node_name=f"grip_{y_grip:.2f}")

    scene.export(out_path)


def generate_wagh_nakh(out_path: str) -> None:
    """Create Maratha Wagh Nakh (Tiger Claws) concealed knuckle weapon."""
    dark_steel = make_pbr_material("DarkenedSteel", [130, 136, 146, 255], 0.90, 0.28)
    bronze = make_pbr_material("AgedBronze", [176, 130, 62, 255], 0.88, 0.32)

    scene = trimesh.Scene()

    # Main contoured knuckle bar along X
    bar = trimesh.creation.box(extents=[0.30, 0.034, 0.022])
    scene.add_geometry(apply_material(bar, dark_steel), node_name="knuckle_bar")

    # Twin finger rings at ends
    for side in (-1, 1):
        ring = trimesh.creation.torus(major_radius=0.042, minor_radius=0.0085, major_sections=28, minor_sections=16)
        ring.apply_translation([side * 0.145, 0.055, 0])
        scene.add_geometry(apply_material(ring, bronze), node_name=f"ring_{side}")

    # Four curved steel talons protruding forward (-Z / +Y arc)
    claw_xs = [-0.095, -0.032, 0.032, 0.095]
    for idx, cx in enumerate(claw_xs):
        # Build curved claw from segments
        pts = []
        faces = []
        n_seg = 10
        for s in range(n_seg):
            t = s / (n_seg - 1)
            angle = t * 1.35
            y = -0.015 - np.sin(angle) * 0.14
            z = 0.012 + (1.0 - np.cos(angle)) * 0.11
            r = 0.011 * (1.0 - 0.88 * t) + 0.001
            ring_verts = [
                [cx + r * 0.55, y, z],
                [cx, y - r, z + r * 0.5],
                [cx - r * 0.55, y, z],
                [cx, y + r, z - r * 0.5],
            ]
            pts.extend(ring_verts)
        for s in range(n_seg - 1):
            b0 = s * 4
            b1 = (s + 1) * 4
            for j in range(4):
                jn = (j + 1) % 4
                faces.append([b0 + j, b0 + jn, b1 + jn])
                faces.append([b0 + j, b1 + jn, b1 + j])
        faces.extend([[0, 2, 1], [0, 3, 2]])
        top = (n_seg - 1) * 4
        faces.extend([[top, top + 1, top + 2], [top, top + 2, top + 3]])
        claw = trimesh.Trimesh(vertices=np.array(pts), faces=np.array(faces), process=True)
        claw.fix_normals()
        scene.add_geometry(apply_material(claw, dark_steel), node_name=f"talon_{idx}")

    # Small side claw on outer edge
    spur = trimesh.creation.cone(radius=0.010, height=0.075, sections=16)
    spur.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2.4, [0, 0, 1]))
    spur.apply_translation([0.19, 0.02, 0.0])
    scene.add_geometry(apply_material(spur, dark_steel), node_name="side_spur")

    scene.export(out_path)


def generate_bichwa(out_path: str) -> None:
    """Create Deccani & Maratha Bichwa (scorpion-sting recurved dagger)."""
    steel = make_pbr_material("PolishedSteel", [198, 204, 212, 255], 0.94, 0.20)
    brass = make_pbr_material("DeccanBrass", [196, 154, 66, 255], 0.89, 0.30)

    scene = trimesh.Scene()

    # S-curved double-edged blade along +Y
    n_seg = 16
    verts = []
    faces = []
    for s in range(n_seg):
        t = s / (n_seg - 1)
        y = 0.04 + t * 0.44
        x_curve = 0.045 * np.sin(t * np.pi * 1.45)
        hw = 0.036 * (1.0 - 0.82 * (t ** 1.15)) + 0.002
        ht = 0.011 * (1.0 - 0.72 * t) + 0.0015
        verts.extend([
            [x_curve + hw, y, 0.0],
            [x_curve, y, ht],
            [x_curve - hw, y, 0.0],
            [x_curve, y, -ht],
        ])
    for s in range(n_seg - 1):
        b0 = s * 4
        b1 = (s + 1) * 4
        for j in range(4):
            jn = (j + 1) % 4
            faces.append([b0 + j, b0 + jn, b1 + jn])
            faces.append([b0 + j, b1 + jn, b1 + j])
    faces.extend([[0, 2, 1], [0, 3, 2]])
    top = (n_seg - 1) * 4
    faces.extend([[top, top + 1, top + 2], [top, top + 2, top + 3]])
    blade = trimesh.Trimesh(vertices=np.array(verts), faces=np.array(faces), process=True)
    blade.fix_normals()
    scene.add_geometry(apply_material(blade, steel), node_name="bichwa_blade")

    # Decorative bolster
    bolster = trimesh.creation.cylinder(radius=0.032, height=0.045, sections=20)
    bolster.apply_translation([0, 0.02, 0])
    scene.add_geometry(apply_material(bolster, brass), node_name="bichwa_bolster")

    # Looped knuckle-guard handle extending down (-Y)
    loop = trimesh.creation.torus(major_radius=0.075, minor_radius=0.012, major_sections=32, minor_sections=16)
    # Flatten torus slightly along X for oval grip loop
    verts_loop = loop.vertices.copy()
    verts_loop[:, 0] *= 0.62
    verts_loop[:, 1] *= 1.15
    loop_oval = trimesh.Trimesh(vertices=verts_loop, faces=loop.faces, process=True)
    loop_oval.apply_translation([0, -0.095, 0])
    scene.add_geometry(apply_material(loop_oval, brass), node_name="knuckle_loop")

    # Pommel finial
    pommel = trimesh.creation.cone(radius=0.018, height=0.055, sections=16)
    pommel.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
    pommel.apply_translation([0, -0.22, 0])
    scene.add_geometry(apply_material(pommel, brass), node_name="pommel_finial")

    scene.export(out_path)


def generate_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    generate_bhala(os.path.join(OUTPUT_DIR, "bhala.glb"))
    generate_katar(os.path.join(OUTPUT_DIR, "katar.glb"))
    generate_wagh_nakh(os.path.join(OUTPUT_DIR, "wagh_nakh.glb"))
    generate_bichwa(os.path.join(OUTPUT_DIR, "bichwa.glb"))
    print("Generated local GLB weapon models in:", OUTPUT_DIR)


if __name__ == "__main__":
    generate_all()
