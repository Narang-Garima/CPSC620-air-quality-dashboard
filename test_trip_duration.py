import pandas as pd
from analysis import compute_trip_duration


def test_compute_trip_duration_basic():
    df = pd.DataFrame({
        "start_time": ["2023-01-01 08:00"],
        "end_time": ["2023-01-01 08:25"]
    })

    result = compute_trip_duration(df)

    assert "trip_duration" in result.columns
    assert result["trip_duration"].iloc[0] == 25