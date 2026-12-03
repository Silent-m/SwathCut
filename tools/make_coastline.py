"""
Convert a Natural Earth coastline GeoJSON into assets/coastline.npy for the
SwathCut preview map: N x 2 float32 (lon, lat), a NaN row between lines.

Get ne_50m_coastline.geojson (or ne_110m_...) from
https://github.com/nvkelso/natural-earth-vector/tree/master/geojson

    python tools/make_coastline.py ne_50m_coastline.geojson
"""
import json
import os
import sys

import numpy as np


def main(src):
    with open(src, encoding="utf-8") as fh:
        features = json.load(fh)["features"]
    gap = np.full((1, 2), np.nan, np.float32)
    parts = []
    for f in features:
        g = f["geometry"]
        lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        for line in lines:
            parts += [np.asarray(line, dtype=np.float32)[:, :2], gap]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "coastline.npy")
    np.save(out, np.concatenate(parts))
    print(f"{out}: {sum(len(p) for p in parts[::2])} points")


if __name__ == "__main__":
    main(sys.argv[1])
