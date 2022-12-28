import subprocess
from .config import config
commandaddition = config.get('commandaddition', None)

def runCommand(command, input=None):
    args = []
    if not commandaddition is None:
        args += commandaddition.split(' ')
    args += command.split(' ')
    #args.pop(0)
    return subprocess.run(args, stdout=subprocess.PIPE, text=True, input=input)

def runCommand2(command, input=None):
    args = []
    if not commandaddition is None:
        args += commandaddition.split(' ')
    args += command
    #args.pop(0)
    return subprocess.run(args, stdout=subprocess.PIPE, text=True, input=input)

def checkField(old, new, field):
    if getattr(old, field) != getattr(new, field):
        return True
    return False
