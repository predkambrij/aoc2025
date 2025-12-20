
# implemented this hint: https://www.reddit.com/r/adventofcode/comments/1pcwuu8/comment/ns0xjus/

#inputtxt='sample_input.txt'
inputtxt='input.txt'

def find_for_digit(battery_bank_value_index, last_found_index, num_found):
    max_digit=0
    max_index=None
    for digit in battery_bank_value_index[last_found_index:len(battery_bank_value_index)-12+num_found+1]:
        if digit[0] > max_digit:
            max_digit = digit[0]
            max_index=digit[1]
    return tuple([max_digit, max_index])

def max_per_battery_bank(battery_bank):
    battery_bank_value_index=[tuple([int(battery_bank[i]), i]) for i in range(len(battery_bank))]
    solution=[]

    last_found_index=-1
    num_found=0
    while num_found < 12:
        d=find_for_digit(battery_bank_value_index, last_found_index+1, num_found)
        num_found+=1
        last_found_index=d[1]
        solution.append(d[0])

    return int("".join(str(x) for x in solution))

results=[]
for battery_bank in (x.strip() for x in open(inputtxt, "rt")):
    results.append(max_per_battery_bank(battery_bank))
#print("\n".join(str(x) for x in results))
print(sum(results))

