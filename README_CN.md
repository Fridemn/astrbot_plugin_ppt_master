# PPT Master AstrBot 插件

`astrbot_plugin_ppt_master` 用于在 AstrBot 中提供 `ppt-master` 工作流。

本仓库基于上游 [`hugohe3/ppt-master`](https://github.com/hugohe3/ppt-master) 维护，并补充了 AstrBot 插件所需的接入代码、配置和分发结构。安装并启用后，可以直接在 AstrBot 中使用内置的 `ppt-master` Skill。

## 功能说明

本插件保留了上游 PPT Master 的主要工作流，常见能力包括：

- 从 PDF、DOCX、Excel、PPTX、网页、Markdown 等来源导入内容
- 通过 `SVG -> DrawingML -> PPTX` 流程生成可继续编辑的 PowerPoint
- 套模板、重排美化、创建模板、创建品牌预设
- 生成配图、检索图片、使用图标与公式资源
- 进行预览、视觉检查、图表校验、SVG 质量检查
- 生成备注、配置动画、导出最终 PPTX

## 仓库内容

插件目录中包含以下内容：

- `skills/ppt-master/`：PPT Master 工作流本体
- `main.py`：AstrBot 插件入口
- `AGENTS.md`：面向 Agent 的仓库说明
- `docs/`：随插件提供的文档
- `requirements.txt`：插件依赖
- `/pptmaster`、`/pptmaster_doctor`：辅助命令
- `ppt_master_workspace`：提供给 Agent 的工具入口

## 安装后说明

安装并启用插件后，AstrBot 会在 Skills 页面中显示 `ppt-master`。这是插件内置 Skill 的正常表现，不表示系统中额外安装了另一份独立 Skill。

一般情况下，用户不需要再单独克隆上游仓库，也不需要再手动导入 Skill。

## 使用方式

1. 在 AstrBot 中安装并启用本插件。
2. 在 Skills 页面启用 `ppt-master`。
3. 建议使用 `Local` 执行模式。
4. 首次使用前可执行 `/pptmaster_doctor` 检查运行环境。
5. 在 Agent 对话中明确要求使用 `ppt-master`。

示例：

```text
请使用 ppt-master skill，根据这份 PDF 创建一个新项目并生成 PPT。
```

```text
请使用 ppt-master skill，在 projects/ 下创建项目，导入这份资料，然后生成 PPT。
```

## 使用边界

本插件已经按单插件形式整理。正常使用时，不需要再额外安装独立 Skill 或再准备一份单独的 `ppt-master` 仓库。

以下内容仍需要根据实际情况准备：

- 某些可选 AI 能力所需的 API Key
- 某些格式转换依赖的外部工具，例如 `pandoc`
- AstrBot 侧可用的执行模式，例如 `Local` 或支持 Skill 的 `sandbox`

## 与上游仓库的关系

- 本仓库中的工作流、脚本、参考文档和主要能力来自上游 `ppt-master`
- 本仓库的主要工作是 AstrBot 场景下的插件化、接入和分发
- 运行时直接使用当前仓库中的内容，不依赖用户机器上另有一份独立的 `ppt-master`

如果需要查看上游最新示例、更新记录或完整仓库内容，可以前往原始仓库。

## 示例截图

下面的图片来自上游文档中的展示资源，用于说明部分版式风格。这些图片仅用于文档展示，不包含完整示例工程。

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_pritzker_2026.png" alt="杂志风示例" /><br/>
      <sub><b>杂志风 / Editorial</b><br/>适合建筑、品牌、叙事类内容</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_global_ai_capital.png" alt="新闻数据风示例" /><br/>
      <sub><b>新闻 / 数据风</b><br/>适合研究和分析型汇报</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_swiss_grid.png" alt="瑞士风示例" /><br/>
      <sub><b>瑞士风 / Swiss Grid</b><br/>适合学术和结构化表达</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_glassmorphism_demo.png" alt="毛玻璃产品风示例" /><br/>
      <sub><b>产品演示风 / Glassmorphism</b><br/>适合 SaaS、AI 产品和界面展示</sub>
    </td>
  </tr>
</table>

## 入口文件

- 工作流入口：[skills/ppt-master/SKILL.md](./skills/ppt-master/SKILL.md)
- Agent 入口：[AGENTS.md](./AGENTS.md)
- 默认项目目录：AstrBot 当前工作目录下的 `projects/`
- 如需指定项目目录，可为 `project_manager.py` 传入 `--dir`

## 上游项目

- GitHub: <https://github.com/hugohe3/ppt-master>
