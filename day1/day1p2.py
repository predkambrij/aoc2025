
#inputtxt='example.txt'
inputtxt='input.txt'
rotations = [ r.strip() for r in open(inputtxt, "rt")]
#print(rotations)

zeros=0
location=50
for rotation in rotations:
    direction = rotation[0]
    amount = int(rotation[1:])
    #print(f"location:{location} {rotation}")
    if direction == "L":
        for step in range(location-1, location-amount-1, -1):
            actualstep = step % 100
            if actualstep == 0:
                zeros += 1
                #print(f"zero")
        amount *= -1 # make it negative
    else:
        for step in range(location+1, location+amount+1, 1):
            actualstep = step % 100
            if actualstep == 0:
                zeros += 1
                #print(f"zero")

    location += amount
    location %= 100
    #print(direction)
    #print(amount)
    #print(location)

print(zeros)

