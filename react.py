import subprocess
import os 

CDSW_APP_PORT = os.environ.get("CDSW_APP_PORT")
CDSW_APP_PORT

os.environ["PATH"] += os.pathsep + "/home/cdsw/.nvm/versions/node/v22.17.1/bin"
PATH = os.environ.get("PATH")
PATH

os.chdir("/home/cdsw/hello-world-react/")
out = subprocess.run([f"npm start"], shell=True, check=True)
