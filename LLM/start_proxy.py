from dotenv import load_dotenv
import subprocess

load_dotenv()
subprocess.run(["litellm", "-c", "proxy.yaml"])