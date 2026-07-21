from flask import Flask

#__name__ == __main__
app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello world"
#e toda que alguem acessar a rota "/" será executada a mensagem "hello world"

@app.route("/about")
def about():
  return "pagina sobre"
#essas rota
if __name__=="__main__":
  app.run(debug=True)

  #app.run(debug=True)vai permitir a gente ver informações do que está acontencendo nesse servido web

