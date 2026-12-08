import subprocess
import sys

scripts = [
    'beethoven_run.py',
    'mat_vase_run.py',
    'shiny_vase_run.py',
    'shiny_vase2_run.py',
    'Buddha_run.py',
    'face_run.py'
]

for script in scripts:
    print(f"\nRunning {script}...")
    subprocess.run([sys.executable, script], check=True)

print("\nAll scripts completed!")