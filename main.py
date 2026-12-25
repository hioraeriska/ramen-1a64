BROTH = "Char 1 onion+60g ginger, simmer with 600g chicken backs in 1.2L water 2h, salt to 1%"
NOODLES = "cook 120g straight noodles 75s"
TOPPING = "top shoyu egg and yuzu zest grated tableside so the citrus hits first."


def assemble():
    return f"{BROTH}; {NOODLES}, {TOPPING}"


def validate(text):
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    assert text.endswith(".")
    for token in ("600g", "75s", "1%", "yuzu"):
        assert token in text
    return text


OUTPUT = "/output/entry.txt"


def write_output(path=OUTPUT):
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(assemble()))


if __name__ == "__main__":
    write_output()
