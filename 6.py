def vacuum_cleaner():
    roomA, roomB = 1, 1   # 1 = Dirty, 0 = Clean
    position = 'A'

    while roomA == 1 or roomB == 1:
        if position == 'A':
            if roomA == 1:
                print("Cleaning Room A")
                roomA = 0
            else:
                print("Moving to Room B")
                position = 'B'
        else:
            if roomB == 1:
                print("Cleaning Room B")
                roomB = 0
            else:
                print("Moving to Room A")
                position = 'A'

    print("Both rooms are clean")

vacuum_cleaner()
