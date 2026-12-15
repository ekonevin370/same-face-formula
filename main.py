import os

ENTRY = """LOCK: Sef,41,Eritrean night-market chef: narrow face,high cheekbones,left brow scar,salt-pepper buzzcut,amber eyes,gap-toothed grin,indigo headscarf knot right. Never change age/ethnicity/hair/scar.
STYLE+LIGHT (verbatim): '35mm grain,teal-shadow/amber-highlight,soft window key camera-left 45°,f/2.8,shallow depth,matte skin,no beauty filter.'
TEMPLATE: [LOCK]+[STYLE+LIGHT]+'[ACTION] in [PLACE],wearing [OUTFIT:indigo+ochre only],[PROP],[MOOD],photoreal,head/shoulders 60% frame,eye-level.' Neg:no extra people,text,new tattoos/jewelry,plastic skin.
SEED: fix seed/--cref/--cw 80 (or IP-Adapter .8); reuse first approved frame as ref; vary only ACTION/PLACE/PROP.
SCENES: 1)flipping injera,steam,dawn stall 2)tasting broth,rainy alley,neon reflections 3)laughing,rooftop herb garden,golden hour.
CHECK: scar side? grey ratio? amber eyes? light left+soft? palette teal/amber/indigo/ochre only? Reject face widening,age shift,glossy skin,flipped shadows,color creep—reroll,never edit LOCK."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip() and "\n\n" not in ENTRY
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
