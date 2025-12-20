
#inputtxt='sample_input.txt'
inputtxt='input.txt'

def max_per_battery_bank(battery_bank):
    max_number=0
    for fi in range(len(battery_bank)):
        for li in range(fi+1, len(battery_bank)):
            number = int(battery_bank[fi]+battery_bank[li])
            if number > max_number:
                max_number = number
            #print(str(fi)+" "+str(li))
    return max_number

results=[]
for battery_bank in (x.strip() for x in open(inputtxt, "rt")):
    results.append(max_per_battery_bank(battery_bank))

print(sum(results))

