import os
import math
import ezdxf
from ezdxf.enums import TextEntityAlignment


def create_column_detail_dxf(output_dxf: str, output_png: str):
    os.makedirs(os.path.dirname(output_dxf), exist_ok=True)

    # Buat dokumen DXF versi R2010 (kompatibel luas dengan AutoCAD/LibreCAD)
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()

    # 1. Setup Layer sesuai SOP Drafter CAD
    layers = {
        "S-CONC": {"color": 7, "lineweight": 35},      # Putih/Hitam, 0.35mm
        "S-REBAR": {"color": 1, "lineweight": 50},     # Merah, 0.50mm
        "ANNO-DIM": {"color": 3, "lineweight": 18},    # Hijau, 0.18mm
        "ANNO-TEXT": {"color": 2, "lineweight": 18},   # Kuning, 0.18mm
        "TITLE-BLOCK": {"color": 7, "lineweight": 25}, # Putih/Hitam, 0.25mm
    }
    for name, props in layers.items():
        if name not in doc.layers:
            doc.layers.add(name, color=props["color"], lineweight=props["lineweight"])

    # Parameter desain dari Engineer Sipil (satuan mm)
    b = 300.0
    h = 300.0
    cover = 40.0       # SNI 2847:2019 Pasal 20.6.1.3.1
    ds = 10.0          # Sengkang D10 (SNI 2847:2019 Pasal 25.7.2)
    db = 16.0          # Tulangan utama D16 (8-D16)

    # Pusat penampang di (0, 0) -> dari -150 ke +150
    x0, y0 = -b / 2, -h / 2
    x1, y1 = b / 2, h / 2

    # 2. Gambar Beton Kolom (S-CONC)
    msp.add_lwpolyline(
        [(x0, y0), (x1, y0), (x1, y1), (x0, y1)],
        close=True,
        dxfattribs={"layer": "S-CONC"},
    )

    # 3. Gambar Sengkang / Stirrup (S-REBAR)
    sx0, sy0 = x0 + cover, y0 + cover
    sx1, sy1 = x1 - cover, y1 - cover
    r_stirrup = ds / 2.0

    # Garis luar dan dalam sengkang
    msp.add_lwpolyline(
        [(sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)],
        close=True,
        dxfattribs={"layer": "S-REBAR"},
    )
    msp.add_lwpolyline(
        [(sx0 + ds, sy0 + ds), (sx1 - ds, sy0 + ds), (sx1 - ds, sy1 - ds), (sx0 + ds, sy1 - ds)],
        close=True,
        dxfattribs={"layer": "S-REBAR"},
    )

    # Kait gempa 135 derajat di sudut kanan atas (perpanjangan 75 mm sesuai SNI 2847:2019 Tabel 25.3.2)
    hook_len = 50.0  # representasi grafis proporsional di sudut
    hx, hy = sx1 - ds - db / 2, sy1 - ds - db / 2
    msp.add_line(
        (sx1 - ds, sy1 - ds),
        (sx1 - ds - hook_len * math.cos(math.radians(45)), sy1 - ds - hook_len * math.sin(math.radians(45))),
        dxfattribs={"layer": "S-REBAR"},
    )
    msp.add_line(
        (sx1 - ds - 6, sy1 - ds),
        (sx1 - ds - 6 - hook_len * math.cos(math.radians(45)), sy1 - ds - hook_len * math.sin(math.radians(45))),
        dxfattribs={"layer": "S-REBAR"},
    )

    # 4. Gambar 8 Tulangan Utama D16 (S-REBAR)
    rebar_offset = cover + ds + db / 2.0
    rx0, ry0 = x0 + rebar_offset, y0 + rebar_offset
    rx1, ry1 = x1 - rebar_offset, y1 - rebar_offset
    rebar_positions = [
        (rx0, ry0), (0.0, ry0), (rx1, ry0),
        (rx0, 0.0),             (rx1, 0.0),
        (rx0, ry1), (0.0, ry1), (rx1, ry1),
    ]
    for rx, ry in rebar_positions:
        msp.add_circle((rx, ry), radius=db / 2.0, dxfattribs={"layer": "S-REBAR"})
        hatch = msp.add_hatch(color=1, dxfattribs={"layer": "S-REBAR"})
        edge_path = hatch.paths.add_edge_path()
        edge_path.add_arc(center=(rx, ry), radius=db / 2.0, start_angle=0, end_angle=360)

    # Sengkang pengikat silang (crossties) untuk tulangan tengah
    msp.add_line((-db / 2, ry0 - db / 2), (-db / 2, ry1 + db / 2), dxfattribs={"layer": "S-REBAR", "linetype": "DASHED"})
    msp.add_line((rx0 - db / 2, 0.0), (rx1 + db / 2, 0.0), dxfattribs={"layer": "S-REBAR", "linetype": "DASHED"})

    # 5. Dimensi (ANNO-DIM)
    dim_style = doc.dimstyles.get("Standard")
    dim_style.dxf.dimtxt = 12
    dim_style.dxf.dimasz = 8
    dim_style.dxf.dimexo = 5
    dim_style.dxf.dimexe = 5
    dim_style.dxf.dimdec = 0

    dim_bottom = msp.add_linear_dim(
        base=(0, y0 - 45),
        p1=(x0, y0),
        p2=(x1, y0),
        dimstyle="Standard",
        dxfattribs={"layer": "ANNO-DIM"},
    )
    dim_bottom.render()

    dim_left = msp.add_linear_dim(
        base=(x0 - 45, 0),
        p1=(x0, y0),
        p2=(x0, y1),
        angle=90,
        dimstyle="Standard",
        dxfattribs={"layer": "ANNO-DIM"},
    )
    dim_left.render()

    # 6. Callout & Label Detail (ANNO-TEXT)
    # Callout Tulangan Utama
    msp.add_lwpolyline([(rx1, ry1), (x1 + 35, y1 - 20), (x1 + 95, y1 - 20)], dxfattribs={"layer": "ANNO-DIM"})
    msp.add_text(
        "8-D16 (Ast = 1608 mm2, rho = 1.79%)",
        height=10,
        dxfattribs={"layer": "ANNO-TEXT"},
    ).set_placement((x1 + 100, y1 - 24), align=TextEntityAlignment.LEFT)

    # Callout Sengkang
    msp.add_lwpolyline([(sx1, 40), (x1 + 35, 40), (x1 + 95, 40)], dxfattribs={"layer": "ANNO-DIM"})
    msp.add_text(
        "SENGKANG D10-100 (Tumpuan) / D10-150 (Lapangan)",
        height=10,
        dxfattribs={"layer": "ANNO-TEXT"},
    ).set_placement((x1 + 100, 36), align=TextEntityAlignment.LEFT)

    # Callout Selimut Beton
    msp.add_lwpolyline([(x1 - 20, y0 + 20), (x1 + 35, y0 + 20), (x1 + 95, y0 + 20)], dxfattribs={"layer": "ANNO-DIM"})
    msp.add_text(
        "SELIMUT BETON = 40 mm",
        height=10,
        dxfattribs={"layer": "ANNO-TEXT"},
    ).set_placement((x1 + 100, y0 + 16), align=TextEntityAlignment.LEFT)

    # Judul Detail
    msp.add_text(
        "DETAIL KOLOM STRUKTUR K1 (300 x 300 mm)",
        height=16,
        dxfattribs={"layer": "ANNO-TEXT"},
    ).set_placement((0, y0 - 95), align=TextEntityAlignment.CENTER)
    msp.add_text(
        "SKALA 1 : 10",
        height=11,
        dxfattribs={"layer": "ANNO-TEXT"},
    ).set_placement((0, y0 - 118), align=TextEntityAlignment.CENTER)

    # 7. Kop Gambar / Bingkai & General Notes dengan Sitasi SNI (TITLE-BLOCK & ANNO-TEXT)
    frame_x0, frame_y0 = -260, -460
    frame_x1, frame_y1 = 640, 230
    msp.add_lwpolyline(
        [(frame_x0, frame_y0), (frame_x1, frame_y0), (frame_x1, frame_y1), (frame_x0, frame_y1)],
        close=True,
        dxfattribs={"layer": "TITLE-BLOCK"},
    )
    # Garis pemisah General Notes (di bawah judul detail & skala)
    msp.add_line((frame_x0, -290), (frame_x1, -290), dxfattribs={"layer": "TITLE-BLOCK"})

    notes = [
        "CATATAN UMUM & STANDAR ACUAN (GENERAL NOTES):",
        "1. Mutu Beton Struktural f'c = 25 MPa (>= 21 MPa)          [SNI 2847:2019, Tabel 19.2.1.1]",
        "2. Mutu Baja Tulangan Ulir fy = 420 MPa (BJTS 420B)",
        "3. Selimut Beton Kolom = 40 mm (tidak kena tanah/cuaca)    [SNI 2847:2019, Pasal 20.6.1.3.1]",
        "4. Rasio Tulangan Longitudinal rho = 1.79% (1% <= rho <= 8%) [SNI 2847:2019, Pasal 10.6.1.1]",
        "5. Sengkang min. D10, spasi <= 16*db (256 mm)              [SNI 2847:2019, Pasal 25.7.2]",
        "6. Kait Gempa 135 deg, perpanjangan ujung min. 75 mm       [SNI 2847:2019, Tabel 25.3.2]",
    ]
    ny = -315
    for idx, line in enumerate(notes):
        h_txt = 11 if idx == 0 else 9.5
        msp.add_text(line, height=h_txt, dxfattribs={"layer": "ANNO-TEXT"}).set_placement(
            (frame_x0 + 20, ny), align=TextEntityAlignment.LEFT
        )
        ny -= 20

    doc.saveas(output_dxf)

    # 8. Render Preview PNG dari DXF
    import matplotlib.pyplot as plt
    from ezdxf.addons.drawing import RenderContext, Frontend
    from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

    fig = plt.figure(figsize=(11, 8), dpi=180)
    ax = fig.add_axes([0, 0, 1, 1])
    ctx = RenderContext(doc)
    out = MatplotlibBackend(ax)
    Frontend(ctx, out).draw_layout(msp, finalize=True)
    ax.set_aspect("equal")
    fig.savefig(output_png, dpi=180, facecolor="#141414")
    plt.close(fig)


if __name__ == "__main__":
    create_column_detail_dxf(
        "/home/antigravity/output/detail_kolom_k1.dxf",
        "/home/antigravity/output/detail_kolom_k1_preview.png",
    )
    print("Sukses generate DXF dan PNG preview!")
