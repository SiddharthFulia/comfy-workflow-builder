from comfy_wb import WF


def main() -> None:
    wf = (
        WF()
        .load_image("room.png")
        .flux_fill(mask="sofa_mask.png", prompt="add a tan leather sofa, soft daylight")
        .save_image("flux_fill_out")
    )
    print(wf.to_json())


if __name__ == "__main__":
    main()
