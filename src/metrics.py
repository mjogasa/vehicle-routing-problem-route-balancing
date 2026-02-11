import pandas as pd


def route_time(route, time_matrix):
    return sum(
        time_matrix.loc[route[i], route[i+1]]
        for i in range(len(route) - 1)
    )


def route_demand(route, demand):
    return sum(demand[n] for n in route if n != 0)


def vehicle_stats(routes, time_matrix, demand):
    times = [route_time(r, time_matrix) for r in routes]
    loads = [sum(demand[n] for n in r if n != 0) for r in routes]

    df = pd.DataFrame({
        "vehicle_id": range(len(routes)),
        "route_time": times,
        "route_load": loads
    })

    df["cv_time"] = df["route_time"].std(ddof=0) / df["route_time"].mean()
    df["cv_load"] = df["route_load"].std(ddof=0) / df["route_load"].mean()

    return df


def build_routes_summary(routes, time_matrix, demand):
    return pd.DataFrame({
        "route_id": range(len(routes)),
        "sequence": routes,
        "num_clients": [len(r) - 2 for r in routes],
        "total_load": [route_demand(r, demand) for r in routes],
        "total_time": [route_time(r, time_matrix) for r in routes]
    })
