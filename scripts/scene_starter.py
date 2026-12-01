"""Build an editable geometry and lighting study in a clean Blender session."""

import argparse
from math import cos, pi, sin, tau
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def move_to(obj, collection):
    for owner in list(obj.users_collection):
        owner.objects.unlink(obj)
    collection.objects.link(obj)


def material(name, color, *, metallic=0.0, roughness=0.32, transmission=0.0):
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*color, 1)
    result.use_nodes = True
    inputs = result.node_tree.nodes['Principled BSDF'].inputs
    inputs['Base Color'].default_value = (*color, 1)
    inputs['Metallic'].default_value = metallic
    inputs['Roughness'].default_value = roughness
    inputs['Transmission Weight'].default_value = transmission
    return result


def layer(collection, name, center, size, finish, bevel_width=.055):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new('Edge highlight', 'BEVEL')
    bevel.width = bevel_width
    bevel.segments = 4
    obj.modifiers.new('Face normals', 'WEIGHTED_NORMAL')
    move_to(obj, collection)


def particles(collection, finish):
    # Reuse one mesh so density can be increased without copying mesh data.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16)
    prototype = bpy.context.object
    mesh = prototype.data
    mesh.name = 'Shared particle mesh'
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    for row in range(6):
        for column in range(12):
            obj = bpy.data.objects.new(f'Particle {row + 1:02d}-{column + 1:02d}', mesh)
            collection.objects.link(obj)
            obj.location = (-2.2 + .40 * column + .10 * (row % 2),
                            -.95 + .37 * row, .82 + .025 * ((row + column) % 3))
            obj.scale = (.21,) * 3
    bpy.data.objects.remove(prototype, do_unlink=True)


def mesh_object(collection, name, vertices, faces, finish):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj


def tube(collection, name, points, radius, finish):
    """Maintain an editable centerline and use a circular cross section."""
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    control = curve.splines.new('POLY')
    control.points.add(len(points) - 1)
    for target, point in zip(control.points, points):
        target.co = (*point, 1)
    curve.materials.append(finish)
    obj = bpy.data.objects.new(name, curve)
    collection.objects.link(obj)
    return obj


def build_layers(groups):
    metal = material('Cool metal', (.31, .37, .43), metallic=.73, roughness=.28)
    membrane = material('Ice-blue polymer', (.24, .65, .82), roughness=.18, transmission=.38)
    particulate = material('Surface particles', (.18, .25, .34), metallic=.32)
    geometry = groups['Layer geometry']
    layer(geometry, 'Metal support', (0, 0, .18), (5.2, 2.6, .36), metal)
    layer(geometry, 'Polymer section', (0, 0, .51), (5.0, 2.4, .29), membrane)
    particles(groups['Surface particles'], particulate)


def build_weave(groups):
    pitch, lift, radius = .48, .079, .067
    warp = material('Warp / blue', (.025, .31, .55), roughness=.32)
    weft = material('Weft / warm', (.71, .34, .14), roughness=.38)
    for row in range(-3, 4):
        points = [(pitch*i/16, row*pitch, lift*cos(pi*(i/16+row))) for i in range(-76, 77)]
        tube(groups['Warp'], f'Warp {row + 4:02}', points, radius, warp)
    for column in range(-4, 5):
        points = [(column*pitch, pitch*i/16, -lift*cos(pi*(column+i/16))) for i in range(-60, 61)]
        tube(groups['Weft'], f'Weft {column + 5:02}', points, radius, weft)


def membrane_height(x, y):
    return .15*sin(1.35*x+.42*y)*cos(1.52*y)+.055*cos(2.8*x-y)


def build_soft(groups):
    film = material('Flexible film', (.042, .32, .43), roughness=.38)
    gel = material('Clear soft phase', (.15, .69, .57), roughness=.14, transmission=.60)
    nx, ny = 56, 36
    vertices = []
    for j in range(ny):
        y = -1.45+2.9*j/(ny-1)
        for i in range(nx):
            x = -2.5+5*i/(nx-1)
            vertices.append((x, y, membrane_height(x, y)))
    faces = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i)
             for j in range(ny-1) for i in range(nx-1)]
    shell = mesh_object(groups['Membrane'], 'Flexible film', vertices, faces, film)
    shell.modifiers.new('Film thickness', 'SOLIDIFY').thickness = .065
    shell.modifiers.new('Soft edge', 'BEVEL').width = .018
    for face in shell.data.polygons:
        face.use_smooth = True
    for i, (x, y, rx, ry, rz) in enumerate([(-1.1,-.38,.68,.51,.38),(.05,.46,.82,.58,.44),(1.31,-.35,.47,.34,.28)], 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24)
        drop = bpy.context.object
        drop.name = f'Soft drop {i}'
        for vertex in drop.data.vertices:
            vx, vy, vz = vertex.co
            px = x+rx*vx*(1+.10*vy)
            py = y+ry*vy*(1+.16*vx)
            pz = membrane_height(px, py)+rz*(vz+1)*.72-.015
            vertex.co = (px, py, pz)
        drop.data.materials.append(gel)
        for face in drop.data.polygons:
            face.use_smooth = True
        move_to(drop, groups['Soft droplets'])


def sleeve(collection, name, center, outer, wall, depth, finish):
    n = 64
    x, y, z = center
    rings = [(outer,z-depth/2),(outer,z+depth/2),(outer-wall,z+depth/2),(outer-wall,z-depth/2)]
    vertices = [(x+r*cos(tau*i/n),y+r*sin(tau*i/n),level) for r,level in rings for i in range(n)]
    faces = [(a*n+i,a*n+(i+1)%n,((a+1)%4)*n+(i+1)%n,((a+1)%4)*n+i)
             for a in range(4) for i in range(n)]
    obj = mesh_object(collection, name, vertices, faces, finish)
    for p in obj.data.polygons:
        p.use_smooth = p.index // n in (0, 2)
    edge = obj.modifiers.new('Rounded rim', 'BEVEL')
    edge.width = .008
    edge.segments = 3


def build_apparatus(groups):
    shell = material('Warm instrument casing', (.57, .61, .60), metallic=.20, roughness=.30)
    dark = material('Powder coated frame', (.065, .094, .11), metallic=.40)
    glass = material('Inspection sleeve', (.74, .90, .91), roughness=.10, transmission=.92)
    liquid = material('Visible fluid region', (.025, .44, .64), roughness=.20, transmission=.22)
    signal = material('Separate path marker', (.84, .33, .075))
    structure = groups['Apparatus']
    layer(structure, 'Work surface', (0, 0, .16), (5.8, 2.8, .32), dark)
    layer(structure, 'Transfer body', (-1.65, .18, 1.00), (1.55, 1.43, 1.28), shell)
    layer(structure, 'Viewing panel', (-1.65,-.54,1.19), (1.08,.08,.40), dark)
    layer(structure, 'Vessel mount', (1.30, 0, .43), (1.64,1.62,.22), shell)
    sleeve(structure, 'Visible hollow sleeve', (1.30,0,1.11), .61,.053,1.16,glass)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=.548, depth=.49, location=(1.30,0,.79))
    fill = bpy.context.object
    fill.name = 'Separate medium geometry'
    fill.data.materials.append(liquid)
    for face in fill.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    move_to(fill, groups['Medium'])
    p0, p1, p2, p3 = map(Vector, [(-1.04,.34,1.43),(-.4,.34,2.16),(1.20,.34,2.35),(1.30,.34,1.35)])
    hose = []
    for i in range(51):
        t = i/50
        u = 1-t
        hose.append(u**3*p0+3*u*u*t*p1+3*u*t*t*p2+t**3*p3)
    tube(groups['Connections'], 'Editable connection centerline', hose, .07, dark)
    for index, sample in enumerate((12, 24, 36), 1):
        tangent = hose[sample + 1] - hose[sample - 1]
        center = hose[sample] + Vector((0,-.13,.10))
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=.095, depth=.23, location=center)
        marker = bpy.context.object
        marker.name = f'Path guide {index}'
        marker.rotation_euler = tangent.to_track_quat('Z','Y').to_euler()
        marker.data.materials.append(signal)
        move_to(marker, groups['Path overlay'])


STUDIES = {
    'layer': (build_layers, ('Layer geometry', 'Surface particles'), .45),
    'weave': (build_weave, ('Warp', 'Weft'), 0),
    'soft': (build_soft, ('Membrane', 'Soft droplets'), .1),
    'apparatus': (build_apparatus, ('Apparatus', 'Medium', 'Connections', 'Path overlay'), 1.02),
}


def area(collection, name, location, target, power, size, color):
    data = bpy.data.lights.new(name, type='AREA')
    data.energy = power
    data.shape = 'DISK'
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = location
    aim(obj, target)


def camera(collection, name, location, target, width):
    data = bpy.data.cameras.new(name)
    data.type = 'ORTHO'
    data.ortho_scale = width
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = location
    aim(obj, target)
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir', type=Path)
    parser.add_argument('--study', choices=STUDIES, default='layer')
    parser.add_argument('--render', action='store_true', help='Also render both camera views')
    parser.add_argument('--samples', type=int, default=12)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
    if args.samples < 1:
        parser.error('--samples must be positive')

    out = args.output_dir.resolve()
    blend = out / f'{args.study}-study.blend'
    views = ('oblique', 'low-angle')
    outputs = [blend, *(out / f'{name}.png' for name in views)] if args.render else [blend]
    for path in outputs:
        if path.exists():
            parser.error(f'Output already exists: {path}')
    out.mkdir(parents=True, exist_ok=True)

    # Reset only the in-memory scene. The caller's existing files are not opened.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = f'{args.study.capitalize()} study'
    builder, group_names, focus = STUDIES[args.study]
    groups = {}
    for name in (*group_names, 'Cameras and lights'):
        groups[name] = bpy.data.collections.new(name)
        scene.collection.children.link(groups[name])
    scene['Description'] = 'Generic geometry and camera study in arbitrary units'
    builder(groups)

    rig = groups['Cameras and lights']
    target = (0, 0, focus)
    area(rig, 'Key', (-4, -5, 7), target, 720, 5, (1, .93, .87))
    area(rig, 'Rim', (2, 4, 5), target, 870, 4, (.70, .86, 1))
    area(rig, 'Fill', (5, -3, 3), target, 220, 5, (.84, .92, 1))
    width = 7.6 if args.study == 'apparatus' else 6.8
    cameras = (camera(rig, 'Oblique', (3.8, -7.3, 5.0), target, width),
               camera(rig, 'Low angle', (3.8, -7.3, 2.8), target, width))
    scene.camera = cameras[0]
    scene.world = bpy.data.worlds.new('Soft neutral environment')
    scene.world.use_nodes = True
    scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .35
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 960
    scene.render.resolution_y = 560
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.filepath = '//oblique.png'
    for screen in bpy.data.screens:
        for area_view in screen.areas:
            if area_view.type == 'VIEW_3D':
                area_view.spaces.active.region_3d.view_perspective = 'CAMERA'
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))

    if args.render:
        for name, view in zip(views, cameras):
            scene.camera = view
            scene.render.filepath = str(out / f'{name}.png')
            bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    main()
