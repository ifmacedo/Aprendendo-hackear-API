# 🛡️ Pentest em APIs com Agentes Autônomos: Da Automação à Supervisão Humana

[![Download E-book](https://shields.io)](https://github.com/ifmacedo/Aprendendo-hackear-API/releases)

[![Licença](https://shields.io)](LICENSE)

[![Alinhamento](https://shields.io)]()

> **Guia técnico prático e estudo de caso real sobre o uso de Inteligência Artificial ofensiva em testes de intrusão de APIs, análise de custos de execução, validação manual e exploração detalhada de 48 vulnerabilidades.**

---

## 📖 Sobre o Livro

Este e-book documenta um laboratório completo de teste de intrusão em uma API vulnerável utilizando o framework **Raptor** integrado ao modelo **DeepSeek** como agente autônomo.

Mais do que apresentar ferramentas automatizadas, esta obra demonstra na prática **os limites reais da IA em segurança ofensiva**: embora o agente tenha auxiliado no mapeamento e na detecção inicial, ele não alcançou amplitude máxima de forma isolada. **As duas vulnerabilidades mais críticas do ambiente só foram descobertas após direcionamento, análise contextual e supervisão humana.**

### 📊 Resumo dos Resultados do Laboratório
* **Total de falhas identificadas e validadas:** 48 vulnerabilidades (Críticas, Altas, Médias e Baixas)
* **Stack do Agente Autônomo:** Framework Raptor + LLM DeepSeek-Flash
* **Abordagem:** Híbrida (*Human-in-the-Loop* — automação guiada + validação manual)

---

## 📑 Estrutura do Conteúdo

1. **Capítulo 1 — Ambiente Alvo e Escopo:** Arquitetura da API vulnerável testada, configuração do laboratório e regras de engajamento.
2. **Capítulo 2 — Automação Ofensiva com DeepSeek e Raptor:** Configuração do agente autônomo, fluxo de reconhecimento, enumeração de endpoints e estratégias de prompt.
3. **Capítulo 3 — Análise de Custos e Performance da IA:** Detalhamento financeiro e operacional (consumo de tokens e custo real para rodar o agente contra o alvo).
4. **Capítulo 4 — Supervisão Humana vs. Limitações da IA:** Como a intervenção manual evitou falsos positivos, expandiu a superfície de ataque e destravou as **2 falhas mais críticas** que o modelo não encontrou sozinho.
5. **Capítulo 5 — Exploração Detalhada: Falhas Críticas e Altas:** Passo a passo técnico, requisições HTTP, payloads, evidências visuais e impacto de negócio.
6. **Capítulo 6 — Exploração: Falhas Médias e Baixas:** Análise objetiva das demais vulnerabilidades catalogadas e recomendações de remediação.
7. **Capítulo 7 — Conclusão e Lições Aprendidas:** O futuro do pentest assistido por IA e boas práticas para profissionais de AppSec.

---

## 📂 Estrutura do Repositório

Este repositório centraliza o e-book oficial e os arquivos base utilizados durante a pesquisa e validação das falhas:

```text
├── 📁 docs/                  # Capa, contracapa e imagens de referência
├── 📁 base/                  # Arquivos que foram base para as explorações das falhas
├── 📁 payloads-e-scripts/    # Exemplos de requisições, scripts auxiliares e wordlists usadas na validação
├── 📁 prompts-raptor/        # Direcionamentos e prompts utilizados na interação com o agente
├── 📁 releases/              # Última versão para download do livro
├── 📄 README.md              # Documentação principal do projeto
└── 📄 LICENSE                # Termos de uso e distribuição gratuita
```

*(Nota: O arquivo final do e-book em **PDF** está disponível na aba **[Releases](https://github.com[SEU-USUARIO]/[NOME-DO-REPO]/releases)** para garantir o controle de versões).*

---

## 📥 Como Baixar o E-book

1. Acesse a seção **[Releases](https://github.com/ifmacedo/Aprendendo-hackear-API/releases)** aqui no GitHub (ou clique no botão verde no topo desta página).
2. Na versão mais recente (`v1.0`), faça o download do arquivo **`Pentest-API-DeepSeek-Raptor.pdf`**.
3. Caso prefira, você também pode acessar a página oficial de lançamento gratuito no **[Leanpub / Gumroad — inserir link quando publicar]**.

---

## ⚠️ Aviso Legal (Disclaimer)

Todo o conteúdo disponibilizado neste e-book e neste repositório possui finalidade **estritamente educacional e de pesquisa em segurança da informação**. Os testes foram conduzidos exclusivamente em um ambiente controlado e autorizado. O autor não se responsabiliza pelo uso indevido das técnicas, scripts ou informações aqui descritas em sistemas de terceiros sem autorização prévia e formal.

---

## 👨‍💻 Sobre o Autor

**Iran Ferreira de Macedo**  
Profissional de Segurança da Informação Ofensiva | CompTIA PenTest+  

* **LinkedIn:** [https://linkedin.com](https://linkedin.com/imacedo-offsec/)
* **GitHub:** [https://github.com](https://github.com/ifmacedo)
* **Data de Publicação:** 01/2027

---

## 🤝 Contribuições e Feedback

Encontrou algum ponto de melhoria, erro de digitação ou quer discutir alguma das técnicas apresentadas no livro? Sinta-se à vontade para abrir uma **[Issue](https://github.com[SEU-USUARIO]/[NOME-DO-REPO]/issues)** ou enviar um Pull Request!