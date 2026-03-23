bids = {}

while True:
    name = input("What is your name?\n")
    bid = float(input("What is your bid?\n"))
    bids[name] = float(bid)
    addanother = input("Would you like to add a bidder? (yes/no)\n")
    if addanother == "yes":
        print("\n" * 100) 
        continue
    else:
        print("\n" * 100) 
        break

highestbid = 0
highestbidder = ""
multiplewinner = False
for key in bids:
    if bids[key] > highestbid:
        highestbidder = key
        highestbid = bids[key]
        multiplewinner = False
    elif bids[key] == highestbid:
        highestbidder = highestbidder + ", " + key
        multiplewinner = True

if multiplewinner == False:
    print(f"{highestbidder} has won.\nBid: ${highestbid:.2f}")
if multiplewinner == True:
    print(f"{highestbidder} have tied.\nBid: ${highestbid:.2f}")