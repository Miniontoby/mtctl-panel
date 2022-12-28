#!/bin/bash

if [[ ! -d env/ ]]; then
	python3 -m venv env
	source env/bin/activate
	pip install -r requirements.txt
	python -c 'from panel import db, create_app, models; db.create_all(app=create_app())'
else
	source env/bin/activate
fi

export FLASK_APP=panel
export FLASK_ENV=development
export SQLALCHEMY_TRACK_MODIFICATIONS=False
flask run --host 0.0.0.0
