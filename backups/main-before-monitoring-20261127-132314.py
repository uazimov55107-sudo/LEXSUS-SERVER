import platform
import time
import shutil
from pathlib import Path
from datetime import datetime, timezone

import psutil
from fastapi import FastAPI
from fastapi.responses import FileResponse

BASE_DIR = Path(__file__).resolve().parent
START_TIME = time.time()

app = FastAPI(
    title="LEXSUS SERVER",
    description="Universal Server Management Platform",
    version="1.0.0",
)

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(BASE_DIR / "frontend" / "index.html")

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/api/v1/system")
def system_info():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    cpu = psutil.cpu_percent(interval=0.2)

    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "os_version": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "cpu": {
            "cores": psutil.cpu_count(),
            "usage_percent": cpu
        },
        "memory": {
            "total_gb": round(memory.total / 1024**3, 2),
            "used_gb": round(memory.used / 1024**3, 2),
            "usage_percent": memory.percent
        },
        "disk": {
            "total_gb": round(disk.total / 1024**3, 2),
            "free_gb": round(disk.free / 1024**3, 2),
            "usage_percent": disk.percent
        },
        "network": {
            "sent_mb": round(psutil.net_io_counters().bytes_sent / 1024**2, 2),
            "received_mb": round(psutil.net_io_counters().bytes_recv / 1024**2, 2)
        },
        "uptime_seconds": int(time.time() - psutil.boot_time())
    }

@app.get("/api/v1/services")
def services():
    checks = {
        "Python": shutil.which("python3"),
        "Node.js": shutil.which("node"),
        "MySQL": shutil.which("mysql"),
        "PHP": shutil.which("php"),
        "Nginx": shutil.which("nginx"),
        "Docker": shutil.which("docker")
    }

    return {
        name: {
            "installed": bool(path),
            "path": path
        }
        for name, path in checks.items()
    }
