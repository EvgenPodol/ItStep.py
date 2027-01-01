from pathlib import Path

from imports import pillow

out_dir = Path(__file__).resolve().parent / "images"
out_dir.mkdir(parents=True, exist_ok=True)

pillow.create_snowflake(str(out_dir / "snowflake_1.png"), style="fern")
pillow.create_snowflake(str(out_dir / "snowflake_2.png"), style="classic")
pillow.create_snowflake(str(out_dir / "snowflake_3.png"), style="diamond")
