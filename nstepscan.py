def n_step_scan(requests, head, n):
    chunks = [requests[i:i+n] for i in range(0, len(requests), n)]

    total = 0
    current = head
    sequence = []

    for chunk in chunks:
        chunk = sorted(chunk)
        for r in chunk:
            total += abs(current - r)
            sequence.append(r)
            current = r

    return sequence, total


print("=== N-STEP SCAN ===")
req = list(map(int, input("Enter request queue: ").split()))
head = int(input("Enter head position: "))
n = int(input("Enter N (chunk size): "))

seq, total = n_step_scan(req, head, n)

print("\n--- Output ---")
print("Initial head position :", head)
print("Request queue         :", req)
print("Service order         :", " -> ".join(map(str, seq)))
print("Total seek distance   :", total)
print("Average seek          :", round(total/len(req), 2))
