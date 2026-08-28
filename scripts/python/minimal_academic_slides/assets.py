from __future__ import annotations

from pathlib import Path

from PIL import Image

from .models import AssetsManifest, DeckPlan, FigureAsset, ScientificIntegrity
from .paths import relative_posix, resolve_workspace_path, sha256_file


def prepare_assets(
    deck: DeckPlan, manifest: AssetsManifest, root: Path, build_dir: Path
) -> tuple[DeckPlan, AssetsManifest]:
    assets_by_id = {asset.asset_id: asset for asset in manifest.assets}
    derived: list[FigureAsset] = []
    resolved_deck = deck.model_copy(deep=True)
    prepared_dir = build_dir / "prepared"
    prepared_dir.mkdir(parents=True, exist_ok=True)

    for slide in resolved_deck.slides:
        for panel_index, panel in enumerate(slide.panels, start=1):
            asset = assets_by_id.get(panel.asset_id)
            if asset is None:
                raise ValueError(f"unknown asset_id {panel.asset_id} on slide {slide.slide_id}")
            if panel.crop is None:
                continue
            if asset.kind not in {"page-render", "embedded-image"}:
                raise ValueError(
                    f"{slide.slide_id}: only images extracted from the paper may be cropped; "
                    f"received {asset.kind}"
                )
            source_path = resolve_workspace_path(root, asset.path)
            with Image.open(source_path) as image:
                width, height = image.size
                crop = panel.crop
                box = (
                    round(crop.x * width),
                    round(crop.y * height),
                    round((crop.x + crop.w) * width),
                    round((crop.y + crop.h) * height),
                )
                cropped = image.crop(box)
                derived_id = f"{asset.asset_id}-{slide.slide_id}-p{panel_index}"
                prepared_path = prepared_dir / f"{derived_id}.png"
                cropped.save(prepared_path, format="PNG")
                derived_asset = FigureAsset(
                    asset_id=derived_id,
                    source_id=asset.source_id,
                    path=relative_posix(root, prepared_path),
                    sha256=sha256_file(prepared_path),
                    kind="paper-figure-crop",
                    width_px=cropped.width,
                    height_px=cropped.height,
                    source_locator=asset.source_locator.model_copy(
                        update={
                            "bbox": (
                                crop.x,
                                crop.y,
                                crop.x + crop.w,
                                crop.y + crop.h,
                            ),
                            "figure": crop.figure_ref,
                        }
                    ),
                    operations=[
                        *asset.operations,
                        f"figure-ref:{crop.figure_ref}",
                        f"crop-normalized:{crop.x:.5f},{crop.y:.5f},{crop.w:.5f},{crop.h:.5f}",
                    ],
                    license=asset.license,
                    scientific_integrity=ScientificIntegrity(
                        axes_kept="axes" in crop.preserves or None,
                        legend_kept="legend" in crop.preserves or None,
                        scale_bar_kept="scale-bar" in crop.preserves or None,
                        reviewed=True,
                    ),
                )
                derived.append(derived_asset)
                panel.asset_id = derived_id
                panel.crop = None

    base_assets = [asset for asset in manifest.assets if asset.kind != "paper-figure-crop"]
    return resolved_deck, manifest.model_copy(update={"assets": [*base_assets, *derived]})
