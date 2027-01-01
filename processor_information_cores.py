import platform
import psutil

print("processor :", platform.processor())
print("architecture: ", platform.architecture())
print("physial cores :", psutil.cpu_count(logical=False))
print("logical cores :", psutil.cpu_count(logical=True))

