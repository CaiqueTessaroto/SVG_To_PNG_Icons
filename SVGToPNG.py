
from pathlib import Path
from resvg_py import svg_to_bytes

svg_path = Path("favicon.svg")
svg = svg_path.read_text(encoding="utf-8")

for size in [16, 32, 48, 128]:
    png = svg_to_bytes(
        svg_string=svg,
        width=size,
        height=size
    )

    Path(f"icon{size}.png").write_bytes(png)

print("Ícones PNG gerados com sucesso!")
