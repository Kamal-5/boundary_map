import os
import urllib.request

base_url = "https://hiring.bhume.in"
villages = {
    "34855_vadnerbhairav_chandavad_nashik": [
        "input.geojson",
        "imagery.tif",
        "boundaries.tif",
        "example_truths.geojson"
    ],
    "12429_malatavadi_chandgad_kolhapur": [
        "input.geojson",
        "imagery.tif",
        "boundaries.tif",
        "example_truths.geojson"
    ]
}

os.makedirs("data", exist_ok=True)

for village, files in villages.items():
    v_dir = os.path.join("data", village)
    os.makedirs(v_dir, exist_ok=True)
    print(f"Downloading files for {village}...")
    for file in files:
        url = f"{base_url}/data/{village}/{file}"
        dest = os.path.join(v_dir, file)
        print(f"  Downloading {url} -> {dest}")
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response:
                with open(dest, 'wb') as out_file:
                    out_file.write(response.read())
            print(f"    Saved {file} ({os.path.getsize(dest):,} bytes)")
        except Exception as e:
            print(f"    Failed to download {file}: {e}")
print("All downloads finished!")
