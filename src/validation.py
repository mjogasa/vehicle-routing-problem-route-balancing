def build_demand_dict(orders_df, depot_index=0):
    demand = {depot_index: 0}
    for _, row in orders_df.iterrows():
        demand[int(row["NODE_ID"])] = float(row["WEIGHT"])
    return demand

def validate_dimensions(time_matrix, orders_df):
    assert len(time_matrix) == len(orders_df) + 1, \
        "Time matrix size must be orders + depot"

def validate_demand(demand, time_matrix):
    assert len(demand) == len(time_matrix), \
        "Demand dictionary size mismatch"
