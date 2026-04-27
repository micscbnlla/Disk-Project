def clook(requests, head):
    requests = sorted(requests)
    sequence = []
    total = 0
    current = head

    right = [r for r in requests if r >= head]
    left = [r for r in requests if r < head]

    for r in right:
        total += abs(current - r)
        sequence.append(r)
        current = r

    if left:
        total += abs(current - left[0])
        current = left[0]

    for r in left:
        total += abs(current - r)
        sequence.append(r)
        current = r

    return sequence, total


print("=== C-LOOK Disk Scheduling ===")
req = list(map(int, input("Enter request queue: ").split()))
head = int(input("Enter head position: "))

seq, total = clook(req, head)

print("\n--- Output ---")
print("Initial head position :", head)
print("Request queue         :", req)
print("Service order         :", " -> ".join(map(str, seq)))
print("Total seek distance   :", total)
print("Average seek          :", round(total/len(req), 2))
