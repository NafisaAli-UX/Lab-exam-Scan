
n = int(input("Enter number of requests: "))
req = list(map(int, input("Enter requests: ").split()))
head = int(input("Enter head position: "))

req.sort()

left = [r for r in req if r < head]
right = [r for r in req if r >= head]

seq = []
total = 0
pos = head

for r in right:
    total += abs(pos - r)
    seq.append(r)
    pos = r

for r in reversed(left):
    total += abs(pos - r)
    seq.append(r)
    pos = r

print("\nSeek Sequence:", seq)
print("Total Seek Operations:", total)
