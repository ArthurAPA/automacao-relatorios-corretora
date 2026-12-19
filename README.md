# Automação de Relatórios para Corretora de Seguros

Scripts em Python que automatizam o download de relatórios em PDF de portais
web, a partir de uma tabela de clientes. Antes, o processo era manual: para
cada cliente (~50), logar, navegar, gerar e salvar o PDF.

## O que faz
1. Abre o navegador e acessa o portal.
2. Lê a lista de clientes de um arquivo CSV.
3. Para cada cliente, navega até o relatório e gera o PDF.
4. Salva o arquivo com o nome do cliente.

## Projetos incluídos
| Pasta | Descrição |
|---|---|
| `porto-seguro/` | Portal de uma seguradora: baixa o relatório por estipulante |
| `padarias/` | Portal de plano de saúde: login por CNPJ e baixa o relatório |

## Tecnologias
Python · pyautogui · pandas · Pillow · OpenCV

## Como usar
1. Clone o repositório e instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Copie o arquivo de exemplo e preencha com seus dados:
   ```
   cp porto-seguro/porto_exemplo.csv porto-seguro/porto.csv
   ```
   Colunas: `nome`, `estipulante` (porto) / `nome`, `cnpj`, `senha` (padarias).
3. Ajuste as coordenadas de clique para a sua tela (veja abaixo).
4. Rode o script e **não mexa no mouse/teclado** durante a execução:
   ```
   python porto-seguro/porto.py
   ```

## Descobrindo as coordenadas
Rode `utils/posicao.py`, posicione o mouse sobre o elemento e anote o
valor exibido no terminal.

## Limitações
- Depende da resolução e do layout da tela; mudanças no portal podem exigir
  ajustes.
- Para parar a automação, leve o mouse ao canto superior esquerdo (fail-safe
  do pyautogui).

## Segurança e privacidade
Os arquivos com dados reais (`porto.csv`, `padarias.csv`) **não** estão no
repositório. Use apenas os arquivos `_exemplo.csv` como modelo. Nunca
publique credenciais.

## O que aprendi
- Automação de interface com pyautogui.
- Reconhecimento de imagem para localizar botões que mudam de posição.
- Uso de navegação por teclado (Tab) para tornar o script mais estável.

## Aviso
Projeto desenvolvido para uso interno em uma corretora, com autorização.
Verifique os termos de uso de cada portal antes de reutilizar.

## Licença
MIT
