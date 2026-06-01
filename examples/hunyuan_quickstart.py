from comfy_wb import WF


def main() -> None:
    wf = (
        WF()
        .load_image("frame.png")
        .hunyuan(prompt="floating glowing particles, slow drift", frames=49)
        .save_video("hunyuan_out.mp4")
    )
    print(wf.to_json())


if __name__ == "__main__":
    main()
