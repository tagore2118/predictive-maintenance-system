
import pandas as pd
from pathlib import Path

columns = (
    ["unit", "time_cycles"]
    + ["setting_1", "setting_2", "setting_3"]
    + [f"s{i}" for i in range(1, 22)]
)

for dataset in ["FD001", "FD002", "FD003", "FD004"]:

    input_file = Path(f"test_{dataset}.txt")
    output_file = Path(f"test_{dataset}_dashboard.csv")

    if not input_file.exists():
        print(f"File not found: {input_file}")
        continue

    df = pd.read_csv(
        input_file,
        sep=r"\s+",
        header=None,
        names=columns
    )

    df.to_csv(output_file, index=False)

    print(f"\n{dataset} converted successfully!")
    print("Shape:", df.shape)
    print("Saved:", output_file)
