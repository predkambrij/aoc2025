
#inputtxt='sample_input.txt'
inputtxt='input.txt'


def max_per_battery_bank(battery_bank):
    max_joltage=0
    for fi in range(len(battery_bank)):
        for mi in range(fi+1, len(battery_bank)):
            for li in range(mi+1, len(battery_bank)):
                filtered_bank=int("".join(battery_bank[i] for i in range(len(battery_bank)) if not i in set([fi, mi, li])))
                if filtered_bank > max_joltage:
                    max_joltage = filtered_bank
    return max_joltage

results=[]
for battery_bank in (x.strip() for x in open(inputtxt, "rt")):
    print(battery_bank[:10])
    results.append(max_per_battery_bank(battery_bank))

print(sum(results))

