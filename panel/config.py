import subprocess
import re
import sys

import configparser
from os import path, urandom

config = configparser.ConfigParser()

config['data'] = {'owner': subprocess.run(["whoami"], stdout=subprocess.PIPE, text=True).stdout.splitlines()[0],
                  'secretkey': urandom(12).hex() }

# check if config file exists and override the defaults
if path.exists("settings.ini"):
    config.read('settings.ini')
else:
    with open('settings.ini', 'w') as configfile: config.write(configfile)
    print ('Created the settings file!\nYou may want to edit the owner field if you do not use the same username as the one who is running mtctl_panel')

config['data']['user'] = config['data'].get('user', subprocess.run(["whoami"], stdout=subprocess.PIPE, text=True).stdout.splitlines()[0])
config['data']['address'] = config['data'].get('address', subprocess.run(["hostname"], stdout=subprocess.PIPE, text=True).stdout.splitlines()[0])
# if it doesn't show full hostname, change ["hostname"] into ["hostname", "-f"]

cfg = subprocess.run(["cat", "/home/{}/.mtctl/config".format(config['data']['user'])], stdout=subprocess.PIPE, text=True)
if cfg.returncode == 0:
    match1 = re.search(r"location=(.*)", cfg.stdout)
    config['data']['location'] = match1.group(1) if match1 else '/usr/local/share/minetest';
else:
    print ("Please setup mtctl first!\nUse '$ mtctl list' to do this.")
    sys.exit()

config = config['data']
