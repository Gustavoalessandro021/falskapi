from flask import Flask 
app = Flask(_name_)
@pp.route('/') # cria rotas 
def home():# FUNÇÃO DO QUE IRA aparecer na tela 
    return '<h1> hello Flask </h1>'# valor apresentado 

@app.route('/soma ')
def soma():
    n1 = 6
    n2 = 20
    return 'soma'

if _name_ == "_main_":
    app.run(debug=True )

# 1- Crie uma rota de login :
### Bem Vindo {nome}