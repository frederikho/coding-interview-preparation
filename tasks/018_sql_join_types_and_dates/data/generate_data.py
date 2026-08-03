#!/usr/bin/env python3
"""Generate the three tables for task 018 (RIGHT/FULL/CROSS JOIN, 3-table join,
date-bucketed conditional counting). Synthetic, seeded, small.
"""
import numpy as np
import pandas as pd

SEED = 42
OUT_DIR = "."


def main():
    rng = np.random.default_rng(SEED)

    # --- regions: 6 regions, but only 4 (ids 1-4) will ever have a client assigned.
    # Regions 5 and 6 exist in the table with zero clients — the whole point of the
    # RIGHT JOIN part (a) and part of the CROSS JOIN grid (c).
    regions = pd.DataFrame({
        "region_id": [1, 2, 3, 4, 5, 6],
        "region_name": ["Northeast", "Southeast", "Midwest", "West", "Southwest", "Pacific Northwest"],
    })

    # --- clients: 18 clients, spread across regions 1-4 only.
    n_clients = 18
    client_ids = np.arange(1, n_clients + 1)
    client_region = rng.choice([1, 2, 3, 4], size=n_clients, p=[0.3, 0.25, 0.25, 0.2])
    signup_dates = pd.Timestamp("2022-01-01") + pd.to_timedelta(
        rng.integers(0, 365, size=n_clients), unit="D"
    )
    clients = pd.DataFrame({
        "client_id": client_ids,
        "client_name": [f"Client {i}" for i in client_ids],
        "region_id": client_region,
        "signup_date": signup_dates.strftime("%Y-%m-%d"),
    })

    # --- projects: most reference a real client, three are orphaned (client_id
    # not present in `clients` at all — a data-quality issue for the FULL OUTER
    # JOIN part (b)). Client ids 16, 17, 18 are deliberately given zero projects
    # (the other side of that same FULL OUTER JOIN).
    project_client_pool = client_ids[client_ids <= 15]  # 16, 17, 18 get no projects
    n_real_projects = 27
    real_client_ids = rng.choice(project_client_pool, size=n_real_projects, replace=True)
    orphan_client_ids = [201, 202, 203]  # do not exist in clients.csv

    all_client_ids_for_projects = np.concatenate([real_client_ids, orphan_client_ids])
    n_projects = len(all_client_ids_for_projects)
    project_ids = np.arange(1, n_projects + 1)

    # spread start dates across all four quarters of 2023
    quarter_starts = [
        pd.Timestamp("2023-01-01"), pd.Timestamp("2023-04-01"),
        pd.Timestamp("2023-07-01"), pd.Timestamp("2023-10-01"),
    ]
    quarter_choice = rng.integers(0, 4, size=n_projects)
    day_offset = rng.integers(0, 88, size=n_projects)
    start_dates = pd.Series([quarter_starts[q] for q in quarter_choice]) + pd.to_timedelta(day_offset, unit="D")

    durations = rng.integers(15, 180, size=n_projects)  # days
    end_dates = start_dates + pd.to_timedelta(durations, unit="D")

    budgets = rng.integers(10_000, 160_000, size=n_projects)
    statuses = rng.choice(["active", "completed", "on_hold"], size=n_projects, p=[0.4, 0.5, 0.1])

    projects = pd.DataFrame({
        "project_id": project_ids,
        "client_id": all_client_ids_for_projects,
        "project_name": [f"Project {i}" for i in project_ids],
        "budget": budgets,
        "start_date": start_dates.dt.strftime("%Y-%m-%d"),
        "end_date": end_dates.dt.strftime("%Y-%m-%d"),
        "status": statuses,
    })

    regions.to_csv(f"{OUT_DIR}/regions.csv", index=False)
    clients.to_csv(f"{OUT_DIR}/clients.csv", index=False)
    projects.to_csv(f"{OUT_DIR}/projects.csv", index=False)

    print(f"regions: {len(regions)} rows, clients: {len(clients)} rows, projects: {len(projects)} rows")


if __name__ == "__main__":
    main()
