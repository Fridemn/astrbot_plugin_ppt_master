from __future__ import annotations

import importlib.util
from pathlib import Path

from astrbot.api import llm_tool, logger, star
from astrbot.api.event import AstrMessageEvent, MessageEventResult, filter
from astrbot.core.utils.astrbot_path import get_astrbot_data_path

CORE_DEPENDENCIES: tuple[tuple[str, str], ...] = (
    ("python-pptx", "pptx"),
    ("Pillow", "PIL"),
    ("svglib", "svglib"),
    ("reportlab", "reportlab"),
)

OPTIONAL_DEPENDENCIES: tuple[tuple[str, str], ...] = (
    ("PyMuPDF", "fitz"),
    ("mammoth", "mammoth"),
    ("openpyxl", "openpyxl"),
    ("beautifulsoup4", "bs4"),
    ("requests", "requests"),
    ("curl_cffi", "curl_cffi"),
    ("google-genai", "google.genai"),
    ("edge-tts", "edge_tts"),
    ("flask", "flask"),
)


@star.register(
    "astrbot_plugin_ppt_master",
    "fridemn",
    "Bundle ppt-master into a single AstrBot plugin with a built-in skill.",
    "0.2.0",
    "https://github.com/hugohe3/ppt-master",
)
class PptMasterPlugin(star.Star):
    """Expose the vendored PPT Master workflow as a single AstrBot plugin."""

    def __init__(
        self,
        context: star.Context,
        config: dict | None = None,
    ) -> None:
        """Initialize the plugin.

        Args:
            context: AstrBot plugin context.
            config: Plugin configuration loaded from AstrBot.
        """
        super().__init__(context, config)
        self.config = config or {}

    async def initialize(self) -> None:
        """Log the vendored bundle paths when the plugin is enabled."""
        logger.info(
            "PPT Master plugin enabled. plugin=%s skill=%s docs=%s",
            self._display_path(self._plugin_dir()),
            self._display_path(self._skill_dir()),
            self._display_path(self._docs_dir()),
        )

    def _astrbot_root(self) -> Path:
        """Return the AstrBot root directory.

        Returns:
            Absolute AstrBot root path.
        """
        return Path(get_astrbot_data_path()).resolve().parent

    def _plugin_dir(self) -> Path:
        """Return the plugin root directory.

        Returns:
            Absolute plugin directory path.
        """
        return Path(__file__).resolve().parent

    def _python_command(self) -> str:
        """Return the Python executable shown in user-facing commands.

        Returns:
            A display-only Python command.
        """
        python_command = str(self.config.get("python_command", "python3")).strip()
        return python_command or "python3"

    def _display_path(self, path: Path) -> str:
        """Render a stable user-facing path.

        Args:
            path: Path to render.

        Returns:
            Forward-slash path relative to the AstrBot root when possible.
        """
        root_dir = self._astrbot_root()
        try:
            return path.resolve().relative_to(root_dir).as_posix()
        except ValueError:
            return path.resolve().as_posix()

    def _skill_dir(self) -> Path:
        """Return the bundled skill directory.

        Returns:
            Absolute bundled skill directory path.
        """
        return self._plugin_dir() / "skills" / "ppt-master"

    def _skill_md_path(self) -> Path:
        """Return the bundled main SKILL.md path.

        Returns:
            Absolute SKILL.md path.
        """
        return self._skill_dir() / "SKILL.md"

    def _docs_dir(self) -> Path:
        """Return the bundled docs directory.

        Returns:
            Absolute docs directory path.
        """
        return self._plugin_dir() / "docs"

    def _requirements_path(self) -> Path:
        """Return the plugin requirements file path.

        Returns:
            Absolute requirements.txt path.
        """
        return self._plugin_dir() / "requirements.txt"

    def _agents_md_path(self) -> Path:
        """Return the bundled AGENTS.md path.

        Returns:
            Absolute AGENTS.md path.
        """
        return self._plugin_dir() / "AGENTS.md"

    def _readme_cn_path(self) -> Path:
        """Return the Chinese README path.

        Returns:
            Absolute README_CN.md path.
        """
        return self._plugin_dir() / "README_CN.md"

    def _default_projects_dir(self) -> Path:
        """Return the recommended default projects directory.

        Returns:
            Absolute projects directory path under the AstrBot workspace.
        """
        return self._astrbot_root() / "projects"

    def _find_missing_dependencies(
        self,
        dependencies: tuple[tuple[str, str], ...],
    ) -> list[str]:
        """Return the missing dependency labels for a dependency list.

        Args:
            dependencies: Pairs of display name and import target.

        Returns:
            Missing dependency display names.
        """
        missing: list[str] = []
        for display_name, import_name in dependencies:
            try:
                spec = importlib.util.find_spec(import_name)
            except (ImportError, ModuleNotFoundError, ValueError):
                spec = None
            if spec is None:
                missing.append(display_name)
        return missing

    def _bundle_report(self) -> dict[str, object]:
        """Build a compact report for the vendored bundle.

        Returns:
            File checks, key paths, and dependency status for the plugin bundle.
        """
        return {
            "plugin_dir": self._plugin_dir(),
            "skill_dir": self._skill_dir(),
            "skill_md": self._skill_md_path(),
            "docs_dir": self._docs_dir(),
            "requirements": self._requirements_path(),
            "agents_md": self._agents_md_path(),
            "readme_cn": self._readme_cn_path(),
            "default_projects_dir": self._default_projects_dir(),
            "plugin_exists": self._plugin_dir().is_dir(),
            "skill_md_exists": self._skill_md_path().is_file(),
            "project_manager_exists": (
                self._skill_dir() / "scripts" / "project_manager.py"
            ).is_file(),
            "docs_exists": self._docs_dir().is_dir(),
            "requirements_exists": self._requirements_path().is_file(),
            "agents_md_exists": self._agents_md_path().is_file(),
            "readme_cn_exists": self._readme_cn_path().is_file(),
            "core_missing": self._find_missing_dependencies(CORE_DEPENDENCIES),
            "optional_missing": self._find_missing_dependencies(OPTIONAL_DEPENDENCIES),
        }

    def _install_command(self) -> str:
        """Return the manual dependency repair command.

        Returns:
            User-facing pip install command.
        """
        return (
            f"{self._python_command()} -m pip install -r "
            f"{self._display_path(self._requirements_path())}"
        )

    def _workspace_summary(self) -> str:
        """Build the summary text shared by the command and the LLM tool.

        Returns:
            A compact workspace summary for the agent or the user.
        """
        report = self._bundle_report()
        plugin_dir = report["plugin_dir"]
        skill_dir = report["skill_dir"]
        default_projects_dir = report["default_projects_dir"]
        assert isinstance(plugin_dir, Path)
        assert isinstance(skill_dir, Path)
        assert isinstance(default_projects_dir, Path)

        lines = [
            "PPT Master workspace summary",
            f"- plugin_root: {self._display_path(plugin_dir)}",
            f"- skill_name: {skill_dir.name}",
            f"- skill_dir: {self._display_path(skill_dir)}",
            f"- skill_file: {self._display_path(self._skill_md_path())}",
            f"- agents_file: {self._display_path(self._agents_md_path())}",
            f"- docs_root: {self._display_path(self._docs_dir())}",
            f"- readme_cn: {self._display_path(self._readme_cn_path())}",
            f"- install_command: {self._install_command()}",
            f"- default_projects_dir: {self._display_path(default_projects_dir)}",
            "- project_note: Run project_manager without --dir to create projects under the current workspace projects/ directory.",
            "- path_rule: In the bundled markdown docs, resolve `${SKILL_DIR}` to the skill_dir above.",
            "- execution_note: Prefer Local mode for the full workflow; explicitly mention `ppt-master` in the agent chat.",
        ]

        core_missing = report["core_missing"]
        optional_missing = report["optional_missing"]
        assert isinstance(core_missing, list)
        assert isinstance(optional_missing, list)

        if core_missing:
            lines.append("- missing_core_dependencies: " + ", ".join(core_missing))
        else:
            lines.append("- missing_core_dependencies: none")

        if optional_missing:
            lines.append(
                "- missing_optional_dependencies: " + ", ".join(optional_missing)
            )
        else:
            lines.append("- missing_optional_dependencies: none")

        return "\n".join(lines)

    @filter.command("pptmaster")
    async def pptmaster_help(self, event: AstrMessageEvent) -> None:
        """Show the recommended AstrBot-side workflow for PPT Master."""
        projects_display = self._display_path(self._default_projects_dir())
        lines = [
            "PPT Master is enabled as a single bundled plugin.",
            "",
            "- Built-in Skill: `ppt-master`",
            f"- Skill file: `{self._display_path(self._skill_md_path())}`",
            f"- Bundled docs: `{self._display_path(self._docs_dir())}`",
            f"- Default projects directory: `{projects_display}`",
            "",
            "Recommended flow:",
            "1. Enable the `ppt-master` skill in the Skills view.",
            "2. Use Local execution for the best compatibility.",
            "3. Run `/pptmaster_doctor` if you want a quick dependency check.",
            "4. In an agent chat, explicitly mention `ppt-master`.",
            "",
            "Prompt examples:",
            f"`Please use the ppt-master skill and create a new project under {projects_display} from this PDF.`",
            "`请使用 ppt-master skill，先创建项目，再把这份资料导入进去并生成 PPT。`",
        ]
        event.set_result(MessageEventResult().message("\n".join(lines)))

    @filter.command("pptmaster_doctor")
    async def pptmaster_doctor(self, event: AstrMessageEvent) -> None:
        """Check the vendored bundle path and common dependencies."""
        report = self._bundle_report()

        def status_text(ok: bool) -> str:
            return "OK" if ok else "MISSING"

        plugin_dir = report["plugin_dir"]
        skill_md = report["skill_md"]
        docs_dir = report["docs_dir"]
        default_projects_dir = report["default_projects_dir"]
        assert isinstance(plugin_dir, Path)
        assert isinstance(skill_md, Path)
        assert isinstance(docs_dir, Path)
        assert isinstance(default_projects_dir, Path)

        lines = [
            "PPT Master doctor",
            f"- plugin_dir: `{self._display_path(plugin_dir)}` [{status_text(bool(report['plugin_exists']))}]",
            f"- skill_md: `{self._display_path(skill_md)}` [{status_text(bool(report['skill_md_exists']))}]",
            "- project_manager: "
            f"`{self._display_path(self._skill_dir() / 'scripts' / 'project_manager.py')}` "
            f"[{status_text(bool(report['project_manager_exists']))}]",
            f"- docs_dir: `{self._display_path(docs_dir)}` [{status_text(bool(report['docs_exists']))}]",
            f"- agents_md: `{self._display_path(self._agents_md_path())}` [{status_text(bool(report['agents_md_exists']))}]",
            f"- readme_cn: `{self._display_path(self._readme_cn_path())}` [{status_text(bool(report['readme_cn_exists']))}]",
            f"- requirements: `{self._display_path(self._requirements_path())}` [{status_text(bool(report['requirements_exists']))}]",
            f"- default_projects_dir: `{self._display_path(default_projects_dir)}` [{status_text(default_projects_dir.is_dir())}]",
        ]

        core_missing = report["core_missing"]
        optional_missing = report["optional_missing"]
        assert isinstance(core_missing, list)
        assert isinstance(optional_missing, list)

        if core_missing:
            lines.append("- missing_core_dependencies: " + ", ".join(core_missing))
            lines.append(
                "- install_core_dependencies: `" + self._install_command() + "`"
            )
        else:
            lines.append("- missing_core_dependencies: none")

        if optional_missing:
            lines.append(
                "- missing_optional_dependencies: " + ", ".join(optional_missing)
            )
        else:
            lines.append("- missing_optional_dependencies: none")

        lines.append(
            "- next_step: Mention `ppt-master` in an agent chat and start from a source file or topic."
        )
        event.set_result(MessageEventResult().message("\n".join(lines)))

    @llm_tool("ppt_master_workspace")
    async def ppt_master_workspace(self) -> str:
        """Return the local PPT Master bundle details for the agent.

        Returns:
            Exact bundled paths, install command, and execution notes.
        """
        return self._workspace_summary()
