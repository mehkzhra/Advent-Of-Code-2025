# Part Two — sum of IDs that are some digit-block repeated >= 2 times.
# Paste your single-line comma-separated ranges into the ranges_input string.

from bisect import bisect_right

def parse_ranges(s):
    parts = [p.strip() for p in s.replace("\n","").split(',') if p.strip()]
    intervals = []
    for p in parts:
        a,b = p.split('-')
        intervals.append((int(a), int(b)))
    # merge intervals for faster membership checking
    intervals.sort()
    merged = []
    for lo,hi in intervals:
        if not merged or lo > merged[-1][1] + 1:
            merged.append([lo,hi])
        else:
            merged[-1][1] = max(merged[-1][1], hi)
    return [(a,b) for a,b in merged]

def in_any_interval(x, intervals):
    # intervals is sorted non-overlapping list of (lo,hi)
    # use binary search by lo
    i = bisect_right(intervals, (x, 10**30)) - 1
    if i >= 0 and intervals[i][0] <= x <= intervals[i][1]:
        return True
    return False

def sum_repeated_in_ranges_embedded_input(ranges_input: str) -> int:
    intervals = parse_ranges(ranges_input)
    if not intervals:
        return 0
    max_hi = intervals[-1][1]  # intervals merged and sorted
    max_len = len(str(max_hi))
    max_n = max_len // 2  # block length n must allow at least 2 repeats

    seen = set()
    total = 0

    # Generate numbers by choosing block length n and block k (n-digit, no leading zeros),
    # then repeat k 2,3,... times until length or value exceeds max limits.
    for n in range(1, max_n + 1):
        pow10n = 10 ** n
        k_start = 10 ** (n - 1)
        k_end = 10 ** n  # exclusive
        # iterate k; for n large this can be many (e.g. n=6 -> 900000),
        # but max_n is limited by max_len//2 so it is practical for typical inputs.
        for k in range(k_start, k_end):
            num = k
            # first repeat will be m=1 (just k), but we need repeats >=2,
            # so build the repeated number iteratively and start checking at m=2
            while True:
                # append another k at the right: newnum = num * pow10n + k
                num = num * pow10n + k
                if num > max_hi:
                    break
                # check length (stop if length exceeds max_len)
                if len(str(num)) > max_len:
                    break
                if num not in seen and in_any_interval(num, intervals):
                    seen.add(num)
                    total += num
                # continue to next repeat (m increases)
    return total

# -----------------------
# Example from problem — should print 4174379265
# -----------------------
example_input = (
"11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
"1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
"824824821-824824827,2121212118-2121212124"
)
print("Example:", sum_repeated_in_ranges_embedded_input(example_input))

# -----------------------
# Replace ranges_input below with your actual single-line puzzle input
# -----------------------
ranges_input = """
52-75,71615244-71792700,89451761-89562523,594077-672686,31503-39016,733-976,1-20,400309-479672,458-635,836793365-836858811,3395595155-3395672258,290-391,5168-7482,4545413413-4545538932,65590172-65702074,25-42,221412-256187,873499-1078482,118-154,68597355-68768392,102907-146478,4251706-4487069,64895-87330,8664371543-8664413195,4091-5065,537300-565631,77-115,83892238-83982935,6631446-6694349,1112-1649,7725-9776,1453397-1493799,10240-12328,15873-20410,1925-2744,4362535948-4362554186,3078725-3256936,710512-853550,279817-346202,45515-60928,3240-3952
""".replace("\n","").strip()

# If you've pasted your input above, uncomment to run:
print("Answer:", sum_repeated_in_ranges_embedded_input(ranges_input))
