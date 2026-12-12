def fulminating_farmland(waypoint: list[str], program: str) -> int:
    count = 0

    for s in program: 
        if s in waypoint:
            count += waypoint.index(s)

    return count

        