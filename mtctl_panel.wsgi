#!/usr/bin/python3.7

import os
import sys
dir_path = os.path.dirname(os.path.realpath(__file__))
os.chdir(dir_path)
sys.path.insert(0, dir_path)
from panel import create_app
application = create_app()
