"""Guide a user through selecting and applying a skills installation."""

from __future__ import annotations

# Standard Library
import pathlib

# local repo modules
import install_lib.install_target_data
import install_lib.installer
import install_lib.openwebui


#============================================
def prompt_default(label: str, default: str) -> str:
	"""Prompt for text and use the displayed default for an empty answer."""
	answer = input(f"{label} [{default}]: ").strip()
	value = answer if answer else default
	return value


#============================================
def prompt_yes_no(label: str) -> bool:
	"""Prompt until the user gives an explicit yes or no answer."""
	while True:
		answer = input(f"{label} [y/N]: ").strip().lower()
		if answer in {"y", "yes"}:
			return True
		if answer in {"", "n", "no"}:
			return False
		print("Please answer y or n.")


#============================================
def parse_platform_selection(answer: str, targets: dict) -> list[str]:
	"""Return unique comma-separated platform identifiers in user order."""
	# ASVS 2.2.1: allow only identifiers from the loaded target declarations.
	platforms = []
	for value in answer.split(","):
		platform = value.strip().lower()
		if platform and platform not in platforms:
			platforms.append(platform)
	if not platforms:
		raise ValueError("Select at least one platform")
	unknown = [platform for platform in platforms if platform not in targets]
	if unknown:
		raise ValueError(f"Unknown platform selection: {', '.join(unknown)}")
	return platforms


#============================================
def interview_platforms(
	targets: dict[str, install_lib.install_target_data.InstallTarget],
	home_root: pathlib.Path,
) -> list[str]:
	"""Offer existing skill destinations as the default platform selection."""
	print("\nAvailable platforms:")
	primary = []
	detected = []
	for target_id, target in targets.items():
		skills_path = target.destinations["skills"]
		agents_path = target.destinations.get("agents", "none")
		if target.adapter == install_lib.install_target_data.OPEN_WEBUI_ADAPTER:
			print(f"  {target_id}: {target.support_tier}")
			print(f"    skill import archive -> {skills_path / install_lib.openwebui.BUNDLE_NAME}")
			continue
		# ASVS 5.3.2: detect directories only at validated destinations beneath the home root.
		try:
			skills_root = install_lib.install_target_data.resolve_target_destination(
				home_root, target, "skills"
			)
			has_skills_directory = skills_root.is_dir()
		except (OSError, RuntimeError, ValueError):
			has_skills_directory = False
		if has_skills_directory:
			detected.append(target_id)
		detection = " (found)" if has_skills_directory else ""
		print(f"  {target_id}: {target.support_tier}")
		print(f"    skills -> {skills_path}{detection}; agents -> {agents_path}")
		if target.support_tier == "primary":
			primary.append(target_id)
	default = ",".join(detected or primary)
	while True:
		answer = prompt_default("Platforms, comma separated", default)
		try:
			platforms = parse_platform_selection(answer, targets)
		except ValueError as error:
			print(error)
			continue
		return platforms


#============================================
def print_plan_summary(plan: dict) -> None:
	"""Print selected destinations and item counts before installation."""
	print("\nInstallation summary")
	print(f"  Installation root: {plan['home_root']}")
	for target_plan in plan["plans"]:
		target = target_plan["target"]
		if target.adapter == install_lib.install_target_data.OPEN_WEBUI_ADAPTER:
			print(f"  {target.target_id} ({target.support_tier})")
			print(f"    Skill import archive: {target_plan['items'][0].destination}")
			continue
		skill_count = sum(item.kind == "skills" for item in target_plan["items"])
		agent_link_count = sum(
			item.kind == "agents" and item.source is not None for item in target_plan["items"]
		)
		generated_agent_count = sum(
			item.kind == "agents" and item.source is None for item in target_plan["items"]
		)
		print(f"  {target.target_id} ({target.support_tier})")
		print(f"    Skills: {target.destinations['skills']} ({skill_count} links)")
		# skills_only targets declare no agents destination.
		if "agents" not in target.destinations:
			print("    Agents: none")
			continue
		print(
			f"    Agents: {target.destinations['agents']} "
			f"({agent_link_count} links, {generated_agent_count} generated files)"
		)


#============================================
def print_completion(plan: dict, result: dict) -> None:
	"""Print a concise completion summary."""
	change_count = len(result["changes"])
	print(f"\nInstallation complete: {change_count} changes.")
	for target_plan in plan["plans"]:
		print(f"  {target_plan['target'].target_id}")


#============================================
def run(repo_root: pathlib.Path) -> int:
	"""Conduct the installation interview and apply the confirmed plan."""
	print("Vosslab Skills installer")
	print("This interview installs or updates skills and generated agents.")
	# ASVS 5.3.2: use the trusted OS home instead of accepting a filesystem path.
	home_root = pathlib.Path.home()
	targets = install_lib.install_target_data.load_targets(repo_root / "install_targets")
	platforms = interview_platforms(targets, home_root)
	plan = install_lib.installer.build_plan(repo_root, home_root, platforms)
	archive = next((
		target_plan["items"][0].destination for target_plan in plan["plans"]
		if target_plan["target"].adapter == install_lib.install_target_data.OPEN_WEBUI_ADAPTER
	), None)
	webui = install_lib.openwebui.configured_destination() if archive is not None else None
	print_plan_summary(plan)
	if webui is not None:
		print(f"    Open WebUI account import: {webui[0].geturl()}")
	if not prompt_yes_no("Apply this installation"):
		print("No changes made.")
		return 0
	result = install_lib.installer.apply_plan(plan)
	print_completion(plan, result)
	if archive is not None:
		print(f"\nOpen WebUI import archive: {archive}")
		if webui is None:
			print("In Open WebUI, open Workspace > Skills and import this ZIP.")
		else:
			saved, skipped, errors = install_lib.openwebui.import_bundle(*webui, archive.read_bytes())
			print(f"Open WebUI: {saved} imported, {skipped} existing, {len(errors)} failed.")
			for error in errors:
				print(f"  {error}")
			return 2 if errors else 0
	return 0
