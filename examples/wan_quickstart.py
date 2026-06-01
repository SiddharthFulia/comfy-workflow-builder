from comfy_wb import WF


def main() -> None:
    wf = (
        WF()
        .load_image("hero.jpg")
        .wan_i2v(prompt="cinematic dolly-in, golden hour", motion=0.6, frames=49)
        .save_video("wan_out.mp4", fps=24)
    )
    print(wf.to_json())
    print("\n--- dump ---", file=__import__("sys").stderr)
    print(wf.dump(), file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
