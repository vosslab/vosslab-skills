"""Build an Open WebUI skill bundle and import it with an account API key."""

from __future__ import annotations

# Standard Library
import http.client
import io
import json
import os
import pathlib
import urllib.parse
import uuid
import zipfile

# local repo modules
import index_lib.skill_discovery


BUNDLE_NAME = "vosslab-skills.zip"
IMPORT_ROUTE = "/api/v1/skills/import"


#============================================
def build_bundle(repo_root: pathlib.Path, skill_paths: list[pathlib.Path]) -> bytes:
	"""Archive the tracked working-tree contents of each published skill."""
	skill_dirs = {path.parent.relative_to(repo_root) for path in skill_paths}
	repo_location = repo_root.resolve()
	files = index_lib.skill_discovery.tracked_skill_paths(repo_root)
	archive = io.BytesIO()
	with zipfile.ZipFile(archive, "w") as bundle:
		for source in sorted(files):
			relative_path = source.relative_to(repo_root)
			skill_dir = pathlib.Path(*relative_path.parts[:3])
			if skill_dir not in skill_dirs:
				continue
			if source.is_symlink() or source.resolve() != repo_location / relative_path:
				raise ValueError(f"Open WebUI import does not support links: {relative_path}")
			if source.is_file():
				archive_path = pathlib.PurePosixPath(*relative_path.parts[2:])
				entry = zipfile.ZipInfo(archive_path.as_posix())
				bundle.writestr(entry, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
	return archive.getvalue()


#============================================
def parse_server_url(value: str) -> urllib.parse.SplitResult:
	"""Validate the configured Open WebUI URL before sending credentials."""
	url = urllib.parse.urlsplit(value)
	if (
		url.scheme not in {"http", "https"}
		or not url.hostname
		or url.username is not None
		or url.query
		or url.fragment
	):
		raise ValueError("OPEN_WEBUI_URL must be the HTTP(S) base URL of the Open WebUI server")
	# Accessing port validates the spelling and range.
	if url.port == 0:
		raise ValueError("OPEN_WEBUI_URL must use a nonzero port")
	return url


#============================================
def configured_destination() -> tuple[urllib.parse.SplitResult, str] | None:
	"""Read the optional destination for a direct import."""
	value = os.environ.get("OPEN_WEBUI_URL", "").strip()
	api_key = os.environ.get("OPEN_WEBUI_API_KEY", "").strip()
	if not value and not api_key:
		return None
	if not value or not api_key:
		raise ValueError("Set both OPEN_WEBUI_URL and OPEN_WEBUI_API_KEY for a direct import")
	if any(not 33 <= ord(character) <= 126 for character in api_key):
		raise ValueError("OPEN_WEBUI_API_KEY must be an API key without whitespace")
	return parse_server_url(value), api_key


#============================================
def post_bundle(
	url: urllib.parse.SplitResult,
	api_key: str,
	bundle: bytes,
	decisions: list[dict[str, str]] | None = None,
) -> list[dict]:
	"""Send the import archive to Open WebUI's preview or import endpoint."""
	boundary = uuid.uuid4().hex
	body = [
		(
			f'--{boundary}\r\nContent-Disposition: form-data; name="files"; filename="{BUNDLE_NAME}"\r\n'
			"Content-Type: application/zip\r\n\r\n"
		).encode(),
		bundle,
		b"\r\n",
	]
	route = url.path.rstrip("/") + IMPORT_ROUTE
	if decisions is None:
		route += "/preview"
	else:
		body.extend([
			f'--{boundary}\r\nContent-Disposition: form-data; name="decisions"\r\n\r\n'.encode(),
			json.dumps(decisions).encode(),
			b"\r\n",
		])
	body.append(f"--{boundary}--\r\n".encode())
	headers = {
		"Authorization": f"Bearer {api_key}",
		"Content-Type": f"multipart/form-data; boundary={boundary}",
	}
	connection_class = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
	connection = connection_class(url.hostname, url.port, timeout=60)
	try:
		connection.request("POST", route, body=b"".join(body), headers=headers)
		response = connection.getresponse()
		if response.status != 200:
			raise ValueError(f"Open WebUI returned HTTP {response.status} for {route}")
		rows = json.load(response)
	except (OSError, http.client.HTTPException) as error:
		raise ValueError(f"Could not contact Open WebUI at {url.netloc}: {error}") from error
	finally:
		connection.close()
	if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
		raise ValueError(f"Open WebUI returned an unexpected response for {route}")
	return rows


#============================================
def import_bundle(
	url: urllib.parse.SplitResult, api_key: str, bundle: bytes
) -> tuple[int, int, list[str]]:
	"""Create private skills and leave existing names and IDs for browser review."""
	preview = post_bundle(url, api_key, bundle)
	if not preview or any("id_taken" not in skill or "name_taken" not in skill for skill in preview):
		raise ValueError("Open WebUI returned an unexpected skill import preview")
	decisions = [
		{"action": "skip" if skill["id_taken"] or skill["name_taken"] else "create"} for skill in preview
	]
	if all(choice["action"] == "skip" for choice in decisions):
		return 0, len(decisions), []
	result = post_bundle(url, api_key, bundle, decisions)
	if len(result) != len(decisions) or any(
		skill.get("status") not in {"saved", "skipped", "error"} for skill in result
	):
		raise ValueError("Open WebUI returned an unexpected skill import result")
	saved = sum(skill["status"] == "saved" for skill in result)
	skipped = sum(skill["status"] == "skipped" for skill in result)
	errors = [f"{skill.get('id')}: {skill.get('error')}" for skill in result if skill["status"] == "error"]
	return saved, skipped, errors
