[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/KMhLitwc)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=20036842&assignment_repo_type=AssignmentRepo)
<h1>Unidade IV - Dicionários e UDF´s</h1>

> [!WARNING]
> 1. Os programas deverão ser desenvolvidos em linguagem PYTHON;
> 2. Cada questão deverá ser respondida em arquivos em separado;
> 3. As respostas deverão ser submetidas no link correspondente a essa lista disponível no Moodle;
> 4. Atentem para o prazo de submissão. Não serão aceitos envios posteriores a data limite.  

<!-- --------------------------------------------------------------------------------------------- -->
<hr/>
<details>
  <summary>Questão 01 (25 pontos)</summary>
  <br/>
  
  <p>O código a seguir faz uma requisição a API do Banco Central e armazena na variável <strong>dicMoedas</strong> as moedas disponíveis na API e em <strong>dicCotacoes</strong> os dados relativos a cotações de compra e de venda do dólar em um determinado período. No exemplo pode-se ver que o período compreende o ano de 2023 completo.</p>

  ```python
  import requests

  strURLMoedas  = 'https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata'
  strURLMoedas += '/Moedas?$top=100&$format=json'

  dicMoedas = requests.get(strURLMoedas).json()

  strURLCotacoes  = 'https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/'
  strURLCotacoes += 'CotacaoMoedaPeriodo(moeda=@moeda,dataInicial='
  strURLCotacoes += '@dataInicial,dataFinalCotacao=@dataFinalCotacao)?'
  strURLCotacoes += '@moeda=%27USD%27&@dataInicial=%2701-01-2023%27&'
  strURLCotacoes += '@dataFinalCotacao=%2712-31-2023%27&$format=json'

  dicCotacoes = requests.get(strURLCotacoes).json()
  ```

 <p>Para se executar o código acima faz-se necessária a verificação se a biblioteca <strong>REQUESTS</strong> está instalada e, caso não esteja, deve-se instalá-la seguindo os passos a seguir (os comandos deverão ser digitados no terminal da IDE):</p>

- Verificar se a biblioteca **REQUESTS** está instalada:
  ```bash
  pip list
  ```
- Caso a biblioteca **REQUESTS** não esteja instalada, precisamos instalá-la:
  ```bash
  pip install requests --user
  ```
  
 <p>Com base no trecho de código fornecido pede-se que seja implementado um programa que siga as instruções abaixo (<em>não esqueça de copiar o trecho do código fornecido para dentro do seu programa</em>):</p>

  <ol type="a">
    <li>Solicite ao usuário o ano desejado (o ano informado não pode ser superior ao ano atual, para isso deve-se usar as funções/métodos da biblioteca <strong>DATETIME</strong> para obter/validar o ano atual;<br/><br/></li>
    <li>Solicite ao usuário a moeda desejada (deve haver a validação se a moeda é válida ou não com base na variável <strong>dicMoedas</strong>);<br/><br/></li>
    <li>Com base no ano informado e na moeda informada efetuar os devidos ajustes no código para que seja feita a requisição relativa ao ano e moeda informados;<br/><br/></li>
    <li>Deve-se criar uma função que receba como argumento uma variavel do tipo dicionário e retorne um dicionário onde as chaves serão os nomes dos meses e os respectivos valores serão dicionários cujas chaves serão <strong>mediaCompra</strong> e <strong>mediaVenda</strong> e os valores dessas chaves serão as médias de compra e de venda da moeda de cada mês (utilizar apenas os valores de fechamento da moeda em cada data para se calcular a média mensal). Fixar as médias com 3 casas decimais. Lembre de que podem ocorrer erros e sendo assim ao invés de retornar o dicionário deverão ser retornadas exceções com suas respectivas mensagens;<br/><br/></li>
    <li>Uma vez que a função retotne o dicionário do item <strong>(d)</strong>, deve-se salvá-lo, no formato de dicionário, em um arquivo com o nome <strong>medias_cotacoes_MMM_AAAA.json</strong> (substitua <em>MMM</em> pela sigla da moeda e <em>AAAA</em> pelo ano informado);<br/><br/></li>
    <li>Deve-se criar um segundo arquivo chamado <strong>medias_cotacoes_MMM_AAAA.csv</strong> (substitua <em>MMM</em> pela sigla da moeda e <em>AAAA</em> pelo ano informado) onde a primeira linha será: <strong>moeda;mes;mediaCompra;mediaVenda</strong> e cada linha a seguir será a sigla da moeda na primeira coluna, o nome de cada mês na segunda coluna, a média de compra (com 3 casas decimais) na terceira coluna e a média de venda (com 3 casas decimais) na quarta coluna, lembrando de separar cada informação por ; (ponto-e-vírgula);<br/><br/></li>
    <li>Lembre-se de tratar as devidas exceções no programa (conversões de valores, requisições na WEB, manipulação de arquivos, ...). <strong>Elas são obrigatórias</strong>.<br/><br/></li>
  </ul>
 
</details>

<!-- --------------------------------------------------------------------------------------------- -->
<hr/>
<details>
  <summary>Questão 02 (25 pontos)</summary>
  <br/>

  <p>O código a seguir faz uma requisição ao servidor do CartolaFC e armazena na variável <strong>dicCartola</strong> os dados relativos do CartolaFC do ano atual.</p>

  ```python
  import requests

  strURLCartola = 'https://api.cartolafc.globo.com/atletas/mercado'

  dicCartola = requests.get(strURLCartola).json()
  ```
 
 <p>Para se executar o código acima faz-se necessária a verificação se a biblioteca <strong>REQUESTS</strong> está instalada e, caso não esteja, deve-se instalá-la seguindo os passos a seguir (os comandos deverão ser digitados no terminal da IDE):</p>

  - Verificar se a biblioteca **REQUESTS** está instalada:
    ```bash
    pip list
    ```
  - Caso a biblioteca **REQUESTS** não esteja instalada, precisamos instalá-la:
    ```bash
    pip install requests --user
     ```
    
 <p>Com base no trecho de código fornecido pede-se que seja implementado um programa que siga as instruções abaixo (<em>não esqueça de copiar o trecho do código fornecido para dentro do seu programa</em>):</p>

  <ol type="a">
    <li>Solicite ao usuário o ano desejado (o ano informado não pode ser superior ao ano atual, para isso deve-se usar as funções/métodos da biblioteca <strong>DATETIME</strong> para obter/validar o ano atual;<br><br></li>
    <li>Com base no ano informado deve-se <strong>(a)</strong> requisitar na WEB (conforme código disponibilizado) caso seja informado o ano atual ou <strong>(b)</strong> carregar o dicionário do arquivo do CartolaFC relativo ao ano informado caso seja informado anos anteriores ao ano atual (os arquivos encontram-se disponíveis no repositório desta atividade);<br><br></li>
    <li>Uma vez que a variável <strong>dictCartola</strong> esteja com os dados do CartolaFC, o programa deverá solicitar o esquema tático desejado. Os esquemas táticos possíveis são: <strong>3-4-3, 3-5-2, 4-3-3, 4-4-2, 4-5-1, 5-3-2 ou 5-4-1</strong>;<br><br></li>
    <li>Para cada esquema tático, deve-se selecionar a seguinte quantidade de jogadores por posição (vide tabela a seguir):<br><br><p align="center"><img src="esquemas_taticos.jpg"></p></li>
    <li>Independente do esquema, todos terão de ter <strong>1 goleiro</strong> e <strong>1 técnico</strong>;<br><br></li>
    <li>A escolha dos atletas de cada posição será através dos atletas que tiverem a maior pontuação (<strong>média de pontos x quantidade de partidas</strong>) em cada posição (zagueiro, lateral, meia, atacante, goleiro, técnico). Atente para a quantidade de atletas em cada posição em função do esquema tático selecionado;<br><br></li>
    <li>Gerar um dicionário no formato <strong>k:v</strong> onde a chave <strong>k</strong> será o valor da chave será o id do atleta e o valor <strong>v</strong> será um dicionário no formato <strong>k:v</strong> onde as chaves ficam a critério de vocês e os valores serão: o id do atleta, o nome do atleta, o apelido do atleta, a URL da foto do atleta, o nome do clube, o escudo do clube, o id da posição, o nome da posição e a pontuação do atleta (média de pontos x quantidade de partidas). Esse dicionário deverá ser salvo no formato JSON no mesmo diretório/pasta do programa;<br><br>ATENÇÃO: Na URL da foto do jogador nem sempre tem a string <strong>_220x220_</strong>, as vezes vem a string <strong>_FORMATO_</strong> ou <strong>_FORMATO</strong>. Logo, quando aparecer a string <strong>_FORMATO_</strong> ela deve ser substituída pela string <strong>_220x220_</strong> e quando aparecer a string <strong>_FORMATO</strong> ela deve ser substituída pela string <strong>_220x220</strong>.<br><br></li>
    <li>O programa deverá exibir, após todo o processamento necessário, a seleção do Cartola FC com as seguintes informações: o nome da posição (obedecer a seguinte ordem: goleiro, zagueiro, lateral, meia, atacante, técnico), o nome do atleta e seu apelido, o nome do time que o atleta joga e a pontuação (média x quantidade de partidas) do atleta;<br><br></li>
    <li>Lembre-se de tratar as devidas exceções no programa (conversões de valores, requisições na WEB, manipulação de arquivos, ...). <strong>Elas são obrigatórias</strong>.<br><br></li>
  </ol>
</details>

<!-- --------------------------------------------------------------------------------------------- -->
<hr/>
<details>
  <summary>Questão 03 (25 pontos)</summary>
  <br/>

  <p>O aluno deverá implementar um programa em Python para simular a movimentação de um robô em um plano cartesiano. O programa será composto por dois arquivos:</p>
  <ol type="a">
    <li><strong>robo.py</strong>: Responsável pela interação com o usuário (entrada e saída de dados);</li>
    <li><strong>robo_funcoes</strong>: Contém as funções que realizam as ações necessárias.<br><br></li>
  </ol>

  <p><strong>Requisitos do sistema:</strong></p>
  <ol type="1">
    <li>O programa deve solicitar ao usuário:</li>
    <ul>
      <li>A posição inicial do robô, informando as coordenadas X e Y;</li>
      <li>A sequência de movimentos que o robô deve executar;<br><br></li>
    </ul>
    <li>O programa deve:</li>
    <ul>
      <li>Calcular a posição final do robô após executar os movimentos válidos;</li>
      <li>Determinar em qual quadrante (ou eixo/origem) o robô se encontra antes e depois da movimentação;</li>
      <li>Exibir as seguintes informações:</li>
      <ul>
        <li>Posição inicial e seu respectivo quadrante;</li>
        <li>Lista de movimentos válidos realizados e a quantidade deles;</li>
        <li>Posição final e seu respectivo quadrante.<br><br></li>
      </ul>
    </ul>
    <li>A funções devem validar as entradas e tratar possíveis erros, como:</li>
    <ul>
      <li>Coordenadas não numéricas (INT ou FLOAT);</li>
      <li>Movimentos inválidos;</li>
      <li>Tipos de dados incompatíveis para as funções.<br><br></li>
    </ul>
  </ol>

  <p><strong>Detalhes da implementação:</strong></p>
  <ol type="1">
    <li>Os movimentos válidos são representados pelas seguintes letras:</li>
    <ul>
      <li><strong>U</strong>: Move uma unidade para cima (eixo Y positivo);</li>
      <li><strong>D</strong>: Move uma unidade para baixo (eixo Y negativo);</li>
      <li><strong>R</strong>: Move uma unidade para a direita (eixo X positivo);</li>
      <li><strong>L</strong>: Move uma unidade para a esquerda (eixo X negativo);</li>
      <li><strong>O</strong>: Move uma unidade para a esquerda e uma unidade para cima;</li>
      <li><strong>N</strong>: Move uma unidade para a esquerda e uma unidade para baixo;</li>
      <li><strong>E</strong>: Move uma unidade para a direita e uma unidade para baixo;</li>
      <li><strong>W</strong>: Move uma unidade para a direita e uma unidade para cima.<br><br></li>
    </ul>
    <li>Qualquer caractere diferente desses deve ser ignorado;<br><br></li>
    <li>As funções a serem implementadas em <strong>robo_funcoes.py</strong> são:</li>
    <ul>
      <li><strong>quadrante(posicaoXY: tuple) -> tuple</strong>: Retorna a posição (tuple) e uma string indicando em qual quadrante, eixo ou origem a coordenada se encontra;</li>
      <li><strong>movimenta(posicaoXY: tuple, movimentos: str) -> tuple</strong>: Recebe a posição inicial e a sequência de movimentos e retorna uma tupla contendo a posição inicial, a sequência de movimentos válidos e uma tupla contendo a posição final.<br><br></li>
    </ul>
    <li>O arquivo <strong>robo.py</strong> deve importar essas funções e realizar toda a interação com o usuário, exibindo os resultados (a seguir tem os exemplos de como seria a entrada de dados e a exibição dos resultados.<br><br></li>
  </ol>

  <p><strong>Exemplo de entrada de dados:</strong></p>
  
  ```bash
  Informe a coordenada X inicial..: 2
  Informe a coordenada Y inicial..: -6
  Digite os movimentos para o Robô: zxcvbnmjuygfdsaqwertgbhjkoplkjh
  ```

  <p><strong>Exemplo de exibição dos resultados:</strong></p>
  
  ```bash
  RESULTADO: 
  Posição Inicial..........: (2.0, -6.0)
  Quadrante Inicial........: Quadrante IV

  Movimentos Realizados....: nudwerol
  Qt. Movimentos Realizados: 8

  Posição Final............: (2.0, -6.0)
  Quadrante Final..........: Quadrante IV
  ```
</details>

<!-- --------------------------------------------------------------------------------------------- -->
<hr/>
<details>
  <summary>Questão 04 (25 pontos)</summary>
  <br/>
  
  <p>Pesquise na Internet uma API pública (gratuita ou com plano gratuito) que possa ser utilizada em aplicações de software. Em seguida, desenvolva um programa em Python que utilize essa API para demonstrar alguma funcionalidade.</p>

  <p><strong>Requisitos do trabalho:</strong></p>
  <ol type="1">
    <li>Pesquisa e documentação:</li>
    <ul>
      <li>Informe o nome da API escolhida;</li>
      <li>Explique o que a API fornece (quais dados ou serviços);</li>
      <li>Indique a documentação consultada (link oficial ou repositório);</li>
      <li>Descreva o objetivo do seu programa: o que ele fará utilizando essa API.<br><br></li>
    </ul>
    <li>Implementação do programa:</li>
    <ul>
      <li>O programa deve ser escrito em pelo menos dois arquivos:</li>
      <ul>
        <li>Um arquivo principal que contém a interação com o usuário;</li>
        <li>Um módulo separado contendo as funções responsáveis pelas operações (consulta à API, manipulação de dados, leitura e escrita de arquivos, tratamento de exceções etc).<br><br></li>
      </ul>
      <li>O código deve utilizar obrigatoriamente os seguintes conteúdos abordados ao longo do curso:</li>
      <ul>
        <li>Estruturas condicionais;</li>
        <li>Estruturas de repetição;</li>
        <li>Listas e dicionários;</li>
        <li>Manipulação de arquivos (leitura e escrita);</li>
        <li>Tratamento de exceções;</li>
        <li>Funções definidas pelo usuário (UDFs) organizadas no módulo separado.<br><br></li>
      </ul>
      <li>Funcionalidades mínimas:</li>
      <ul>
        <li>Consulta à API via requisição HTTP (por exemplo, usando requests);</li>
        <li>Exibição e processamento de informações relevantes retornadas pela API;</li>
        <li>Salvamento do histórico de consultas em um arquivo no mesmo diretório do programa;</li>
        <li>Leitura do histórico salvo de arquivo para uso posterior;</li>
        <li>Tratamento de erros (ex.: falha na conexão, dados inválidos, entrada do usuário etc);</li>
        <li>Interface de menu que permita ao usuário:</li>
        <ul>
          <li>Fazer consultas;</li>
          <li>Visualizar o histórico atual;</li>
          <li>Salvar o histórico em arquivo;</li>
          <li>Carregar histórico salvo;</li>
          <li>Sair do programa.<br><br></li>
        </ul>
      </ul>
    </ul>

  <p><strong>Observações importantes:</strong></p>
  <ol type="1">
    <li>Caso a API escolhida exija chave de acesso (API key), explique no relatório como obter essa chave (para facilitar a avaliação forneça sua chave pessoal);</li>
    <li>Garanta que os arquivos de histórico sejam sempre salvos e carregados no diretório onde o programa principal está localizado, para facilitar a organização e portabilidade do programa;</li>
    <li>O código deve estar bem modularizado, com as funções organizadas no módulo separado e chamadas a partir do programa principal;</li>
    <li>Todas as funções devem conter docstrings descrevendo seu propósito, parâmetros e valores de retorno;</li>
    <li>Inclua comentários explicativos ao longo do código para descrever a lógica implementada, especialmente em trechos mais complexos;</li>
    <li>Use nomes claros e descritivos para variáveis, funções e arquivos, garantindo boa legibilidade do código.<br><br></li>
  </ol>
