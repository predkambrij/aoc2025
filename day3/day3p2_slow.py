
#inputtxt='sample_input.txt'
inputtxt='input.txt'

def max_per_battery_bank(battery_bank):
    max_number=0
    for d1 in range(0, len(battery_bank)):
        for d2 in range(d1+1, len(battery_bank)):
            for d3 in range(d2+1, len(battery_bank)):
                for d4 in range(d3+1, len(battery_bank)):
                    for d5 in range(d4+1, len(battery_bank)):
                        for d6 in range(d5+1, len(battery_bank)):
                            for d7 in range(d6+1, len(battery_bank)):
                                for d8 in range(d7+1, len(battery_bank)):
                                    for d9 in range(d8+1, len(battery_bank)):
                                        for d10 in range(d9+1, len(battery_bank)):
                                            for d11 in range(d10+1, len(battery_bank)):
                                                for d12 in range(d11+1, len(battery_bank)):
                                                    number = int(
                                                        battery_bank[d1]
                                                        +battery_bank[d2]
                                                        +battery_bank[d3]
                                                        +battery_bank[d4]
                                                        +battery_bank[d5]
                                                        +battery_bank[d6]
                                                        +battery_bank[d7]
                                                        +battery_bank[d8]
                                                        +battery_bank[d9]
                                                        +battery_bank[d10]
                                                        +battery_bank[d11]
                                                        +battery_bank[d12]
                                                        )
                                                    if number > max_number:
                                                        max_number = number
    print(max_number)
    return max_number

results=[]
for battery_bank in (x.strip() for x in open(inputtxt, "rt")):
    results.append(max_per_battery_bank(battery_bank))

print(sum(results))

