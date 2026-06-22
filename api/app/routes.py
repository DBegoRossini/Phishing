from flask import render_template, request, redirect, url_for
from app import app, database, bcrypt
from app.models import logAcesso
from app.forms import FormLogin


@app.route('/')
def ip():
    ip_usuario = request.remote_addr
    log_acesso = logAcesso(usuario_ip=ip_usuario)
    database.session.add(log_acesso)
    database.session.commit()
    id = log_acesso.id
    return redirect(url_for('info', id=id))


@app.route('/info/<int:id>', methods=['GET', 'POST'])
def info(id):
    form = FormLogin()
    if form.validate_on_submit():
        senha_criptografada = bcrypt.generate_password_hash(form.senha.data)
        base = logAcesso.query.get_or_404(id)
        base.usuario = form.usuario.data
        base.senha = senha_criptografada
        base.area = form.area.data
        base.cargo = form.cargo.data
        database.session.commit()

        return redirect(url_for('final'))

    return render_template('info.html', form=form)


@app.route('/final')
def final():
    return render_template('final.html')