def fulminating_farmland(waypoint: list[str], program: str) -> int:
    count = 0
    curr = 0

    n = len(waypoint)

    for s in program:
        target = waypoint.index(s)
        step = (target - curr) % n

        if step == 0:
            step = n
        count += step
        curr = target

    return count

        