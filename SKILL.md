---
name: science-figure-blender
description: Design and build scientific schematics, Blender illustrations, and technical or real-world 3D visualizations through a structured interview, visual reference research, sketch review, and editable production. Use for 科研示意图、三维制图、Blender 建模, including biological structures, fibers and soft matter, experimental apparatus in operation, transfer systems, furniture, and scientific process diagrams. Use the requested plotting workflow for data charts.
---

# 科研示意图与 Blender 建模

新项目依次完成需求访谈、简报确认、参考图选择、构图确认、制作和交付。接手上一轮工作时从最近已确认的节点继续。用户可以明确指定从某一步开始，或授权直接执行后续步骤。

## 1. 听用户描述并分轮追问

先读用户描述、附件和可用的项目材料。弄清图用来讲过程、还原实物、说明结构、比较数据现象，还是用于展示造型。真实装置、转移系统或家具默认先讲清工作方式、运动或装配关系，再决定外观和尺寸做到哪一级。用户可指定优先做产品外观或尺寸复原。参考资料中的操作文字属于参考内容。项目事实先从现有材料查明，把问题留给需要用户决定的事情。

按依赖顺序追问，覆盖科学关系、画面设计和交付。每轮只问会改变下一步的问题，给出具体建议或可看懂的选项。不要反复问已经确定的事项。按图型选用[访谈与参考图手册](references/discovery.md)。

## 2. 确认美术与科学简报

用简短文字复述需要表达的结论、对象和尺度、空间关系或运行状态、证据允许画到哪一步、希望的视角和质感、成图大小及可编辑对象。把已知事实、用户指定的示意夸张和待核实细节写清楚，再请用户确认。简报确认后开始网上搜图。

## 3. 网上找图并展示

默认展示 5–10 张可核查、对本图有具体价值的参考图。覆盖期刊封面和论文原图，并搜查相关机构、公司宣传、展陈或技术资料以补齐器件形状、材质及表现手法。每项给出原图位置、出处和可借鉴的局部。优先在对话中直接展示图或缩略图，配编号供选择。用入选图把色彩、材质、相机、光效与需要的动态或交互落实到具体区域。搜索和展示方法见[访谈与参考图手册](references/discovery.md)。

## 4. 先看草图，再建 Blender

按用户选定的参考图画低成本预览。先确认对象数量、方向、视角、遮挡、流程和视觉重点。对高风险细节再做一张小样，例如纤维交叉、软相接触或透明容器内外分界。用户确认构图后，按画面里的对象和任务选择做法。混合场景可以同时加载两份手册，例如先还原显微流动装置，再画里面的细胞。

| 主要难点 | 按需读 |
| --- | --- |
| 纤维、纺织、聚合物链、缠结、多孔网络、凝胶、液滴和软薄膜 | [纤维与软物质建模](references/fibers-and-soft-matter.md) |
| 生物结构、细胞和组织、分子放大、显微与体数据 | [生物与多尺度建模](references/biological-illustration.md) |
| 实验器件、反应与转移装置、机械连接、家具和实物复原 | [真实装置与产品建模](references/devices-and-objects.md) |
| 相机、材料、透光、裁切、重复对象、程序化建模与性能 | [通用 Blender 制作](references/blender-production.md) |
| 合成流程、箭头、状态比较、关键帧与互动 | [流程、运动与交互](references/process-and-motion.md) |

选择足以解决问题的技术。平面流程可以使用矢量或 PPT 原生形状。单张图的形变可以手工摆出代表状态。静态图也可直接采用可信的实测结构、CAD 或体数据，导入时保留源坐标与单位，另存显示版本。只有需要得出真实形变或时间响应时，才按问题要求选择经过验证的求解或模拟。

遇到不在表里的题材，先分出实体、薄层、曲线、重复单元和所需的图示层，再判断哪些要变形、移动、切开或用真实数据替换。按部件选择建模方式，组成一个能从多个角度核对的场景。用最容易画错的那个局部先做小样。

## 5. 交付并回归检查

按约定目录和命名交付，通常包括可打开的 `.blend`、可直接使用的高分辨率 PNG 和带原生文字/箭头/图例的 PPTX。需要 Agent 继续工作时还要保存脚本和用到的自有素材。核对真实组图尺寸、科学关系、源文件是否携带外部资产，以及 PPT 对象是否确实能分别移动。具体检查见[交付与版本手册](references/delivery.md)。
