"""
CWK_Wan2.2_Nodes — ComfyUI custom node package.

Nodes provided (all under CWK/wan22):
  - CWK Wan2.2 Prompt Composer
  - CWK Wan2.2 Pipeline Splitter
  - CWK Wan2.2 LoRA Applier
  - CWK Wan2.2 Loop Open
  - CWK Wan2.2 Loop Close
  - CWK Wan2.2 Image Prep
"""

import os
from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

# Register the web/ folder so ComfyUI serves our JS extensions.
# Without this line every custom-drawn node silently falls back to
# a plain default node because the browser never receives the JS.
WEB_DIRECTORY = os.path.join(os.path.dirname(__file__), "web")

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
