"""@file conf.py
@brief Configure the English edition using the shared documentation settings.
"""

from pathlib import Path
import runpy

_shared = runpy.run_path(str(Path(__file__).resolve().parents[1] / "conf.py"))
globals().update({key: value for key, value in _shared.items() if not key.startswith("_")})

project = "ProShock 4 Product Manual"
html_title = project
language = "en"
exclude_patterns = ["_build", ".DS_Store"]
html_static_path = ["../_static"]
templates_path = ["../_templates"]
html_context = {"manual_language": "en"}
if html_baseurl:
    html_baseurl = html_baseurl.rstrip("/") + "/en/"
