import itertools

def generate_variants(base):
    h,k,l = base
    indices = [h,k,l]
    variants = set()
    for perm in itertools.permutations(indices):
        for signs in itertools.product([1,-1], repeat=3):
            variants.add((perm[0]*signs[0], perm[1]*signs[1], perm[2]*signs[2]))
    return list(variants)

def det3(m):
    a1,a2,a3 = m
    return (a1[0]*(a2[1]*a3[2] - a2[2]*a3[1]) -
            a1[1]*(a2[0]*a3[2] - a2[2]*a3[0]) +
            a1[2]*(a2[0]*a3[1] - a2[1]*a3[0]))

v311 = generate_variants((2,0,0))
v331 = generate_variants((4,4,0))
v422 = generate_variants((5,3,1))

print(f"Сгенерировано: 311={len(v311)}, 331={len(v331)}, 422={len(v422)}")

results = []
total = 0
for a in v311:      # левая середина
    for b in v311:  # верхняя середина
        for c in v422:  # левый верхний угол
            total += 1
            # 1) Линейная зависимость (все три лежат в одной зоне)
            if det3([a, b, c]) != 0:
                continue
            # 2) Векторное сложение (угол = сумма двух середин)
            if (a[0]+b[0], a[1]+b[1], a[2]+b[2]) == c:
                results.append((a, b, c))

print(f"Всего троек 311+311=422: {total}")
print(f"Из них с det=0 и сложением: {len(results)}")

for i, (a,b,c) in enumerate(results[:20]):
    print(f"{i+1}. {a} + {b} = {c}")
