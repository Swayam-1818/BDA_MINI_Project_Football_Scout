
import os
import sys
import subprocess
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent

def setup_environment():

    print("=" * 60)
    print("FOOTBALL BDA - ENVIRONMENT SETUP")
    print("=" * 60)

    java_home = "/usr/lib/jvm/java-17-openjdk-amd64"

    if not os.path.exists(java_home + "/bin/java"):

        print("Installing Java 17...")

        subprocess.run(
            ["apt-get", "update", "-qq"],
            check=True
        )

        subprocess.run(
            ["apt-get", "install", "-y", "-qq",
             "openjdk-17-jdk-headless"],
            check=True
        )

    else:
        print("Java 17 already installed.")

    os.environ["JAVA_HOME"] = java_home

    os.environ["PATH"] = (
        java_home + "/bin:" + os.environ["PATH"]
    )

    print("Installing Python dependencies...")

    subprocess.run(
        [
            sys.executable, "-m", "pip", "install",
            "-q", "-r",
            str(BASE_PATH / "requirements.txt")
        ],
        check=True
    )

    print("Environment setup completed!")

if __name__ == "__main__":
    setup_environment()
