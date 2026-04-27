def lifo(requests, head):
    sequence = requests[::-1]

    total = 0
    current = head

    for r in sequence:
        total += abs(current - r)
        current = r

    return sequence, total


print("=== LIFO Disk Scheduling ===")
req = list(map(int, input("Enter request queue: ").split()))
head = int(input("Enter head position: "))

seq, total = lifo(req, head)

print("\n--- Output ---")
print("Initial head position :", head)
print("Request queue         :", req)
print("Service order         :", " -> ".join(map(str, seq)))
print("Total seek distance   :", total)
print("Average seek          :", round(total/len(req), 2))
