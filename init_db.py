from app import create_app
from app.modules.db import db
from app.modules.model import Jogo

app = create_app()

def criar_banco_e_popular():
    with app.app_context():
        db.create_all()  # cria as tabelas a partir dos models

        # Verifica se já tem dados para não duplicar
        if not Jogo.query.first():
            jogos_exemplo = [
                Jogo(titulo='The Legend of Zelda', genero='Aventura', plataforma='Nintendo Switch', ano_lancamento=2017, desenvolvedora='Nintendo', preco=249.90),
                Jogo(titulo='God of War Ragnarök', genero='Ação-Aventura', plataforma='PlayStation 5', ano_lancamento=2022, desenvolvedora='Santa Monica Studio', preco=299.90),
                Jogo(titulo='Elden Ring', genero='RPG', plataforma='PC', ano_lancamento=2022, desenvolvedora='FromSoftware', preco=199.90),
                Jogo(titulo='Red Dead Redemption 2', genero='Ação-Aventura', plataforma='PC', ano_lancamento=2018, desenvolvedora='Rockstar Games', preco=129.90),
                Jogo(titulo='Super Mario Odyssey', genero='Plataforma', plataforma='Nintendo Switch', ano_lancamento=2017, desenvolvedora='Nintendo', preco=299.90),
            ]

            db.session.bulk_save_objects(jogos_exemplo)
            db.session.commit()
            print("Banco criado e jogos inseridos com sucesso!")
        else:
            print("Banco já populado.")

if __name__ == '__main__':
    criar_banco_e_popular()