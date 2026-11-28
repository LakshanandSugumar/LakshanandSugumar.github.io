#!/bin/sh
# ManiSkill renders with Vulkan; on macOS it needs the MoltenVK ICD (official Khronos release in ~/sim-inventory/deps).
export VK_ICD_FILENAMES="$HOME/sim-inventory/deps/moltenvk/MoltenVK/MoltenVK/dynamic/dylib/macOS/MoltenVK_icd.json"
exec "$HOME/sim-inventory/venv-maniskill/bin/python" "$(dirname "$0")/run.py"
