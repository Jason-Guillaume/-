# 《挚友》Blender 4.5 LTS 3D 动画制作工作区

## 本机环境
- **Blender 路径**：`/Applications/Blender.app/Contents/MacOS/Blender`
- **已验证版本**：`Blender 4.5.18 LTS`（Intel x86_64 官方长期支持版，EEVEE Next 实时光追正常）
- **双击打开样片工程**：`open "/Users/a1/Desktop/视频制作/挚友/blender-3d/zhiyou_07_busstop.blend"`

## 目录规范
- `models/`：放入由 **腾讯混元 3D / Tripo3D / Meshy** 生成并自动绑骨的 3D 角色模型：
  - `linyu.glb`（或 `.fbx`）
  - `suqing.glb`（或 `.fbx`）
  - `guchuan.glb`（或 `.fbx`）
- `motions/`：放入从 **Mixamo**（https://www.mixamo.com）免费导出的骨骼动作 `.fbx`（如 `walk.fbx`、`run.fbx`、`wave.fbx`、`sit_idle.fbx`、`turn_look.fbx`）
- `renders/`：Blender 命令行批量输出的 1080p 3D 镜头序列 / MP4，后续直接无缝对接 `remotion-app` 叠合微信 UI 与卡拉 OK 逐字歌词。
