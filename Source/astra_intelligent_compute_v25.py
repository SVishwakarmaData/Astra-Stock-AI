
import os
import platform
import json
import psutil
import pandas as pd
import torch


class AstraIntelligentComputeV25:

    def __init__(self, project_dir):

        self.project_dir = project_dir

        self.config_path = os.path.join(
            project_dir,
            "Configuration",
            "astra_intelligent_compute_v25_config.json"
        )

        self.benchmark_path = os.path.join(
            project_dir,
            "Benchmarks_and_History",
            "astra_compute_benchmarks.csv"
        )

        with open(self.config_path, "r") as file:
            self.config = json.load(file)

        if os.path.exists(self.benchmark_path):
            self.benchmarks = pd.read_csv(self.benchmark_path)
        else:
            self.benchmarks = pd.DataFrame()

    def classify_workload(self, matrix_size):

        categories = self.config["workload_categories"]

        if matrix_size <= categories["SMALL"]["max_matrix_size"]:
            return "SMALL"

        if matrix_size <= categories["MEDIUM"]["max_matrix_size"]:
            return "MEDIUM"

        if matrix_size <= categories["LARGE"]["max_matrix_size"]:
            return "LARGE"

        return "EXTREME"

    def estimate_memory(self, matrix_size):

        settings = self.config["memory_safety"]

        estimated = (
            settings["matrix_memory_multiplier"]
            * matrix_size
            * matrix_size
            * settings["data_type_bytes"]
            * settings["additional_safety_multiplier"]
            / (1024 ** 3)
        )

        return estimated

    def assess_transfer_overhead(self, category):

        risk = self.config["workload_categories"][
            category
        ]["transfer_risk"]

        explanations = {
            "HIGH": "GPU transfer overhead may outweigh computation benefit.",
            "MODERATE": "GPU benefit depends on workload and transfer cost.",
            "LOWER RELATIVE OVERHEAD": "GPU may be worth evaluating if available.",
            "RESOURCE DEPENDENT": "Check memory capacity and transfer requirements."
        }

        return risk, explanations[risk]

    def estimate_execution_time(
        self,
        workload,
        matrix_size,
        resource
    ):

        if self.benchmarks.empty:
            return None, "UNAVAILABLE"

        required_columns = [
            "workload",
            "matrix_size",
            "verification",
            "cpu_seconds",
            "gpu_seconds",
            "cpu_name",
            "gpu_name"
        ]

        if not all(
            column in self.benchmarks.columns
            for column in required_columns
        ):
            return None, "UNAVAILABLE"

        matching = self.benchmarks[
            (
                self.benchmarks["workload"].astype(str).str.upper()
                == workload.upper()
            )
            & (
                self.benchmarks["matrix_size"].astype(str)
                == f"{matrix_size}x{matrix_size}"
            )
            & (
                self.benchmarks["verification"].astype(str).str.upper()
                == "PASSED"
            )
        ]

        if matching.empty:
            return None, "UNAVAILABLE"

        if resource == "COLAB_CPU":

            current_cpu = platform.machine()

            matching = matching[
                matching["cpu_name"].astype(str) == current_cpu
            ]

            if matching.empty:
                return None, "UNAVAILABLE"

            row = matching.iloc[0]
            return float(row["cpu_seconds"]), "VERIFIED"

        if resource == "COLAB_GPU":

            if not torch.cuda.is_available():
                return None, "UNAVAILABLE"

            current_gpu = torch.cuda.get_device_name(0)

            matching = matching[
                matching["gpu_name"].astype(str) == current_gpu
            ]

            if matching.empty:
                return None, "UNAVAILABLE"

            row = matching.iloc[0]
            return float(row["gpu_seconds"]), "VERIFIED"

        return None, "UNAVAILABLE"

    def assess(self, matrix_size, workload="Matrix Multiplication"):

        if not isinstance(matrix_size, int) or isinstance(matrix_size, bool) or matrix_size <= 0:
            raise ValueError("matrix_size must be a positive integer.")

        category = self.classify_workload(matrix_size)

        memory_gb = self.estimate_memory(matrix_size)

        available_ram = (
            psutil.virtual_memory().available / (1024 ** 3)
        )

        safe_limit = (
            available_ram
            * self.config["memory_safety"]["safety_fraction"]
        )

        transfer_risk, transfer_reason = (
            self.assess_transfer_overhead(category)
        )

        cuda_available = torch.cuda.is_available()

        if memory_gb > safe_limit:

            resource = "BLOCKED"
            decision = "BLOCKED - CPU MEMORY LIMIT"
            reason = "Estimated memory exceeds the safe CPU memory allowance."

        elif not cuda_available:

            resource = "COLAB_CPU"
            decision = "CPU FALLBACK"
            reason = "CUDA GPU unavailable. CPU selected."

        else:

            gpu_name = torch.cuda.get_device_name(0)

            free_vram_bytes, total_vram_bytes = torch.cuda.mem_get_info(0)

            free_vram_gb = free_vram_bytes / (1024 ** 3)

            safe_gpu_memory = (
                free_vram_gb
                * self.config["memory_safety"]["safety_fraction"]
            )

            matching_gpu = self.benchmarks[
                (
                    self.benchmarks["workload"].astype(str).str.upper()
                    == workload.upper()
                )
                & (
                    self.benchmarks["matrix_size"].astype(str)
                    == f"{matrix_size}x{matrix_size}"
                )
                & (
                    self.benchmarks["gpu_name"].astype(str)
                    == gpu_name
                )
                & (
                    self.benchmarks["verification"].astype(str).str.upper()
                    == "PASSED"
                )
            ] if not self.benchmarks.empty and all(
                column in self.benchmarks.columns
                for column in [
                    "workload",
                    "matrix_size",
                    "gpu_name",
                    "verification"
                ]
            ) else pd.DataFrame()

            if matching_gpu.empty:

                resource = "COLAB_CPU"
                decision = "CPU FALLBACK"
                reason = "No matching verified GPU benchmark."

            elif memory_gb > safe_gpu_memory:

                resource = "COLAB_CPU"
                decision = "GPU MEMORY WARNING"
                reason = "Estimated workload memory exceeds 70% of free GPU memory."

            elif transfer_risk == "HIGH":

                resource = "COLAB_CPU"
                decision = "CPU PREFERRED - HIGH TRANSFER RISK"
                reason = (
                    "CPU preferred because transfer risk is HIGH. "
                    "GPU requires an independently verified end-to-end benchmark."
                )

            else:

                resource = "COLAB_GPU"
                decision = "GPU SELECTED"
                reason = "Verified benchmark, transfer policy and GPU memory checks passed."

        if resource == "BLOCKED":
            execution_time = None
            time_evidence = "BLOCKED"
        else:
            execution_time, time_evidence = self.estimate_execution_time(
                workload,
                matrix_size,
                resource
            )

        return {
            "matrix_size": f"{matrix_size}x{matrix_size}",
            "category": category,
            "estimated_memory_gb": round(memory_gb, 4),
            "available_ram_gb": round(available_ram, 2),
            "safe_memory_limit_gb": round(safe_limit, 2),
            "transfer_risk": transfer_risk,
            "transfer_assessment": transfer_reason,
            "cuda_available": cuda_available,
            "selected_resource": resource,
            "decision": decision,
            "selection_reason": reason,
            "execution_time_seconds": execution_time,
            "time_evidence": time_evidence,
            "transfer_policy": self.config.get(
                "transfer_policy", {}
            ).get(transfer_risk, "UNSPECIFIED")
        }
