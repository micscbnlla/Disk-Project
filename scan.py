def scan_disk_scheduling(requests, head, direction, disk_size):
    requests.sort()

    left = []
    right = []
    seek_sequence = []
    total_seek = 0

    for req in requests:
        if req < head:
            left.append(req)
        else:
            right.append(req)

    if direction == "left":
        left.append(0)
    elif direction == "right":
        right.append(disk_size - 1)

    left.sort(reverse=True)
    right.sort()

    current = head

    if direction == "right":
        for req in right:
            seek_sequence.append(req)
            total_seek += abs(current - req)
            current = req

        for req in left:
            seek_sequence.append(req)
            total_seek += abs(current - req)
            current = req

    elif direction == "left":
        for req in left:
            seek_sequence.append(req)
            total_seek += abs(current - req)
            current = req

        for req in right:
            seek_sequence.append(req)
            total_seek += abs(current - req)
            current = req

    print("\nSeek Sequence:", [head] + seek_sequence)
    print("Total Seek Time:", total_seek)


requests = list(map(int, input("Enter disk requests (space-separated): ").split()))
head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size: "))
direction = input("Enter direction (left/right): ").lower()

scan_disk_scheduling(requests, head, direction, disk_size)