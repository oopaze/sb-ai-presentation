# Tema da Apresentação · IA no Sítio Barreiras

Spec de design pra alinhar o tema dos slides — cores, tipografia e princípio visual.

---

## Princípio de design

> **Azul institucional + amarelo de destaque + tipografia que respira.**
> Slide é pra ser lido em 3 segundos a 4 metros de distância.

Regras de bolso:
- Menos é mais — 1 ideia por slide
- Amarelo é **acento**, não fundo
- Foto pode ser referência, mas não compete com texto
- Sempre 16:9

---

## 1 · Tokens de cor

### Paleta principal (use só essas 5)

| Token | Hex | Quando usar |
|---|---|---|
| `--bg-primary` | `#0D47A1` | Fundo dominante dos slides |
| `--bg-secondary` | `#1565C0` | Fundo de slide alternativo, cards internos |
| `--accent` | `#FFC107` | Palavras-chave, números, destaques, sublinhados |
| `--text-light` | `#FFFFFF` | Texto sobre fundo azul (95% dos slides) |
| `--text-muted` | `#B3CFE5` | Texto secundário, legendas, rodapé |

### Cores de apoio (uso pontual)

| Token | Hex | Quando usar |
|---|---|---|
| `--success` | `#7CB342` | ✓ acertos, exemplos positivos, "fazer" |
| `--warning` | `#FB8C00` | ⚠ atenção, cuidados |
| `--danger` | `#E53935` | ✗ erros, "NÃO fazer", alucinações |
| `--surface` | `#FFFFFF` | Card branco sobre azul (tabelas, citações) |
| `--surface-text` | `#0D47A1` | Texto azul dentro de card branco |

### Regra de contraste

- Texto branco sobre `--bg-primary`: ✅ contraste WCAG AAA
- Texto amarelo (`--accent`) sobre azul: ✅ chama atenção sem perder leitura
- **Nunca**: texto azul sobre azul, amarelo sobre branco, branco sobre amarelo

---

## 2 · Tipografia

### Fontes

| Função | Fonte | Fallback |
|---|---|---|
| Títulos | **Montserrat Bold** | Poppins SemiBold, Inter Bold, Arial Black |
| Corpo | **Inter Regular** ou **Montserrat Regular** | Arial, sans-serif do sistema |
| Destaque/script | **Allura** ou **Great Vibes** | Pacifico, Sacramento |
| Código/dados | **JetBrains Mono** | Consolas, monospace |

### Escala de tamanho (16:9, slide 1920×1080)

| Elemento | Tamanho | Peso | Cor |
|---|---|---|---|
| Título de slide | 48-56 pt | Bold | `--text-light` |
| Subtítulo | 28-32 pt | Regular | `--text-muted` |
| Bullet principal | 24-28 pt | Regular | `--text-light` |
| Bullet aninhado | 20-22 pt | Regular | `--text-muted` |
| Quote/destaque | 60-80 pt | Bold | `--accent` |
| Legenda/rodapé | 14-16 pt | Regular | `--text-muted` |
| Tabela header | 20 pt | Bold | `--accent` |
| Tabela conteúdo | 18 pt | Regular | `--text-light` |

### Regras de tipografia

- **Máximo 6 bullets por slide**
- **Máximo 8 palavras por bullet** (se não couber, é 2 bullets)
- **1 palavra em script cursiva por slide**, no máximo
- Negrito só pra **palavra-chave**, não pra frase inteira
- Nunca caixa-alta em parágrafo
