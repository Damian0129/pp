for bull in range(0, 10 + 1):
    for cow in range(0, 20 + 1):
        for calves in range(0, 100 + 1):
            if bull*10 + cow*5 + calves*0.5 == 100 and bull + cow + calves == 100:
                print(f"Bull = {bull} cow = {cow} calves = {calves}")
                