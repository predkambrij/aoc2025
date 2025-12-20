

#inputtxt='sample_input.txt'
inputtxt='input.txt'
ranges = [ r.strip().split("-") for r in open(inputtxt, "rt").read().split(",")]


all_invalid = []
for start, end in ranges:
    invalid = []
    for n in range(int(start), int(end)+1):
        sn=str(n)
        dig_len=len(sn)
        if dig_len % 2 == 1:
            continue
        half=int(dig_len / 2)
        if sn[:half] == sn[half:]:
            invalid.append(n)
    #print(invalid)
    all_invalid += invalid
print("sum: "+str(sum(all_invalid)))

