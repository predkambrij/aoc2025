
#inputtxt='example.txt'
inputtxt='input.txt'
rotations = [ r.strip() for r in open(inputtxt, "rt")]
#print(rotations)

zeros=0
location=50
for rotation in rotations:
    direction = rotation[0]
    amount = int(rotation[1:])
    if direction == "L":
        amount *= -1 # make it negative
    location += amount
    location %= 100
    #print(direction)
    #print(amount)
    #print(location)
    if location == 0:
        zeros += 1

print(zeros)

