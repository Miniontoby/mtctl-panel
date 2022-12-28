from .models import Server
from flask import flash
from flask_login import current_user
from .config import config
from .functions import runCommand, runCommand2, checkField
import subprocess
import re
#config = config['data']

class mtctl:
    def getStatus(self, server):
        status = runCommand("mtctl status " + server.name)
        if status.returncode == 0:
            lines = status.stdout.splitlines()

            match1 = re.search(r"Active:\s([A-Z][a-z]+)", lines[1])
            match2 = re.search(r"Process:\s([0-9]+)", lines[2])
            match3 = re.search(r"Main PID:\s([0-9]+)", lines[3])

            server.active = match1.group(1) if match1 else 'Offline';
            server.process = match2.group(1) if match2 else '';
            server.mainpid = match3.group(1) if match3 else '';
        else:
            flash(status.stdout, 'danger')
        return server

    def getServers(self):
        server_list = []
        list = runCommand("mtctl list")
        for line in list.stdout.splitlines():
            if line != '':
                match = re.search(r"mtctl:\sWorld:\s([a-zA-Z0-9]+),\sPort:\s([0-9]+),\sOwner:\s([A-Za-z0-9_-]+)", line)
                if match:
                    name = match.group(1)
                    port = match.group(2)
                    owner = match.group(3)
                    if owner == current_user.name or config['owner'] == current_user.name:
                        server = Server(name, port, owner)
                        server = self.getStatus(server)
                        server_list.append(server)
        return server_list

    def getServer(self, name):
        server = None
        server_list = self.getServers()
        for serverl in server_list:
            if serverl.name == name:
                server = serverl
        if not server is None:
            server = self.getConfig(server)
        return server

    def createServer(self, server):
        texttosend = "{}\n{}\n{}\n{}\n{}\n{}\n{}\n{}\n".format(server.description, server.port, server.motd, server.seed, server.creative, server.damage, server.pvp, server.owner)
        create = runCommand("mtctl create " + server.name, texttosend)
        if create.returncode == 0:
            return True
        else:
            error = re.search(r"Error:\s(.*)", create.stdout)
            return error.group(1)

    def startServer(self, server):
        start = runCommand("mtctl start " + server.name)
        if start.returncode == 0:
            return True
        else:
            return start.stdout

    def stopServer(self, server):
        stop = runCommand("mtctl stop " + server.name)
        if stop.returncode == 0:
            return True
        else:
            return stop.stdout

    def restartServer(self, server):
        restart = runCommand("mtctl restart " + server.name)
        if restart.returncode == 0:
            return True
        else:
            return restart.stdout

    def editServer(self, oldserver, newserver):
        self.name = newserver.name
        worldconf = runCommand('cat ' + self.getConfigFile())
        if worldconf.returncode == 0:
            worldconf = worldconf.stdout
            if checkField(oldserver, newserver, 'description'):
                self.editConfig(worldconf, 'server_description', oldserver.description, newserver.description)
            if checkField(oldserver, newserver, 'motd'):
                self.editConfig(worldconf, 'motd', oldserver.motd, newserver.motd)
            if checkField(oldserver, newserver, 'creative'):
                self.editConfig(worldconf, 'creative_mode', oldserver.creative, newserver.creative)
            if checkField(oldserver, newserver, 'damage'):
                self.editConfig(worldconf, 'enable_damage', oldserver.damage, newserver.damage)
            if checkField(oldserver, newserver, 'pvp'):
                self.editConfig(worldconf, 'enable_pvp', oldserver.pvp, newserver.pvp)
            return True
        return 'Config file does not exist!!'

    def editConfig(self, worldconf, field, oldvalue, newvalue):
        linenumber = runCommand2(['awk', '/{} = {}/{{print NR}}'.format(field, oldvalue)], worldconf)
        lines = linenumber.stdout.splitlines()
        for line in lines:
            ran = runCommand2(['sed', '-i', '{} s/{}/{}/g'.format(line, oldvalue, newvalue), self.getConfigFile()])

    def getConfig(self, server):
        worldconf = runCommand('cat ' + self.getConfigFile(server))
        if worldconf.returncode == 0:
            worldconf = worldconf.stdout
            match1 = re.search(r"server_description\s=\s(.*)", worldconf)
            server.description = match1.group(1) if match1 else '';

            match2 = re.search(r"motd\s=\s(.*)", worldconf)
            server.motd = match2.group(1) if match2 else '';

            match3 = re.search(r"creative_mode\s=\s(.*)", worldconf)
            server.creative = match3.group(1) if match3 else '';

            match4 = re.search(r"enable_damage\s=\s(.*)", worldconf)
            server.damage = match4.group(1) if match4 else '';

            match5 = re.search(r"enable_pvp\s=\s(.*)", worldconf)
            server.pvp = match5.group(1) if match5 else '';

        return server

    def getConfigFile(self, server = None):
        if server is None:
            server = self
        return '{}/worlds/{}/world.conf'.format(config['location'], server.name)
