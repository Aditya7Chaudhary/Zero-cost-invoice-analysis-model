def estimate_cost(process_time_sec):
    gpu_cost_per_second = 0.0004
    return round(process_time_sec * gpu_cost_per_second, 6)
