from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from .mtctl import mtctl
from .models import Server

server = Blueprint('server', __name__)

@server.route('/servers')
@server.route('/servers/')
@server.route('/servers/<name>')
@login_required
def servers(name=None):
    if name is None:
        servers = mtctl().getServers()
        return render_template('servers.html', one=False, servers=servers)
    else:
        server = mtctl().getServer(name)
        return render_template('servers.html', one=True, server=server)

@server.route('/servers/<name>', methods=['POST'])
@login_required
def servers_post(name):
    oldserver = mtctl().getServer(name)

    newserver = Server()
    newserver.description = request.form.get('description')
    newserver.motd = request.form.get('motd')
    newserver.creative = request.form.get('creative')
    newserver.damage = request.form.get('damage')
    newserver.pvp = request.form.get('pvp')

    newserver.name = oldserver.name
    newserver.port = oldserver.port
    newserver.owner = oldserver.owner
    newserver.active = oldserver.active
    newserver.process = oldserver.process
    newserver.mainpid = oldserver.mainpid

    edited = mtctl().editServer(oldserver, newserver)

    if edited is True:
        flash('Server updated successfully!\nYou should restart the server to make it work.', 'success')
    else:
        flash('Server not updated!\n' + edited, 'danger')
    return render_template('servers.html', one=True, server=newserver)

@server.route('/create')
@login_required
def create():
    return render_template('create_server.html')

@server.route('/create', methods=['POST'])
@login_required
def create_post():
    server = Server()
    server.name = request.form.get('name')
    server.description = request.form.get('description')
    server.port = request.form.get('port')
    server.motd = request.form.get('motd')
    server.seed = request.form.get('seed')
    server.creative = request.form.get('creative')
    server.damage = request.form.get('damage')
    server.pvp = request.form.get('pvp')
    server.owner = current_user.name

    created = mtctl().createServer(server)

    if created is True:
        flash('Successfully created server!', 'success')
        return redirect(url_for('server.servers', name=server.name))
    else:
        flash('Wasn\t be able to create server!\n' + created, 'danger')
        return redirect(url_for('server.create'))

@server.route('/start/<name>')
@login_required
def start(name):
    server = mtctl().getServer(name)
    if server:
        log = mtctl().startServer(server)
        if log is True:
            flash('Started server: ' + name, 'success')
        else:
            flash('Cannot start server: ' + name + '\n' + log, 'danger')
    else:
        flash('Cannot find server: ' + name, 'danger')
    return redirect(url_for('server.servers'))

@server.route('/stop/<name>')
@login_required
def stop(name):
    server = mtctl().getServer(name)
    if server:
        log = mtctl().stopServer(server)
        if log is True:
            flash('Stopped server: ' + name, 'success')
        else:
            flash('Cannot stop server: ' + name + '\n' + log, 'danger')
    else:
        flash('Cannot find server: ' + name, 'danger')
    return redirect(url_for('server.servers'))

@server.route('/restart/<name>')
@login_required
def restart(name):
    server = mtctl().getServer(name)
    if server:
        log = mtctl().restartServer(server)
        if log is True:
            flash('Restarted server: ' + name, 'success')
        else:
            flash('Cannot restart server: ' + name + '\n' + log, 'danger')
    else:
        flash('Cannot find server: ' + name, 'danger')
    return redirect(url_for('server.servers'))
