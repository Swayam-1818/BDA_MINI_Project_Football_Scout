import sys

current_club = None
total_count = 0

for line in sys.stdin:

    line = line.rstrip("\n")

    try:
        club, count = line.split("\t", 1)
        count = int(count)

    except ValueError:
        continue

    if current_club == club:
        total_count += count

    else:
        if current_club is not None:
            print(f"{current_club}\t{total_count}")

        current_club = club
        total_count = count

if current_club is not None:
    print(f"{current_club}\t{total_count}")