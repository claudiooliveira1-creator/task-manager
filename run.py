from app import create_app

app = create_app()

# para verificar se esta usando o banco correto
print("BANCO USADO:", app.config["SQLALCHEMY_DATABASE_URI"])

if __name__ == "__main__":
    app.run(debug=True)
