
def t():
    n=0
    for d1 in range(0, 100):
        for d2 in range(d1+1, 100):
            for d3 in range(d2+1, 100):
                for d4 in range(d3+1, 100):
                    for d5 in range(d4+1, 100):
                        for d6 in range(d5+1, 100):
                            for d7 in range(d6+1, 100):
                                for d8 in range(d7+1, 100):
                                    for d9 in range(d8+1, 100):
                                        for d10 in range(d9+1, 100):
                                            for d11 in range(d10+1, 100):
                                                for d12 in range(d11+1, 100):
                                                    n+=1
    return n

print(t())

# 100+
# 100*99+
# 100*99*98+
# ...
# 100*99*98*97*96*95*94*93*92*91*90*89

# >>> ((100*99*98*97*96*95*94*93*92*91*90*89)/10**9)*30/3600
# 4192944701281.5923 (hours)

# >>> ((100**4)/10**9)*30
# 3.0 (seconds)
# 
# >>> ((100**5)/10**9)*30
# 300.0 (seconds)
