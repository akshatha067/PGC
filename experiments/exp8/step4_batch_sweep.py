import torch

from lab_common import run_experiment, save_result

batch_sizes = [32, 64, 128, 256]

for batch_size in batch_sizes:
    for use_amp in [False, True]:
        mode = "AMP" if use_amp else "FP32"

        print(f"\nRunning {mode} with batch size {batch_size}")

        try:
            result = run_experiment(
                use_amp=use_amp,
                batch_size=batch_size
            )
            print(result)
            save_result(result)

        except torch.cuda.OutOfMemoryError:
            print(f"OOM: {mode}, batch size {batch_size}")
            torch.cuda.empty_cache()