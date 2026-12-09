"""Write the Madam Moiselle-inspired DIY perfume recipe entry."""

import os

ENTRY = "Madam Moiselle-inspired 30ml drops: top orange10,mandarin8,bergamot8,orange blossom4;heart Turkish rose16,jasmine10,ylang-ylang6,mimosa4;base patchouli8,white musk10,vanilla6,vetiver4,tonka4,opoponax2. Add 24ml ethanol;macerate dark14d,shake/day. Patch-test;flammable,avoid eyes"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
