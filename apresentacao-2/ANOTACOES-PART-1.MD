# Anotações da Apresentação — Parte 1

## Call to action inicial

> **Vibe coding não é suficiente.**

Abrir perguntando à plateia: *como vocês têm usado o Codex (ou qualquer outro agent) no dia a dia?*
Isso conecta o discurso à realidade de quem está na sala antes de entrar na crítica.

---

## Vibe coding

Vibe coding **funciona** — e funciona bem — para:
- prototipação;
- explorar caminhos e ideias;
- validar hipóteses rápidas.

O problema aparece quando ele encontra **sistemas legados grandes**, porque não dá clareza ao desenvolvedor sobre:
- o que a IA vai fazer antes de começar;
- o que ela está fazendo enquanto executa;
- (apesar de gerar algum feedback ao final).

### Onde vibe coding quebra

- **Consistência, planejamento e precisão.** As três coisas que sistemas em produção exigem.
- **Ausência de contrato.** LLMs não conhecem o contrato final esperado. Peça a mesma coisa 10 vezes e você terá pelo menos uma resposta diferente — provavelmente várias.
- **Imprevisibilidade.** Isso gera os dois sintomas clássicos: *iterações infinitas* e *projetos que não batem com o escopo inicial.*
- **Falta de noção de impacto.** A IA entende código, mas não entende o impacto dele no negócio. O dev é quem precisa explicitar regras e consequências. Modelos melhores vão mais longe sozinhos — mas a pergunta é: **quanto tempo levam? quantas iterações custam?**
- **Pula o SDLC.** O ciclo tradicional é: *Planejamento → Requisitos → Desenvolvimento → Testes → Deploy.* No vibe coding, o ciclo começa direto no desenvolvimento, com planejamento e requisitos "meia-boca".

---

## Evolução: Code → TDD → SDD

**Modelo tradicional**
1. Escreve o código.
2. Escreve a documentação no final (se sobrar tempo).

**TDD — Test-Driven Development**
1. Escreve os testes que vão amparar o código.
2. Escreve o código.
3. Documenta.

**SDD — Spec-Driven Development**
1. **Spec** — documenta como a feature *deve se comportar* (contrato de comportamento).
2. **Design / Plan** — documenta como a implementação vai acontecer:
   - quebra a feature em tasks menores;
   - lista o código que precisa ser adicionado/alterado;
   - lista mudanças no banco de dados;
   - cobre tudo o que é necessário para a feature estar pronta.
3. **Casos de teste** derivados da spec.
4. **Implementação** do código.
5. **Validação** dos testes contra o código implementado e enriquecimento da base de testes onde for preciso.

---

## SDD não é bala de prata

SDD, assim como vibe coding, **não adivinha o objetivo de negócio**. O que ele entrega de diferente é **clareza do caminho que a IA vai seguir**.

Para ter sucesso com SDD é preciso investir em dois artefatos:
- **Spec bem escrita** — o output só bate com o esperado se a spec descrever bem o esperado.
- **Plano bem feito** — derivado da spec, ele guia a execução passo a passo.

> **Sacada para reforçar no palco:**
> O *prompt* não precisa ser perfeito. O **spec** e o **plano** precisam.
> Vale mostrar lado a lado um **pré-prompt ruim** vs **pré-prompt bom** para SDD.

---

## Fechamento da Parte 1 — do "parece mágica" ao processo

A IA parece mágica — até o momento em que ela começa a não conseguir resolver os problemas que ela mesma criou.

Código gerado por IA, em geral, não é otimizado para humanos: tende a ser denso, repetitivo e mal estruturado. Quando surge a necessidade de intervenção manual — quase sempre por falta de planejamento no uso da IA — essa intervenção é cansativa, cara e normalmente exige um desenvolvedor mais experiente para desembaraçar o que foi gerado.

**Isso significa que devemos parar de deixar a IA codar? Não.**
Significa que precisamos **padronizar o uso da IA e medir suas ações.**

### Como tirar a IA do improviso

1. **Especificar antes de pedir.** Especificações claras do que precisa ser feito e do que se espera como entrega.
2. **Planejar antes de codar.** Plano de implementação antes do desenvolvimento — não "faz aí".
3. **Guiar por um caminho conhecido.** Steering docs, guias de arquitetura e convenções que conduzem os agentes por trilhos planejados.
4. **Dar à IA meios de validar o próprio trabalho.** Testes, lints, type checks e verificações executáveis *durante* o desenvolvimento — não só no final.
5. **Validar as saídas contra o processo.** Revisar o que a IA entregou à luz da spec e do plano, prevenindo alucinações e complexidade desnecessária.

### O ponto central

Desenvolver com IA não pode ser **vibe coding** — pedir alterações sem ter clareza do que, de fato, deve ser entregue.

Com processo, a IA deixa de ser um **gerador imprevisível de código** e passa a ser um **executor disciplinado** dentro de um plano que o time controla.
