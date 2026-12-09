import json
from twc18_local2 import image, image_deep, gm, gpow, PI, U7
T = json.load(open("twc18_local2_table.json")); fixed = 0
for key in list(T):
    if len(T[key]) == 4: continue
    v, uu = key.split("|"); u = tuple(map(int, uu.split(","))); D = gm(gpow(PI, int(v)), u)
    im, nr = image_deep(D, image(D)); print(key, "roots found:", nr, "witnessed:", len(im), [im[c] for c in im if im[c][0] == "deep"])
    if len(im) == 4: T[key] = sorted(map(list, im)); fixed += 1
print("fixed", fixed); json.dump(T, open("twc18_local2_table.json", "w"))
print("all 256 certified:", all(len(v) == 4 for v in T.values()))
