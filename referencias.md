# Referências e leitura recomendada

Material complementar pras apresentações. Organizado por tópico.

## Fundamentos de IA / LLMs

- **"Attention is All You Need"** (Vaswani et al., 2017) — o paper original do Transformer. Densíssimo, mas é o marco. https://arxiv.org/abs/1706.03762
- **"The Illustrated Transformer"** (Jay Alammar) — explicação visual, acessível. https://jalammar.github.io/illustrated-transformer/
- **"What Is ChatGPT Doing... and Why Does It Work?"** (Stephen Wolfram) — explicação narrativa de LLMs sem matemática pesada. https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/

## ML clássico (pra contextualizar a "história")

- **"An Introduction to Statistical Learning"** (James, Witten, Hastie, Tibshirani) — clássico de ML. https://www.statlearning.com/
- **Google "Machine Learning Crash Course"** — gratuito, prático. https://developers.google.com/machine-learning/crash-course

## Crítica / desmistificação

- **"AI Snake Oil"** (Arvind Narayanan, Sayash Kapoor) — livro sobre quando IA não funciona e quando se vende com hype.
- **"Stochastic Parrots"** (Bender et al., 2021) — paper-marco sobre limitações de LLMs. https://dl.acm.org/doi/10.1145/3442188.3445922

## Casos reais que rodam ML clássico (mencionados no Bloco 3)

- **iFood Engineering Blog** — posts sobre matching, recomendação. https://medium.com/ifood-tech
- **Netflix Tech Blog** — recomendação em escala. https://netflixtechblog.com/

## Módulo 2 — referências técnicas

### MCP (Model Context Protocol)

- **Spec oficial**: https://spec.modelcontextprotocol.io/
- **Python SDK**: https://github.com/modelcontextprotocol/python-sdk
- **Lista de servers da comunidade**: https://github.com/modelcontextprotocol/servers

### RAG

- **"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"** (Lewis et al., 2020) — paper original. https://arxiv.org/abs/2005.11401
- **pgvector**: https://github.com/pgvector/pgvector — extensão Postgres pra similarity search.
- **"Don't Build A General-Purpose RAG"** (Jason Liu) — quando RAG faz sentido e quando não. https://jxnl.co/writing/

### Function calling e tool use

- **OpenAI function calling**: https://platform.openai.com/docs/guides/function-calling
- **Anthropic tool use**: https://docs.anthropic.com/en/docs/build-with-claude/tool-use

### Agents

- **"Building Effective AI Agents"** (Anthropic, 2024) — sumário de patterns. https://www.anthropic.com/research/building-effective-agents
- **"LLM Agents"** (Lilian Weng) — overview técnico. https://lilianweng.github.io/posts/2023-06-23-agent/

### Eval

- **"Your AI Product Needs Evals"** (Hamel Husain) — por que e como. https://hamel.dev/blog/posts/evals/
- **OpenAI Evals**: https://github.com/openai/evals
- **Promptfoo**: https://www.promptfoo.dev/ — framework de eval prático.

### Custos e modelos

- **OpenAI pricing**: https://openai.com/pricing
- **Anthropic pricing**: https://www.anthropic.com/pricing
- **Comparar modelos**: https://artificialanalysis.ai/

### Segurança e produção

- **OWASP Top 10 for LLM Applications**: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- **"Prompt Injection Explained"** (Simon Willison): https://simonwillison.net/2023/Apr/14/worst-that-can-happen/
