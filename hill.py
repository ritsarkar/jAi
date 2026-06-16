def hill_climb():
    current = 0

    while True:
        neighbor = current + 1

        if neighbor > current:
            current = neighbor
        else:
            break

        if current == 10:
            break

    return current

print("Optimal State:", hill_climb())