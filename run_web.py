"""Web server entry point for Argus."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "argus.web.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
