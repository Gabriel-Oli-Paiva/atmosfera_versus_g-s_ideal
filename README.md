<img src="Imagens README/Cabecalho.png"/>

<h1 align="center">Atmosfera versus gás ideal: uma avaliação experimental dos limites do modelo termodinâmico</h1>

<p align="center">
  <img src="Imagens README/capa_readme (1).png" />
</p>

**Resumo:** O conceito de gás ideal desempenha um papel fundamental no ensino de Física, contribuindo para a compreensão da natureza dos modelos científicos e de suas limitações. Nesse contexto, este trabalho propõe uma abordagem didática voltada ao aprofundamento desse entendimento, por meio da integração de atividades experimentais e interdisciplinares, com o objetivo de compreender os limites de validade do modelo idealizado a partir de um sistema real. A metodologia empregada combina conhecimentos de computação para a programação e aquisição de dados com Arduino, técnicas de análise estatística e tratamento de dados utilizando Python, além do estudo de sistemas e modelos físicos para a interpretação dos resultados obtidos. No experimento, o gás atmosférico foi aquecido em um recipiente fechado submerso em água, de modo que a troca de calor ocorresse de forma gradual e uniforme. Foi desenvolvida uma prática experimental de baixo custo e fácil implementação, aplicável a diferentes níveis de ensino e capaz de promover uma compreensão mais ampla dos conceitos envolvidos nos modelos de gás utilizados na Termodinâmica e suas respectivas limitações.

## Sobre este repositório
Este repositório contém os códigos utilizados no trabalho desde a captação dos dados do sensor utilizando o Arduíno, até o armazenamento, tratamento, e análise dos dados utilizando Python. Os códigos também incluem gráficos para análise e visualização dos conceitos abordados. 

## Estrutura de pastas 
. <br>
├── Dados/           # medições em CSV <br>
├── Imagens README/  # imagens usadas neste README <br>
├── arduino/         # código do microcontrolador (aquisição de pressão e temperatura) e código de Python para salvamento dos dados em um arquivo .csv <br>
├── graficos/        # tratamento dos dados e gráficos utilizados no pôster além de gráficos complementares <br>
├── texto/           # terá o trabalho concluído assim que o mesmo for finalizado <br>
└── README.md

## Tecnologias Utilizadas
- Python (3.13.7): linguagem utilizada para o desenvolvimento do projeto;
- pandas (2.3.3): leitura, organização e manipulação de dados;
- NumPy (2.2.6): manipulação de arrays e operações matemáticas;
- SciPy: ajustes e tratamento estatístico dos dados;
- Matplotlib (3.10.6): construção de gráficos e visualização dos resultados;
- Jupyter: notebooks de análise;
- Arduino IDE: programação do microcontrolador e leitura serial dos sensores.

## Acesso ao código
As informações detalhadas do projeto, incluindo a fundamentação teórica, a metodologia e a análise e discussão dos resultados estão disponíveis no repositório em: [texto](https://github.com/Gabriel-Oli-Paiva/atmosfera_versus_g-s_ideal/tree/main/texto)
Os códigos utilizados no Arduino estão disponíveis em: [arduino](https://github.com/Gabriel-Oli-Paiva/atmosfera_versus_g-s_ideal/tree/main/arduino)
Os códigos que envolvem uma análise exploratória e o plot dos gráficos encontram-se em: [gráficos](https://github.com/Gabriel-Oli-Paiva/atmosfera_versus_g-s_ideal/tree/main/graficos)

## Como executar
1. Clone o repositório;
2. Crie um ambiente virtual e abra as dependências;
3. Abra o notebook de análise;
4. Execute as células em ordem.

É importante ressaltar que em alguns modelos de Arduíno e de notebook para que os dados sejam salvos corretamente deve-se executar o código do Arduíno, fazendo com que o microcontrolador e o sensor funcionem conforme o configurado. Assim que as medições iniciarem deve-se fechar o IDE que está executando o código do próprio Arduíno e abrir e executar o código para salvamento dos dados em um arquivo do tipo csv.

## Montagem experimental
| Item | Descrição |
|---|---|
| Placa | Arduino Leonardo |
| Sensor | BMP280 (temperatura e pressão), posicionado dentro do recipiente |
| Linguagem | C++ no Arduino IDE (código adaptado do tutorial da Eletrogate) |
| Amostragem | [confirmar] a cada 1 min, com 10 leituras espaçadas de 1 s; média e desvio padrão por minuto |
| Unidades do sensor | °C e hPa |
| Bibliotecas | [confirmar no .ino] |
| Ligação | [confirmar pinos SDA/SCL ou SPI] |
| Vedação | tampa com fios passando e vedação extra com fita isolante |
| Volume do recipiente | 137,59 ± 0,01 mL (pesagem da água) |

## Autoria
<div align="center">
<table>
  <tr>
    <td align="center"><img src="https://github.com/buruna087.png" width="115"><br><sub><a href="https://github.com/buruna087">Bruna Henrique Fujihashi</a></sub></td>
    <td align="center"><img src="https://github.com/Gabriel-Oli-Paiva.png" width="115"><br><sub><a href="https://github.com/Gabriel-Oli-Paiva">Gabriel de Oliveira Paiva</a></sub></td>
    <td align="center"><img src="https://github.com/avellargi.png" width="115"><br><sub><a href="https://github.com/avellargi">Giovanna Avellar Machado</a></sub></td>
  </tr>
</table>

Alunos do Segundo Semestre do Bacharelado em Ciência, Tecnologia e Inovação da Ilum – Escola de Ciência.
</div>

## Professor Orientador
<div align="center">
<table>
  <tr>
    <td align="center"><img src="https://ilum.cnpem.br/wp-content/uploads/2024/04/CF_3206-scaled-1300x1074.jpg"  width="200"><br><sub><a href="https://bv.fapesp.br/pt/pesquisador/702826/leandro-das-merces-silva/">Prof. Dr. Leandro das Merces Silva</a></sub></td>
  </tr>
</table>

Doutorado: Física (Unicamp). Pós-doutorado: Forschungszentrum MAIN, CNPEM e HHU Düsseldorf (pesquisador visitante). Área de Atuação: Física da Matéria Condensada.
</div>

## Agradecimentos
Agradecemos à Ilum Escola de Ciência e ao CNPEM pela oportunidade de utilizar as dependências dos laboratórios para dar corpo a este projeto. Agradecemos ao professor Leandro das Mercês Silva pela orientação na idealização e na execução do trabalho, bem como às entidades que fomentam sua pesquisa: FAPESP (2024/00989-7) e CNPq (312243/2025-1). Agradecemos também a Alessandro de Souza Mourato e a José David Alves Sales pelo auxílio prestado no laboratório, e ao estudante Vinícius Marianno de Marque Cutolo pela contribuição na elaboração do código utilizado no Arduino.

## Referências

<img src="Imagens README/Rodape.png"/>
