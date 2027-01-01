import platform
import psutil

print("processor :", platform.processor())
print("architecture: ", platform.architecture())
print("physial cores :", psutil.cpu_count(logical=False))
print("logical cores :", psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("total ram :", RAM.total/(1024**3), "GB")

HDD = psutil.disk_usage("/")
print("total disk size : ", HDD.total / (1024**3))
print("used disk size : ", HDD.used / (1024**3))
print("free disk size : ", HDD.free / (1024**3))

