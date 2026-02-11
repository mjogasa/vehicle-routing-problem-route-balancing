def route_demand(route, demand, depot=0):
    return sum(demand[n] for n in route if n != depot)

def split_route_by_capacity(route, demand, capacity, depot=0):
    routes = []
    current_route = [depot]
    current_load = 0

    for node in route[1:]:
        if node == depot:
            continue

        if current_load + demand[node] <= capacity:
            current_route.append(node)
            current_load += demand[node]
        else:
            current_route.append(depot)
            routes.append(current_route)

            current_route = [depot, node]
            current_load = demand[node]

    current_route.append(depot)
    routes.append(current_route)

    return routes
