def water_jug(jug1_cap, jug2_cap, target):
    jug1, jug2 = 0, 0
    path = [(jug1, jug2)]
    while (jug1 != target and jug2 != target):
        if jug1 == 0:
            jug1 = jug1_cap  # Fill jug1
    #     elif jug2 == jug2_cap:
    #         jug2 = 0  # Empty jug2
    #     else:
    #         transfer = min(jug1, jug2_cap - jug2)
    #         jug1 -= transfer  # Pour from jug1 to jug2
    #         jug2 += transfer
    #     path.append((jug1, jug2))
    # return path

        print(f"Current state: Jug1: {jug1}, Jug2: {jug2}")

        transfer = min(jug1, jug2_cap - jug2)
        jug1 -= transfer  # Pour from jug1 to jug2
        jug2 += transfer
        print(f"After pouring from Jug1 to Jug2: Jug1: {jug1}, Jug2: {jug2}")
        if jug1 == target or jug2 == target:
            break

        if jug2 == jug2_cap: 
            jug2 = 0  # Empty jug2
            print(f"After emptying Jug2: Jug1: {jug1}, Jug2: {jug2}")
        print("Goal reached!" )
        print(f"Final state: Jug1: {jug1}, Jug2: {jug2}")
#Example usage
water_jug(8, 3, 7)

