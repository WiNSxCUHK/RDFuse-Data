import os
import numpy as np
from PIL import Image

def get_timestamps(folder, ext):
    """Get sorted timestamps from a folder by file extension."""
    return sorted([
        int(f.split('.')[0]) for f in os.listdir(folder)
        if f.endswith(ext) and os.path.isfile(os.path.join(folder, f))
    ])

def find_nearest(ts_list, target):
    """Find the nearest timestamp in ts_list to target."""
    return min(ts_list, key=lambda x: abs(x - target))

# Get the absolute path to the script directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, '../data')

mono_left_folder = os.path.join(DATA_DIR, 'mono_left')
velodyne_left_folder = os.path.join(DATA_DIR, 'velodyne_left')
radar_folder = os.path.join(DATA_DIR, 'radar')

# Get timestamps for each sensor
mono_ts = get_timestamps(mono_left_folder, "png")
velo_ts = get_timestamps(velodyne_left_folder, "bin")
radar_ts = get_timestamps(radar_folder, "png")  # If radar is image; use "bin" if radar is pointcloud

if not mono_ts:
    print("No mono_left .png files found!")
if not velo_ts:
    print("No velodyne_left .bin files found!")
if not radar_ts:
    print("No radar .png files found!")

for t in mono_ts:
    # Find nearest velodyne and radar frame
    velo_t = find_nearest(velo_ts, t)
    radar_t = find_nearest(radar_ts, t)
    
    # Build file paths
    rgb_path = os.path.join(mono_left_folder, f"{t}.png")
    velo_path = os.path.join(velodyne_left_folder, f"{velo_t}.bin")  # Change to .png if you want depth image
    radar_path = os.path.join(radar_folder, f"{radar_t}.png")         # Or .bin if radar is binary
    
    # Read RGB image
    rgb = np.array(Image.open(rgb_path))
    
    # Read Velodyne point cloud (mock: just read bytes; real: use SDK or Open3D)
    with open(velo_path, "rb") as f:
        velo_data = f.read()
        # TODO: Use SDK to parse velo_data to point cloud
    
    # Read radar image (or binary)
    radar_img = np.array(Image.open(radar_path))
    # Or: with open(radar_path, "rb") as f: radar_data = f.read()
    
    # ----- Your fusion/processing code here -----
    # For example, spatial calibration, feature extraction, visualization, etc.
    # -------------------------------------------
    
    # Example: visualize
    print(f"Processed frame: RGB {t}, Velodyne {velo_t}, Radar {radar_t}")
    
    # For demo, only process one frame
    break