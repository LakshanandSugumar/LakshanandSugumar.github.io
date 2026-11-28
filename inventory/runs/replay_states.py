"""Replay a recorded robosuite / MimicGen demonstration from its saved simulator states and save a video.
Usage: python replay_states.py source/square.hdf5     (any file from huggingface.co/datasets/amandlek/mimicgen_datasets)
Install: pip install "mujoco==3.3.2" h5py huggingface_hub "imageio[ffmpeg]"
         git clone --depth 1 -b v1.4.1 https://github.com/ARISE-Initiative/robosuite rs141   (assets)
         (for MimicGen tasks such as coffee, also: git clone https://github.com/NVlabs/mimicgen and set MIMICGEN=path)
"""
import os, re, sys, h5py, imageio, mujoco, numpy as np
from huggingface_hub import hf_hub_download

name = sys.argv[1] if len(sys.argv) > 1 else "source/square.hdf5"
f = h5py.File(hf_hub_download("amandlek/mimicgen_datasets", name, repo_type="dataset"), "r")
# assets must match the robosuite version the demos were recorded with (1.4.1): git clone -b v1.4.1 https://github.com/ARISE-Initiative/robosuite rs141
roots = {"robosuite": os.path.abspath(os.path.join(os.environ.get("ROBOSUITE141", "rs141"), "robosuite")), "mimicgen": os.path.abspath(os.path.join(os.environ.get("MIMICGEN", "mimicgen"), "mimicgen"))}

def fix_paths(xml):  # the dataset stores absolute asset paths from the author's machine
    return re.sub(r'file="[^"]*?/(robosuite|mimicgen)/(models/assets/[^"]+)"',
                  lambda m: f'file="{roots[m.group(1)]}/{m.group(2)}"', xml)

for demo in sorted(f["data"].keys(), key=lambda k: int(k.split("_")[1])):
    d = f["data"][demo]
    if d["rewards"][-1] < 1:
        continue  # keep only demos that end in success
    model = mujoco.MjModel.from_xml_string(fix_paths(d.attrs["model_file"]))
    data, cam = mujoco.MjData(model), mujoco.Renderer(model, 480, 640)
    show = mujoco.MjvOption(); show.geomgroup[0] = 0; show.sitegroup[:] = 0
    view = mujoco.MjvCamera(); view.lookat[:], view.distance, view.azimuth, view.elevation = [0, 0, 0.95], 1.4, 150, -25
    frames = []
    for s in d["states"][::2]:
        data.time = s[0]; data.qpos[:] = s[1:1 + model.nq]; data.qvel[:] = s[1 + model.nq:1 + model.nq + model.nv]
        mujoco.mj_forward(model, data)
        cam.update_scene(data, camera=view, scene_option=show); frames.append(cam.render())
    out = os.path.basename(name).replace(".hdf5", ".mp4")
    imageio.mimwrite(out, frames + [frames[-1]] * 12, fps=20)
    print(f"{demo}: success reward at the last step, {len(d['states'])} steps. Saved {out}")
    break
