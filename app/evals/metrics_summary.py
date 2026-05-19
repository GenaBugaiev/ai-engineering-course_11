import pandas as pd

df = pd.read_csv("app/evals/eval_results.csv")

latencies = df["latency_ms"]

p50 = round(latencies.quantile(0.5), 2)
p95 = round(latencies.quantile(0.95), 2)
avg = round(latencies.mean(), 2)

estimated_tokens_per_task = 1200
estimated_cost_per_task = 0.0003

print("=== Metrics Summary ===")
print()
print("Tasks:", len(df))
print("Success rate:", round(df["passed"].mean() * 100, 2), "%")
print()
print("Latency p50:", p50, "ms")
print("Latency p95:", p95, "ms")
print("Average latency:", avg, "ms")
print()
print("Estimated tokens/task:", estimated_tokens_per_task)
print("Estimated cost/task: $", estimated_cost_per_task)