import pandas as pd

def compute_node_mean_times(time_matrix):
    mean_out = time_matrix.apply(
        lambda row: row.drop(row.name).mean(),
        axis=1
    )
    mean_in = time_matrix.apply(
        lambda col: col.drop(col.name).mean(),
        axis=0
    )

    df = pd.DataFrame({
        "node_id": time_matrix.index,
        "mean_out_time": mean_out,
        "mean_in_time": mean_in
    })

    df["mean_total_time"] = df.mean(axis=1)
    return df

def label_nodes(node_stats, depot_index=0):
    node_stats["node_type"] = "client"
    node_stats.loc[depot_index, "node_type"] = "depot"
    return node_stats
