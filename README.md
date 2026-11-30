# PGC Lab

## Experiment 1

## Sequential Matrix Multiplication

### Description

This experiment implements sequential matrix multiplication using the C programming language. Two 4000 × 4000 matrices are initialized and multiplied using the standard three nested-loop approach.

The computation is performed sequentially using a single CPU execution flow. The execution time is measured to establish a baseline for performance comparison with parallel implementations.

### Objective

* To implement matrix multiplication using sequential execution.
* To measure the execution time of matrix multiplication.
* To establish a baseline execution time for comparison with parallel implementations.
* To verify the correctness of the matrix multiplication result.

### Environment

* Operating System: Ubuntu on WSL2
* Programming Language: C
* Compiler: GCC
* Matrix Size: 4000 × 4000

### Result

* Matrix Size: 4000 × 4000
* Execution Time: 244.120000 seconds
* Verification: C\[0]\[0] = 4000.00

The sequential execution time is used as the baseline for calculating the speedup of parallel implementations.

## OpenMP Matrix Multiplication

### Description

This experiment implements parallel matrix multiplication using OpenMP and the C programming language. Two 4000 × 4000 matrices are initialized and multiplied using multiple CPU threads on a shared-memory system.

OpenMP is used to distribute the outer loop iterations among multiple threads, allowing different parts of the matrix multiplication to execute concurrently. The experiment uses 8 OpenMP threads and measures the execution time of the parallel computation.

The performance of the OpenMP implementation is compared with the sequential implementation to determine the speedup achieved through parallel execution.

### Objective

* To implement matrix multiplication using OpenMP.
* To understand parallel execution using multiple CPU threads.
* To measure the execution time of the parallel implementation.
* To compare OpenMP performance with the sequential baseline.
* To calculate the speedup obtained through parallel execution.

### Environment

* Operating System: Ubuntu on WSL2
* Programming Language: C
* Compiler: GCC
* Parallel Programming Model: OpenMP
* Matrix Size: 4000 × 4000
* Number of Threads: 8

### Result

* Matrix Size: 4000 × 4000
* Number of Threads: 8
* Execution Time: 30.830434 seconds
* Verification: C\[0]\[0] = 4000.00
* Speedup: 7.92×

The OpenMP implementation achieves a significant reduction in execution time compared with the sequential baseline.



\---



\# Experiment 8: Mixed Precision Model Training



\## Description



This experiment implements Mixed Precision Model Training using PyTorch and Automatic Mixed Precision (AMP). The experiment compares standard FP32 training with mixed precision FP16 training using an NVIDIA GPU.



The CIFAR-10 dataset is used to train a Convolutional Neural Network (CNN). Training performance is evaluated using different batch sizes to study the effect of mixed precision on training time, GPU memory usage, and model accuracy.



\## Objective



\- To understand mixed precision training.

\- To implement FP32 model training.

\- To implement Automatic Mixed Precision (AMP).

\- To compare FP32 and AMP training performance.

\- To analyze training time and GPU memory usage for different batch sizes.



\## Environment



\- Operating System: Windows

\- Programming Language: Python 3.12

\- Deep Learning Framework: PyTorch

\- GPU: NVIDIA GeForce RTX 5060 Ti

\- CUDA-enabled PyTorch: 2.14.1+cu130

\- Dataset: CIFAR-10

\- Model: Convolutional Neural Network (CNN)

\- Epochs: 3

\- Batch Sizes: 32, 64, 128, 256



\## Results



| Batch Size | FP32 Time (s) | AMP Time (s) | FP32 Accuracy (%) | AMP Accuracy (%) |

|---|---:|---:|---:|---:|

| 32 | 5.02 | 6.02 | 71.97 | 71.81 |

| 64 | 5.39 | 3.89 | 73.50 | 71.89 |

| 128 | 5.80 | 3.68 | 64.89 | 65.35 |

| 256 | 6.07 | 3.66 | 66.92 | 66.31 |



\## Output Graphs



The following graphs were generated:



\- Training Time Comparison

\- GPU Memory Usage Comparison

\- Model Accuracy Comparison



\## Conclusion



Mixed Precision Training was successfully implemented using PyTorch AMP. The experiment demonstrated improved training speed for batch sizes 64, 128, and 256, along with reduced GPU memory usage in the measured runs. Model accuracy remained comparable between FP32 and AMP.



