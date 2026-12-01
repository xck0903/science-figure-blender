# Science Figure Blender

[简体中文](README.zh-CN.md) · [Install in Codex](#install-in-codex) · [Download the skill ZIP](https://github.com/xck0903/science-figure-blender/releases/latest) · [Report an issue](https://github.com/xck0903/science-figure-blender/issues)

A Codex skill for turning research sketches, reference images, photos, and measured structures into editable scientific diagrams and Blender scenes. It works with biological illustrations, fibers and soft materials, mechanisms, experimental apparatus, sample-transfer systems, and cutaways or exploded views of physical objects.

## Selected work

![Exploded equipment assembly showing brushed-metal plates, a translucent membrane, and textured porous layers](docs/showcase/exploded-assembly.webp)

**Exploded assembly** · Machined hardware, porous layers, and a translucent membrane.

| Single particle | Woven fibers |
| --- | --- |
| ![An individual faceted particle made of densely packed colored spheres](docs/showcase/particle.webp) | ![Blue and tan fibers alternating above and below one another](docs/showcase/woven-fibers.webp) |

| Soft film and droplets | Layered interface |
| --- | --- |
| ![Translucent green droplets resting on a gently curved blue film](docs/showcase/soft-film.webp) | ![A granular gray layer meeting a clear blue substrate](docs/showcase/layered-interface.webp) |

## Install in Codex

Run this in the project where you want to use the skill. The command also works in PowerShell.

```sh
git clone https://github.com/xck0903/science-figure-blender.git .agents/skills/science-figure-blender
```

For a manual install, download the skill ZIP from Releases, extract the entire `science-figure-blender` folder to `.agents/skills/`, and check that the resulting path is `.agents/skills/science-figure-blender/SKILL.md`. To use the skill across projects, use your personal `~/.agents/skills/` directory instead. See the [Codex skill discovery guide](https://learn.chatgpt.com/docs/build-skills) for details.

Start a Codex session in your project and try one of these prompts.

> Use $science-figure-blender to illustrate how a sample moves between two instruments. I have a phone video and a few measurements. Ask me what the figure should show before looking for references.

> Use $science-figure-blender to design a cross-section of a cell surrounded by an entangled fiber network. Start by clarifying what the fibers touch and which structures should remain visible.

The interview and figure planning can run before Blender is installed. Reference research needs internet access. Rendering the starter scenes requires Blender and its bundled Python. The workflow and modeling notes are in Chinese. Codex can discuss the project with you in the language of your prompt.

## What the workflow does

1. Establish the figure’s purpose, scientific relationships, level of detail, and editable deliverables.
2. After you confirm the brief, curate 5–10 references from journal covers, published figures, or source material such as equipment manuals. Choose what to borrow from each.
3. Review a small sketch or camera study. For physical devices, the default is to show how the parts work together and then decide which dimensions and finishes matter.
4. Build and check the scene. Depending on the brief, output can include an editable Blender project, a render, and a PowerPoint with separately editable labels, arrows, and legends.

Open [SKILL.md](SKILL.md) for the main workflow. The [reference guides](references/) cover fibers and soft matter, biological and multiscale illustrations, devices and physical objects, motion, Blender production, and handoff.

## Run a starter scene

Run from the skill folder. Replace `blender` with the executable’s path if needed. On Windows PowerShell, use `& "C:\Path\To\blender.exe"` in place of `blender`.

```sh
blender --background --factory-startup --python-exit-code 1 --python scripts/scene_starter.py -- ./scratch/fiber-draft --study weave --render
```

| Study | Editable example |
| --- | --- |
| `weave` | Two groups of interlaced fiber curves |
| `soft` | A flexible film and translucent gel droplets |
| `apparatus` | A transfer unit, visible liquid, tubing, and a separate flow guide |
| `layer` | Layered geometry and shared-mesh particles |

Each study creates a `.blend` with two orthographic cameras. `--render` adds two PNGs. Use a fresh output directory for each run. The sample scenes use arbitrary units and were smoke-tested on Blender 5.1.2. They are starting points for new figures.

## Feedback and license

When filing an issue, include the figure type, Blender version, command, and any error or screenshot you can share.

The skill code and written documentation are available under the [MIT License](LICENSE). [Gallery artwork notice](docs/showcase/NOTICE.md).
