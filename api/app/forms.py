from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FileField, SelectField, DateField, TextAreaField
from wtforms.validators import DataRequired, EqualTo, ValidationError


class FormLogin(FlaskForm):
    usuario = StringField("Usuario", validators=[DataRequired()], render_kw={"placeholder":"Usuário"})
    senha = PasswordField("Senha", validators=[DataRequired()], render_kw={"placeholder":"Senha"})
    area = StringField("Área", validators=[DataRequired()], render_kw={"placeholder":"Área"})
    cargo = StringField("Cargo", validators=[DataRequired()], render_kw={"placeholder":"Cargo"})
    botao_confirmacao = SubmitField("Fazer Login")