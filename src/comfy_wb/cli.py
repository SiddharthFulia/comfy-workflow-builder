from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

from comfy_wb import WF
from comfy_wb.graph.dump import dump as dump_text
from comfy_wb.graph.node import Node
from comfy_wb.models_check import check as check_models


app = typer.Typer(
    help="Programmatically build ComfyUI workflow JSON graphs.",
    add_completion=False,
)
console = Console()


@app.command()
def build(
    builder: str = typer.Argument(..., help="Builder name: wan-i2v | wan-22 | hunyuan | ltx-video | flux-fill | ic-light"),
    image: str = typer.Option(..., "--image", "-i", help="Path to source image"),
    prompt: str = typer.Option("", "--prompt", "-p", help="Positive prompt"),
    out: Optional[Path] = typer.Option(None, "--out", "-o", help="Write JSON here; default stdout"),
    motion: float = typer.Option(0.5, help="Motion strength (video builders)"),
    frames: int = typer.Option(49, help="Number of frames (video builders)"),
    mask: Optional[str] = typer.Option(None, help="Mask filename (flux-fill only)"),
    save: Optional[str] = typer.Option(None, help="Optional output filename to append a save node"),
) -> None:
    """Build a workflow JSON and write to stdout or a file."""
    wf = WF().load_image(image)

    if builder == "wan-i2v":
        wf.wan_i2v(prompt=prompt, motion=motion, frames=frames)
        if save:
            wf.save_video(save)
    elif builder == "wan-22":
        wf.wan_22(prompt=prompt, motion=motion, frames=frames)
        if save:
            wf.save_video(save)
    elif builder == "hunyuan":
        wf.hunyuan(prompt=prompt, frames=frames)
        if save:
            wf.save_video(save)
    elif builder == "ltx-video":
        wf.ltx_video(prompt=prompt, frames=frames)
        if save:
            wf.save_video(save)
    elif builder == "flux-fill":
        if not mask:
            console.print("[red]flux-fill requires --mask[/red]")
            raise typer.Exit(2)
        wf.flux_fill(mask=mask, prompt=prompt)
        if save:
            wf.save_image(save)
    elif builder == "ic-light":
        wf.ic_light(prompt=prompt)
        if save:
            wf.save_image(save)
    else:
        console.print(f"[red]unknown builder: {builder}[/red]")
        raise typer.Exit(2)

    graph = wf.build()
    payload = json.dumps(graph, indent=2)

    if out:
        out.write_text(payload, encoding="utf-8")
        console.print(f"[green]wrote {out} ({len(graph)} nodes)[/green]")
    else:
        sys.stdout.write(payload)
        sys.stdout.write("\n")


@app.command()
def dump(workflow: Path = typer.Argument(..., help="Path to a workflow JSON file")) -> None:
    """Print a text tree of a workflow JSON."""
    data = json.loads(Path(workflow).read_text(encoding="utf-8"))
    nodes = [
        Node(id=nid, class_type=v.get("class_type", "?"), inputs=v.get("inputs", {}))
        for nid, v in data.items()
    ]
    console.print(dump_text(nodes))


@app.command()
def check(
    workflow: Path = typer.Argument(..., help="Path to a workflow JSON file"),
    models_dir: Path = typer.Option(..., "--models-dir", help="ComfyUI models/ directory"),
) -> None:
    """Verify that every model file referenced by the workflow is present."""
    data = json.loads(Path(workflow).read_text(encoding="utf-8"))
    missing = check_models(data, models_dir)
    if not missing:
        console.print("[green]All model files present.[/green]")
        return
    console.print("[red]Missing model files:[/red]")
    for nid, key, name in missing:
        console.print(f"  node {nid} input {key}: {name}")
    raise typer.Exit(1)


if __name__ == "__main__":
    app()
