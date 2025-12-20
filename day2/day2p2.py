
#inputtxt='sample_input.txt'
inputtxt='input.txt'
ranges = [ r.strip().split("-") for r in open(inputtxt, "rt").read().split(",")]

all_invalid = []
for start, end in ranges:
    invalid = []
    for n in range(int(start), int(end)+1):
        if n < 10:
            continue
        sn=str(n)
        dig_len=len(sn)
        for test_div in range(2,dig_len+1):
            if dig_len % test_div != 0:
                continue
            part_len=int(dig_len / test_div)
            chunk_steps=range(0,dig_len+1,part_len)
            chunks=[sn[s:e] for s,e in zip(chunk_steps,chunk_steps[1:])]
            all_equal=True
            for chunk in chunks[1:]:
                if chunk != chunks[0]:
                    all_equal=False
                    break
            if all_equal:
                invalid.append(n)
                #print(invalid)
    all_invalid += sorted(list(set(invalid)))
#print(all_invalid)
print("sum: "+str(sum(all_invalid)))

