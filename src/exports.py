def export_tables(client_stats, vehicle_stats, routes_df):
    client_stats.to_csv("client_stats.csv", index=False)
    vehicle_stats.to_csv("vehicle_stats.csv", index=False)
    routes_df.to_csv("routes_detail.csv", index=False)
