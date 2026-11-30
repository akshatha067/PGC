
import csv
import matplotlib.pyplot as plt

# Read experiment results
results = {}

with open("results.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        key = (row["mode"], int(row["batch_size"]))
        results[key] = row  # Keep the latest result for each combination

data = list(results.values())
data.sort(key=lambda x: (int(x["batch_size"]), x["mode"]))

print("\n========== FINAL COMPARISON TABLE ==========\n")
print(f"{'Mode':<8} {'Batch':<8} {'Time(s)':<10} {'Accuracy':<12} {'Memory(MB)':<12}")

for r in data:
    print(
        f"{r['mode']:<8} "
        f"{r['batch_size']:<8} "
        f"{float(r['avg_epoch_s']):<10.2f} "
        f"{float(r['final_acc']):<12.2f} "
        f"{float(r['peak_mem_mb']):<12}"
    )

# Prepare graph data
batch_sizes = sorted(set(int(r["batch_size"]) for r in data))

for metric, ylabel, title, filename in [
    ("avg_epoch_s", "Average Epoch Time (seconds)", "Training Time: FP32 vs AMP", "training_time.png"),
    ("peak_mem_mb", "GPU Memory Usage (MB)", "GPU Memory: FP32 vs AMP", "gpu_memory.png"),
    ("final_acc", "Accuracy (%)", "Accuracy: FP32 vs AMP", "accuracy.png")
]:
    fp32 = [
        float(next(r[metric] for r in data
                   if r["mode"] == "FP32" and int(r["batch_size"]) == b))
        for b in batch_sizes
    ]

    amp = [
        float(next(r[metric] for r in data
                   if r["mode"] == "AMP" and int(r["batch_size"]) == b))
        for b in batch_sizes
    ]

    x = range(len(batch_sizes))
    width = 0.35

    plt.figure(figsize=(8, 5))
    plt.bar([i - width/2 for i in x], fp32, width, label="FP32")
    plt.bar([i + width/2 for i in x], amp, width, label="AMP")

    plt.xlabel("Batch Size")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.xticks(list(x), batch_sizes)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

print("\nAll graphs generated successfully!")
print("Files: training_time.png, gpu_memory.png, accuracy.png")
