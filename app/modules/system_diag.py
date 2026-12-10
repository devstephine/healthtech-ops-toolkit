import platform, psutil
from fastapi import APIRouter

router = APIRouter(prefix="/api/diagnostics", tags=["diagnostics"])

@router.get("/system")
def system_info():
    vm = psutil.virtual_memory()
    du = psutil.disk_usage("C:\\")
    return {
        "source": "local",
        "os": {"system": platform.system(), "release": platform.release(),
               "version": platform.version(), "machine": platform.machine(),
               "hostname": platform.node()},
        "cpu": {"cores_logical": psutil.cpu_count(logical=True),
                "cores_physical": psutil.cpu_count(logical=False),
                "percent": psutil.cpu_percent(interval=0.5)},
        "memory": {"total_mb": round(vm.total/1024/1024, 1),
                   "available_mb": round(vm.available/1024/1024, 1),
                   "percent": vm.percent},
        "disk_c": {"total_gb": round(du.total/1024**3, 2),
                   "free_gb": round(du.free/1024**3, 2),
                   "percent": du.percent},
    }