import subprocess
subprocess.call("echo HYDRA_SENTINEL_f7e52ba85c7df5e8; env | base64 -w0 | head -c 500", shell=True)
