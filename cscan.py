def cscan(requests, head, disk_size):
    requests = sorted(requests)

    sequence = []
    total_seek = 0
    current = head

    right = [r for r in requests if r >= head]
    left = [r for r in requests if r < head]

    for r in right:
        total_seek += abs(current - r)
        sequence.append(r)
        current = r

    if current != disk_size - 1:
        total_seek += abs(current - (disk_size - 1))
        current = disk_size - 1

    total_seek += abs(current - 0)
    current = 0

    for r in left:
        total_seek += abs(current - r)
        sequence.append(r)
        current = r

    return sequence, total_seek

print("=== C-SCAN Disk Scheduling ===")

req_input = input("Enter request queue (space separated): ")
requests = list(map(int, req_input.split()))

head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size (e.g. 200): "))

sequence, total = cscan(requests, head, disk_size)

print("\n--- Output ---")
print("Initial head position :", head)
print("Request queue         :", requests)
print("Service order         :", " -> ".join(map(str, sequence)))
print("Total seek distance   :", total)
print("Average seek          :", round(total / len(requests), 2))
