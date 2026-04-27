def fcfs(requests, head):
    if not requests:
        return [], 0

    current = head
    total_seek = 0
    order = [head]

    print("\nStep-by-step movement:\n")

    for req in requests:
        distance = abs(current - req)
        total_seek += distance

        print(f"Move from {current} -> {req} (distance = {distance})")

        current = req
        order.append(current)

    return order, total_seek


print("=== FCFS Disk Scheduling ===")

try:
    requests = list(map(int, input("Enter request queue (space-separated): ").split()))
    head = int(input("Enter initial head position: "))

    order, total_seek = fcfs(requests, head)

    print("\n--- Result ---")
    print("Service Order:", " -> ".join(map(str, order)))
    print("Total Seek Distance:", total_seek)

    if len(requests) > 0:
        avg_seek = total_seek / len(requests)
        print("Average Seek Time:", round(avg_seek, 2))
    else:
        print("Average Seek Time: 0 (no requests entered)")

except ValueError:
    print("Invalid input! Please enter integers only.")