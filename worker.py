"""Vast.ai PyWorker: forwards POST /run to a server on this machine (127.0.0.1:18000)."""
from vastai import BenchmarkConfig, HandlerConfig, LogActionConfig, Worker, WorkerConfig

worker_config = WorkerConfig(
    model_server_url="http://127.0.0.1",
    model_server_port=18000,
    model_log_file="/var/log/app/server.log",
    handlers=[
        HandlerConfig(
            route="/run",
            allow_parallel_requests=False,
            max_queue_time=600.0,
            workload_calculator=lambda payload: 100.0,
            benchmark_config=BenchmarkConfig(dataset=[{"warmup": True}], runs=2, concurrency=1),
        )
    ],
    log_action_config=LogActionConfig(on_load=["SERVER READY"], on_error=["SERVER FAILED"], on_info=[]),
)

if __name__ == "__main__":
    Worker(worker_config).run()
