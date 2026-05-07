import matplotlib.pyplot as plt


def plot_results(metrics):

    labels = ["DRAM", "CXL"]

    values = [
        metrics["DRAM Hits"],
        metrics["CXL Hits"]
    ]

    plt.figure(figsize=(6,5))

    plt.bar(labels, values)

    plt.title("TPP Memory Traffic")

    plt.ylabel("Access Count")

    plt.savefig("reports/memory_traffic.png")

    plt.close()