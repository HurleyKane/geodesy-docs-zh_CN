# Configuration file for the Sphinx documentation builder.

import os
import sys

# -- Path setup --------------------------------------------------------------
# 将 geodesy 包根目录加入路径，保证本地与 Read the Docs 构建都可导入。
PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)


# -- Project information -----------------------------------------------------
project = "geodesy"
copyright = "2026, geodesy contributors"
author = "chenmingkai"
release = os.environ.get("GEODESY_VERSION", "0.0.4")


# -- General configuration ---------------------------------------------------
extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "sphinx_design",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

templates_path = ["_templates"]
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]

# 通过 Mock 降低文档构建时对重型科学计算依赖的硬要求。
autodoc_mock_imports = [
    "cv2",
    "dill",
    "geopandas",
    "h5netcdf",
    "matplotlib",
    "numpy",
    "numba",
    "obspy",
    "pandas",
    "pwlf",
    "pygmt",
    "pyproj",
    "rioxarray",
    "sklearn",
    "scipy",
    "sympy",
    "tqdm",
    "utm",
    "xarray",
]

autosummary_generate = False
autosummary_imported_members = False
autodoc_typehints = "description"
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "inherited-members": True,
}


# -- MyST (Markdown) settings ------------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "fieldlist",
    "substitution",
    "dollarmath",
    "amsmath",
    "attrs_inline",
]


# -- Napoleon settings -------------------------------------------------------
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
napoleon_use_param = True
napoleon_use_rtype = True


# -- Options for HTML output -------------------------------------------------
html_logo = "_static/images/geodesy-logo3.png"
html_theme = "pydata_sphinx_theme"
# html_theme = "pydata_rtd_theme"
html_title = "geodesy 0.0.5dev documentation"
html_context = {
    "default_mode": "light",
    "github_user": "HurleyKane",
    "github_repo": "geodesy",
    "github_version": "main",
    "doc_path": "docs",
}
html_theme_options = {
    "collapse_navigation": True,
    "navigation_depth": 3,
    "show_toc_level": 2,
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/HurleyKane/geodesy",
            "icon": "fab fa-github-square",
        },
    ],
    "use_edit_page_button": True,
    "navbar_start": ["navbar-logo"],
    "footer_end": ["last-updated"], 
    "primary_sidebar_end": ["sidebar"], # 添加侧边栏消息
}
html_static_path = ["_static"]
html_css_files = [
    "css/custom.css",
]
html_last_updated_fmt = ""


# -- Internationalization ----------------------------------------------------
language = "en"
numfig = True
