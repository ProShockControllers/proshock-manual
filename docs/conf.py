"""@file conf.py
@brief Build the standalone ProShock 4 product manual.
"""

import os

project = "ProShock 4 产品说明书"
author = "ProShock"
copyright = "2026, ProShock"
language = "zh_CN"
extensions = ["myst_parser", "sphinx_rtd_theme"]
source_suffix = {".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", ".DS_Store", "en/**"]
myst_heading_anchors = 3

html_theme = "sphinx_rtd_theme"
html_title = project
html_theme_options = {"navigation_depth": 3, "collapse_navigation": False}
html_static_path = ["_static"]
html_css_files = ["custom.css"]
templates_path = ["_templates"]
html_context = {"manual_language": "zh"}
html_show_sourcelink = False
html_copy_source = False
html_show_sphinx = False
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")
