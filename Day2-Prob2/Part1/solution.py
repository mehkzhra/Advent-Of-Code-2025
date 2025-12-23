def sum_double_in_ranges(ranges_str: str) -> int:
    ranges = []
    for part in ranges_str.split(','):
        part = part.strip()
        if not part:
            continue
        a, b = part.split('-')
        lo, hi = int(a), int(b)
        ranges.append((lo, hi))

    if not ranges:
        return 0

    max_hi = max(r[1] for r in ranges)
    max_len = len(str(max_hi))

    total = 0
    for lo, hi in ranges:
        for n in range(1, max_len // 2 + 1):
            factor = 10**n + 1  # number = k*(10^n+1)

            # Solve lo ≤ k*factor ≤ hi
            k_min = (lo + factor - 1) // factor
            k_max = hi // factor

            # k must be exactly n digits
            k_min = max(k_min, 10**(n - 1))
            k_max = min(k_max, 10**n - 1)

            if k_min <= k_max:
                count = k_max - k_min + 1
                sum_k = (k_min + k_max) * count // 2
                total += factor * sum_k

    return total


# ---------------------------------------------
# 🔽 PUT YOUR INPUT HERE AS A SINGLE-LINE STRING
# ---------------------------------------------
ranges_input = """
52-75,71615244-71792700,89451761-89562523,594077-672686,31503-39016,733-976,1-20,400309-479672,458-635,836793365-836858811,3395595155-3395672258,290-391,5168-7482,4545413413-4545538932,65590172-65702074,25-42,221412-256187,873499-1078482,118-154,68597355-68768392,102907-146478,4251706-4487069,64895-87330,8664371543-8664413195,4091-5065,537300-565631,77-115,83892238-83982935,6631446-6694349,1112-1649,7725-9776,1453397-1493799,10240-12328,15873-20410,1925-2744,4362535948-4362554186,3078725-3256936,710512-853550,279817-346202,45515-60928,3240-3952
""".replace("\n", "").strip()
# Replace the text above with YOUR real input
# ---------------------------------------------

answer = sum_double_in_ranges(ranges_input)
print(answer)
