#  Sistema Escolar em Python

Projeto de um sistema escolar desenvolvido em Python para execução no terminal. O sistema permite cadastrar alunos, lançar notas, calcular médias automaticamente e salvar os dados em arquivo, simulando o funcionamento básico de um controle escolar.

O projeto foi criado como prática de lógica de programação, organização de código e manipulação de dados usando Python.

---

##  Funcionalidades

O sistema permite:

- ✅ Cadastrar alunos
- ✅ Listar alunos cadastrados
- ✅ Adicionar notas aos alunos
- ✅ Calcular média automaticamente
- ✅ Mostrar alunos aprovados ou reprovados
- ✅ Buscar alunos pelo nome
- ✅ Remover alunos cadastrados
- ✅ Salvar dados em arquivo JSON
- ✅ Carregar dados salvos ao iniciar o programa

---

##  Conceitos praticados

Neste projeto foram utilizados:

- Funções em Python
- Listas e dicionários
- Estruturas de repetição e decisão
- Manipulação de arquivos
- Biblioteca `json`
- Organização de menus interativos no terminal
- Entrada e validação de dados do usuário

---

##  Como executar o projeto

1. Instale o Python 3 em sua máquina.
2. Baixe ou clone o repositório.
3. Abra o terminal na pasta do projeto.
4. Execute o programa com:

```bash
python main.py


📂 Estrutura de dados

Cada aluno é armazenado no formato:

{
    "nome": "Aluno",
    "idade": 17,
    "curso": "Python",
    "notas": [],
    "media": 0,
    "aprovado": False
}

📌 Melhorias futuras

Algumas melhorias planejadas:

 Editar dados do aluno

 Ranking por média

 Sistema de login de professor/aluno

 Interface gráfica

 Versão web do sistema
