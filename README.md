# 🤖 Análise de Sentimentos com IA Local via LLM Studio

## 📖 Sobre o Projeto
Este projeto é a implementação do desafio final do curso da Alura "Python: Inteligência Artificial Aplicada. Que consiste em criar um pipeline completo para análise de sentimentos. A aplicação lê resenhas de usuários a partir de um arquivo de texto, as envia para um modelo de Inteligência Artificial rodando localmente na plataforma **LLM Studio** e, por fim, processa e analisa os resultados estruturados obtidos.

O objetivo principal é demonstrar a capacidade de integração entre um script Python e um modelo de linguagem grande (LLM) local para realizar tarefas de Processamento de Linguagem Natural (PLN), como extração de informação e classificação de sentimentos.

## ✨ Funcionalidades Principais
O fluxo de trabalho do programa é dividido nas seguintes etapas:

#### 📥 Carregamento de Dados
O script inicia carregando um arquivo `.txt`, onde cada linha é tratada como uma resenha individual a ser analisada.

Obs: No caso foi utilizado um arquivo txt em que cada linha tinha uma avaliação de um produto em em diversos idiomas diferentes.

#### 🧠 Processamento com IA Local
Cada resenha é enviada para um endpoint de API local, servido pelo LLM Studio. O modelo de IA foi instruído a extrair as seguintes informações e retorná-las em um formato **JSON** limpo:
- `usuario`: O nome do autor da resenha (se aplicável).
- `resenha_original`: O texto original da resenha enviada.
- `resenha_pt`: O texto da resenha traduzido ou padronizado para o português.
- `avaliacao`: A classificação de sentimento da resenha, categorizada como `"Positiva"`, `"Negativa"` ou `"Neutra"`.

#### 🔄 Transformação de Dados
A resposta JSON do modelo é convertida (parseada) em uma lista de dicionários Python, facilitando a manipulação e análise dos dados.

#### 📊 Análise e Consolidação
Uma função dedicada realiza duas operações principais sobre a lista de dados processados:
- **Contagem de Sentimentos**: Calcula a quantidade total de avaliações `Positivas`, `Negativas` e `Neutras`.
- **Consolidação em String**: Une todos os dicionários de resultados em uma única variável do tipo string, utilizando um separador customizável (ex: ` | `) para facilitar a visualização ou exportação.

## 🛠️ Tecnologias Utilizadas

* **Linguagem**: `Python 3`
* **Plataforma de IA**: [**LLM Studio**](https://lmstudio.ai/)
* **Modelo de IA**: `Gemma:2b`
* **Bibliotecas Python**:
    * `openai`: Para realizar a comunicação com a API local do LLM Studio.
    * `json`: Para parsear a resposta do modelo.
