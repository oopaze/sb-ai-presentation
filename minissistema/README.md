# Sítio Barreiras — Sistema Fictício

> Este documento descreve o sistema de gestão **fictício** usado como pano de fundo das apresentações. Os exemplos são inspirados num contexto real (fazenda agro / distribuidora de frutas) mas não reproduzem problemas reais nem dados reais. Serve só como referência para que os 3 casos didáticos (A, B, C) tenham coerência interna.

## Visão geral

O Sítio Barreiras é uma fazenda fictícia que produz majoritariamente bananas e se posiciona como distribuidora de frutas para o varejo (supermercados, fruteiras). O sistema interno gerencia produção, logística, qualidade e auditoria.

## Entidades principais

### `Lote`
Conjunto de frutas colhidas em um mesmo dia/talhão. Tem origem (talhão), data de colheita, peso, classificação de qualidade inicial.

### `Inspeção`
Formulário preenchido por inspetor de qualidade sobre um lote. Mistura campos estruturados (notas 0–10 em parâmetros como aparência, firmeza, calibre) com **texto livre** de observações. É o caso C — os textos livres precisam ser analisados.

### `Pedido`
Pedido feito por cliente (supermercado/rede). Tem itens (lotes alocados), data de entrega prometida, endereço, requisitos especiais (refrigerado, etc.).

### `Rota`
Plano de entrega de um ou mais pedidos. Tem motorista, veículo, sequência de paradas, horário previsto. É o caso A — a roteirização não-trivial.

### `Motorista`
Funcionário com habilitação. Tem jornada legal a respeitar.

### `Auditoria`
Processo periódico que avalia conformidade de lotes, inspeções e rotas com normas internas e externas.

### `Norma`
Documento textual com regras (manuseio, temperatura, jornada, classificação). Vive em manuais e procedimentos operacionais.

## Casos que o sistema apoia

- **Caso A · Roteirização de entregas**: dado um conjunto de pedidos do dia, qual a melhor sequência de rotas? Otimização clássica (VRP). LLM entra como copiloto pra ajustar restrições conversando com despachante.
- **Caso B · "SBS no Claude"** (framing): poder conversar com o sistema (ler relatórios, listar pedidos, buscar normas) direto do Claude ou ChatGPT via MCP. Acesso só de leitura. Aterriza no Mod 2 com a demo real do Poupix.
- **Caso C · Análise de inspeções**: extrair padrões dos textos livres das inspeções — categorizar não-conformidades recorrentes, agrupar temas, sugerir ações. Hoje é manual.

## O que **não** está aqui

- Stack técnico real (presume-se Laravel + Postgres + Vue/React Native, mas não importa para os slides).
- Dados de produção.
- Detalhes de implementação. Este doc é só vocabulário comum entre os módulos.
