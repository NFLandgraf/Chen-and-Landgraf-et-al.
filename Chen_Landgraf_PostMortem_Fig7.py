#%%
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.ops import unary_union
import os, sys, subprocess, platform
from fpdf import FPDF

# axon density calculation with a polygon in CA1 (everything in um2)
geojson_file = r"data"
pixel_size_um = 0.0618
threshold_um = 5.0

gdf = gpd.read_file(geojson_file)
lines = gdf[gdf.geometry.type == "LineString"].copy()
polygons = gdf[gdf.geometry.type == "Polygon"].copy()

# Polygon "CA1 Area" erkennen
region_poly = None
if len(polygons) > 0:
    name_col = None
    for c in polygons.columns:
        if "name" in c.lower() or "class" in c.lower() or "label" in c.lower():
            name_col = c
            break
    if name_col:
        region_candidates = polygons[polygons[name_col].astype(str).str.lower().str.contains("ca1 area")]
        if not region_candidates.empty:
            region_poly = unary_union(region_candidates.geometry)
            print("✅ Polygon 'CA1 Area' gefunden.")
        else:
            print("⚠️ Kein Polygon mit 'CA1 Area' gefunden – benutze alle Linien.")
    else:
        print("⚠️ Keine Namensspalte gefunden – benutze alle Linien.")

# Nur Axone innerhalb der CA1 Area behalten
if region_poly is not None:
    lines = lines[lines.geometry.intersects(region_poly)]


lines["length_px"] = lines.geometry.length
lines["length_um"] = lines["length_px"] * pixel_size_um

if region_poly is not None:
    minx, miny, maxx, maxy = region_poly.bounds
else:
    minx, miny, maxx, maxy = lines.total_bounds

width_px = maxx - minx
height_px = maxy - miny
width_um = width_px * pixel_size_um
height_um = height_px * pixel_size_um
area_px2 = width_px * height_px
area_um2 = width_um * height_um

def stats(df):
    n = len(df)
    total_px = df["length_px"].sum()
    mean_px = df["length_px"].mean() if n > 0 else 0
    total_um = df["length_um"].sum()
    mean_um = df["length_um"].mean() if n > 0 else 0
    return n, total_px, mean_px, total_um, mean_um

num_all, tot_px_all, mean_px_all, tot_um_all, mean_um_all = stats(lines)
num_thr, tot_px_thr, mean_px_thr, tot_um_thr, mean_um_thr = stats(lines[lines["length_um"] >= threshold_um])

axons_per_um2 = num_all / area_um2
length_per_um2 = tot_um_all / area_um2
axons_per_um2_thr = num_thr / area_um2
length_per_um2_thr = tot_um_thr / area_um2


fig, ax = plt.subplots(figsize=(width_um / 200, height_um / 200), dpi=300)

# all axons
for geom in lines.geometry:
    x, y = geom.xy
    ax.plot([xi * pixel_size_um for xi in x], [yi * pixel_size_um for yi in y], color="lightgray", linewidth=0.4)

# long axons
for geom in lines[lines["length_um"] >= threshold_um].geometry:
    x, y = geom.xy
    ax.plot([xi * pixel_size_um for xi in x], [yi * pixel_size_um for yi in y], color="red", linewidth=0.6)

# Polygon-Umrandung
if region_poly is not None:
    polys = [region_poly] if region_poly.geom_type == "Polygon" else list(region_poly.geoms)
    for poly in polys:
        x, y = poly.exterior.xy
        ax.plot([xi * pixel_size_um for xi in x], [yi * pixel_size_um for yi in y], color="blue", linewidth=1.0, linestyle="--")

ax.set_xlim(minx * pixel_size_um, maxx * pixel_size_um)
ax.set_ylim(miny * pixel_size_um, maxy * pixel_size_um)
ax.set_aspect("equal")
ax.set_xlabel("x [µm]")
ax.set_ylabel("y [µm]")
ax.tick_params(labelsize=8)
plt.tight_layout(pad=0.5)
plt.savefig("axon_plot_temp.png", dpi=300, bbox_inches="tight")
plt.close()
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", 'B', 13)
pdf.cell(0, 7, "Axon-Auswertung (innerhalb 'CA1 Area')", ln=True, align='C')
pdf.ln(4)
pdf.set_font("Arial", '', 9)
pdf.cell(0, 5, f"Datei: {os.path.basename(geojson_file)}", ln=True)
pdf.cell(0, 5, f"Bildfläche: {area_um2:.2f} µm² ({area_px2:.0f} px²)", ln=True)
pdf.ln(2)
pdf.set_font("Arial", 'B', 9)
pdf.cell(0, 5, "Alle Axone:", ln=True)
pdf.set_font("Arial", '', 8)
pdf.cell(0, 5, f"Anzahl: {num_all}", ln=True)
pdf.cell(0, 5, f"Durchschnittslänge: {mean_px_all:.2f} px / {mean_um_all:.2f} µm", ln=True)
pdf.cell(0, 5, f"Gesamtlänge: {tot_px_all:.2f} px / {tot_um_all:.2f} µm", ln=True)
pdf.cell(0, 5, f"Axone pro Fläche: {axons_per_um2:.8f} µm²", ln=True)
pdf.cell(0, 5, f"Länge pro Fläche: {length_per_um2:.8f} µm / µm²", ln=True)
pdf.ln(2)
pdf.set_font("Arial", 'B', 9)
pdf.cell(0, 5, f"Axone >= {threshold_um} µm:", ln=True)
pdf.set_font("Arial", '', 8)
pdf.cell(0, 5, f"Anzahl: {num_thr}", ln=True)
pdf.cell(0, 5, f"Durchschnittslänge: {mean_px_thr:.2f} px / {mean_um_thr:.2f} µm", ln=True)
pdf.cell(0, 5, f"Gesamtlänge: {tot_px_thr:.2f} px / {tot_um_thr:.2f} µm", ln=True)
pdf.cell(0, 5, f"Axone pro Fläche: {axons_per_um2_thr:.8f} µm²", ln=True)
pdf.cell(0, 5, f"Länge pro Fläche: {length_per_um2_thr:.8f} µm / µm²", ln=True)
pdf.ln(4)

# Plot hinzufügen
pdf.image("axon_plot_temp.png", x=15, w=180)
pdf.output("axon_auswertung.pdf")
