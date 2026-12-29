import os, platform
print("Hello from GitHub Actions free runner")
print("system:", platform.system(), platform.release(), platform.machine())
print("python:", platform.python_version())
print("cpu_count:", os.cpu_count())





