import subprocess
import os 

CDSW_APP_PORT = os.environ.get("CDSW_APP_PORT")
CDSW_APP_PORT

os.environ["PATH"] += os.pathsep + "/home/cdsw/.nvm/versions/node/v22.17.1/bin"
PATH = os.environ.get("PATH")
PATH

os.chdir("/home/cdsw/hello-world-angular/")
out = subprocess.run([f"ng serve --host 127.0.0.1 --port {CDSW_APP_PORT}"], shell=True, check=True)
