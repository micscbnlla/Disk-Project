def fscan(requests, head):
    queue1 = sorted(requests)

    total = 0
    current = head
    sequence = []

    for r in queue1:
        total += abs(current - r)
        sequence.append(r)
        current = r

    return sequence, total


print("=== F-SCAN ===")
req = list(map(int, input("Enter request queue: ").split()))
head = int(input("Enter head position: "))

seq, total = fscan(req, head)

print("\n--- Output ---")
print("Initial head position :", head)
print("Request queue         :", req)
print("Service order         :", " -> ".join(map(str, seq)))
print("Total seek distance   :", total)
print("Average seek          :", round(total/len(req), 2))
