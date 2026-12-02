@echo off
setlocal
cd /d "%~dp0.." || exit /b 1
set "PYTHONUTF8=1"
set "OMP_NUM_THREADS=4"
set "MKL_NUM_THREADS=4"
".venv\Scripts\vigov.exe" web --config configs/rag/inference-laptop.yaml --host 127.0.0.1 --port 8000 %*
