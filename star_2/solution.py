# ============================================================
# Advent of Code - Day 2, Part 1
# Previous solution (brute-force approach) — kept for reference
# ============================================================

# ------------------------------------------------------------
# First rough approach
# ------------------------------------------------------------
# from math import floor, log10
#
# product_ids_raw = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
# 1698522-1698528,446443-446449,38593856-38593862,565653-565659,
# 824824821-824824827,2121212118-2121212124"""
#
# product_ids = product_ids_raw.split(",")
#
# ranges_list = []
# mirrored_matches = []
#
# for entry in product_ids:
#     bounds = entry.split("-")
#     start = int(bounds[0].strip())
#     end = int(bounds[1].strip())
#
#     ranges_list.append((start, end))
#
#     for n in range(start, end + 1):
#         print(n)
#         if (floor(log10(n)) + 1) % 2 == 0:
#             print("even digit count")
#             ns = str(n)
#             half = len(ns) // 2
#             if ns[:half] == ns[half:]:
#                 mirrored_matches.append(n)
#
# print(mirrored_matches)


# ------------------------------------------------------------
# Final brute-force solution
# ------------------------------------------------------------
import textwrap

product_ids_raw = (
    "990244-1009337,5518069-5608946,34273134-34397466,3636295061-3636388848,"
    "8613701-8663602,573252-688417,472288-533253,960590-988421,7373678538-7373794411,"
    "178-266,63577667-63679502,70-132,487-1146,666631751-666711926,5896-10827,"
    "30288-52204,21847924-21889141,69684057-69706531,97142181-97271487,538561-555085,"
    "286637-467444,93452333-93519874,69247-119122,8955190262-8955353747,883317-948391,"
    "8282803943-8282844514,214125-236989,2518-4693,586540593-586645823,137643-211684,"
    "33-47,16210-28409,748488-837584,1381-2281,1-19"
)


ranges = product_ids_raw.split(",")

clean_ranges = []
results = []

for r in ranges:
    bounds = r.split("-")
    start = int(bounds[0].strip())
    end = int(bounds[1].strip())

    clean_ranges.append((start, end))
    found = False

    for num in range(start, end + 1):
        if found:
            continue

        s = str(num)
        length = len(s)

        factors = [f for f in range(1, length + 1) if length % f == 0]

        for f in factors:
            chunks = textwrap.wrap(s, f)

            if len(chunks) > 1:
                if chunks[0] != chunks[1]:
                    continue
                if len(set(chunks)) == 1:
                    results.append(num)
                    found == True
                    break

print(sum(results))
