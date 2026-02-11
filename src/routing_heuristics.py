def nearest_neighbor_route(time_matrix, depot=0):
    unvisited = set(range(len(time_matrix)))
    unvisited.remove(depot)

    route = [depot]
    current = depot

    while unvisited:
        next_node = min(
            unvisited,
            key=lambda j: time_matrix.loc[current, j]
        )
        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    route.append(depot)
    return route


"""
    Constructs a single baseline route using the Nearest Neighbor heuristic.

    The resulting route visits all nodes once and ignores capacity constraints.
    It is intended to be used in a route-first, split-second VRP approach.
    """
