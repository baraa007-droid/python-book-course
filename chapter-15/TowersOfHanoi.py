# Chapter 15.7 - Towers of Hanoi by recursion

def move_disks(n, from_tower, to_tower, aux_tower):
    if n == 1:  # stopping condition
        print("Move disk", n, "from", from_tower, "to", to_tower)
    else:
        move_disks(n - 1, from_tower, aux_tower, to_tower)
        print("Move disk", n, "from", from_tower, "to", to_tower)
        move_disks(n - 1, aux_tower, to_tower, from_tower)


def main():
    n = 3
    print("The moves are:")
    move_disks(n, "A", "B", "C")
    print("Total moves:", 2 ** n - 1)


if __name__ == "__main__":
    main()
