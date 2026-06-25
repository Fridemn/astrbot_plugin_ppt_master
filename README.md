# PPT Master AstrBot Plugin

`astrbot_plugin_ppt_master` is maintained on top of the upstream [`hugohe3/ppt-master`](https://github.com/hugohe3/ppt-master) project as an AstrBot-oriented fork.

It keeps the main PPT Master workflow, scripts, and documentation, while adding the integration points needed for AstrBot plugin distribution. After installing this plugin, users can run the `ppt-master` workflow directly inside AstrBot without separately cloning the upstream repo, importing a standalone Skill, or manually installing the workflow's own Python dependencies.

## Main capabilities from the upstream workflow

PPT Master itself is a workflow-oriented PPT system for agents. Its main capabilities include:

- Content intake from PDF, DOCX, Excel, PPTX, web pages, Markdown, and related formats
- Native editable PowerPoint generation through an SVG → DrawingML → PPTX pipeline
- Template fill, deck beautification / re-layout, template creation, and brand preset creation
- AI image generation, web image search, icon libraries, formula rendering, and image analysis
- Live preview, visual review, chart verification, and SVG quality checks
- Speaker note splitting, animation configuration, narration audio generation, and final PPTX export

If a user mainly wants to know what they can do after installation, the list above is the core answer.

## What this repository includes

The current plugin bundles:

- The `ppt-master` Skill
- `docs/` and `AGENTS.md`
- A plugin-level `requirements.txt`
- Helper commands: `/pptmaster`, `/pptmaster_doctor`
- An LLM tool: `ppt_master_workspace`

In practice:

- `skills/ppt-master/` is the main executable workflow
- `main.py` is the AstrBot integration layer
- `docs/assets/screenshots/` keeps a small set of upstream screenshots for documentation preview

## Relationship to the upstream project

This section exists mainly to make the origin and scope explicit:

- The workflow, scripts, documentation structure, and main capabilities come from the upstream `ppt-master` repository
- This repository focuses on AstrBot-side pluginization, integration, and distribution rather than claiming to be a from-scratch replacement
- At runtime, AstrBot uses the content in this repository directly instead of requiring a separate standalone `ppt-master` checkout on the user's machine

If users want the latest official examples, upstream changelog context, or the fuller original project framing, they should still visit the upstream project.

## Preview images

The images below are adapted from screenshot assets used in the upstream documentation. They are included here to give users a quick sense of the visual range of PPT Master.

> These are documentation assets, not full example projects.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_pritzker_2026.png" alt="Editorial deck preview" /><br/>
      <sub><b>Editorial</b><br/>Large-image storytelling and strong typographic contrast</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_global_ai_capital.png" alt="Data journalism deck preview" /><br/>
      <sub><b>Data journalism</b><br/>Dense charts and clear information hierarchy</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_swiss_grid.png" alt="Swiss grid deck preview" /><br/>
      <sub><b>Swiss grid</b><br/>Structured layouts and restrained typography</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/screenshots/preview_glassmorphism_demo.png" alt="Glassmorphism product deck preview" /><br/>
      <sub><b>Glassmorphism / product demo</b><br/>Well suited to SaaS, AI product, and interface-forward slides</sub>
    </td>
  </tr>
</table>

## What users will see after installation

After the plugin is installed and enabled, AstrBot will show a `ppt-master` entry in the Skills page. This is the built-in Skill from this repository being displayed, not a second manual Skill installation.

## Recommended usage

1. Install and enable this plugin in AstrBot.
2. Enable the `ppt-master` Skill in the Skills view.
3. Use `Local` execution for the best compatibility.
4. Run `/pptmaster_doctor` if you want a quick dependency check.
5. In an agent chat, explicitly mention `ppt-master`.

Prompt examples:

```text
Please use the ppt-master skill and create a new project from this PDF.
```

```text
Please use the ppt-master skill, create a project under projects/, import this source file, and generate a PPT.
```

## Usage boundary

This repository is already structured as a single-plugin delivery. In normal use, users do not need extra repo cloning, standalone Skill import, or manual dependency installation.

Users may still need to provide or prepare:

- API keys for some optional AI-powered capabilities
- External tools for a few less common conversion paths, such as `pandoc`
- A correct AstrBot execution mode, such as `Local` or a Skill-capable `sandbox`

## Entry points

- Full workflow entrypoint: [skills/ppt-master/SKILL.md](./skills/ppt-master/SKILL.md)
- Agent-oriented repository entrypoint: [AGENTS.md](./AGENTS.md)
- Default project workspace: `projects/` under the AstrBot working directory
- Alternate project location: pass `--dir` to `project_manager.py`

## Upstream repository

- GitHub: <https://github.com/hugohe3/ppt-master>
