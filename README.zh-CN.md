# Science Figure Blender

[English](README.md) · [下载 Skill ZIP](https://github.com/xck0903/science-figure-blender/releases/latest) · [反馈问题](https://github.com/xck0903/science-figure-blender/issues)

这是一个 Codex Skill，用来把文字、草图、照片和实测结构做成可编辑的科研示意图或 Blender 场景。适合生物与多尺度图、纤维和软物质、正在运行的实验器件、转移装置，以及家具、产品的剖面或拆解图。

![四种 Blender 起步场景，每种有两个视角](docs/starter-studies.png)

## 安装

在自己的项目目录里运行这一行。PowerShell 也可使用。

```sh
git clone https://github.com/xck0903/science-figure-blender.git .agents/skills/science-figure-blender
```

也可以从 Releases 下载 ZIP，把整个 `science-figure-blender` 文件夹解压到项目的 `.agents/skills/`。确认 `SKILL.md` 位于技能目录的第一层。想在多个项目里都使用时，可以放到用户目录下的 `~/.agents/skills/`。

在项目里打开新的 Codex 对话，可以这样开始：

> 用 $science-figure-blender 帮我画一个正在运行的样品转移装置。我有现场照片和一段视频。先追问我最想讲清楚哪一步，再去找参考图。

## 怎么工作

先分轮确认画面要传达的结论、结构关系和用途。简报确认后，找 **5–10 张参考图**供选择，包括期刊封面、论文图和适合题材的原始资料。你可以分别选某张图的镜头、另一张图的材质。看过草图并确认构图后，再进行正式建模。遇到真实装置，默认先讲明零件如何配合和运动，然后决定外观与尺寸精度。

[SKILL.md](SKILL.md) 是流程入口。[参考手册](references/) 涵盖生物与多尺度、纤维和软物质、器件和家具、流程和动态，以及 Blender 制作和可编辑文件交付。

## 试跑 Blender

用 Blender 自带的 Python 运行。请在技能目录执行下面的命令。如果 Windows 没有将 Blender 加入 PATH，用 `& "C:\Path\To\blender.exe"` 替换命令开头的 `blender`。

```sh
blender --background --factory-startup --python-exit-code 1 --python scripts/scene_starter.py -- ./scratch/fiber-draft --study weave --render
```

- `weave` 生成两组交错的可编辑纤维曲线。
- `soft` 生成有厚度的柔性薄膜和半透明凝胶滴。
- `apparatus` 生成带管路、液体和独立流向标记的通用转移装置。
- `layer` 生成分层截面和共享网格的颗粒。

每种示例都有两个正交相机。`--render` 会额外输出两张 PNG。请为每次试跑选一个新目录。示例采用任意单位，已在 Blender 5.1.2 实跑。

代码、文档和示例预览采用 [MIT 许可](LICENSE)。反馈问题时，可以附图的类型、Blender 版本、命令和可以公开的截图。
