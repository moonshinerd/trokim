# Matrizes de Decisão e Gestão de Riscos

Matriz estruturada de riscos e medidas preventivas adotadas pelo projeto **Trokim**, em conformidade com as diretrizes do Challenge 2. O relatório completo da auditoria de segurança, privacidade (LGPD), varredura de segredos e dependências está em [Segurança, Privacidade e Matriz de Riscos](../seguranca-e-riscos.md).

---

## Matriz de Riscos e Mitigação

| Risco Identificado | Severidade | Probabilidade | Estratégia de Mitigação | Rastreabilidade | Estado Final (04/12/2026) |
|---|:---:|:---:|---|---|:---:|
| **Vazamento de dados financeiros (LGPD)** | Alta | Baixa | Arquitetura local-first; biblioteca cifrada no aparelho (AES-256-GCM, chave no armazenamento seguro) e backup `.trokim` cifrado; uso exclusivo de dados sintéticos em testes; varredura de árvore e histórico limpa. | GQ03, ADR 0002, ADR 0005, ADR 0024, ADR 0025 | <span class="badge-must">Mitigado</span> |
| **Alucinação em somatórios e saldos** | Alta | Alta | O motor de IA é proibido de realizar somas e subtrações; os cálculos são computados de forma determinística em Python antes da síntese e auditados pelo Validation Agent. | GQ04, ADR 0004, ADR 0016 | <span class="badge-must">Mitigado</span> |
| **Recomendações financeiras inadequadas** | Alta | Média | Base RAG restrita a órgãos oficiais (BCB, CVM, CFPB, ANPD). Política explícita de abstenção quando a base não possuir evidência; limitação residual de previsão de preço (C27) acompanhada na #105. | GQ01, GQ05, ADR 0003 | <span class="badge-must">Mitigado</span> |
| **Erros de parsing em extratos OFX/PDF** | Média | Alta | Validação por gabarito com dados sintéticos, conferência de totais em bancos validados (Nubank e BB), selo **Experimental** nos demais e conferência manual no app. | GQ02, GQ09, ADR 0022 | <span class="badge-must">Mitigado</span> *(validados)* / <span class="badge-should">Aceito</span> *(experimentais)* |
| **Transcrição incorreta ou campo invisível inferido em imagem** | Alta | Alta | Comparador da #98 com campos exatos, campos não recuperáveis retornados, linhas e degradações separados; porteiro de qualidade (7/7 ilegíveis retidos), abstenção e revisão humana obrigatória antes de importar. | GQ02, GQ05, RF27, RF28, ADR 0021, ADR 0026 | <span class="badge-must">Mitigado</span> |
| **VLM remoto sem consentimento ou exposição de imagem** | Alta | Baixa | Leitura padrão só com OCR local; visão remota só com `allow_remote=true` enviado pelo app depois do consentimento do usuário (`403 REMOTE_CONSENT_REQUIRED` sem ele) e com CPF, CNPJ, agência e conta tarjados pelas caixas do OCR; benchmark remoto somente com os documentos sintéticos congelados e chave no ambiente. | GQ03, RNF12, ADR 0021 | <span class="badge-must">Mitigado</span> |
| **Falha técnica confundida com recusa segura** | Alta | Média | Guardar trilha, falhas técnicas e latência por documento e consulta; indisponibilidade do túnel/modelo não conta como acerto nem abstenção correta. | GQ05, GQ10, RNF08 | <span class="badge-must">Mitigado</span> |
| **Escopo incorreto na resposta sobre contas e dívidas** | Alta | Média | Cenários isolados com filtros de conta, dono e período; esclarecimento automático em ambiguidade ou conflito; gabarito do `CalculationService`, respostas brutas e bloqueios do Validation. | GQ04, GQ05, RF30, ADR 0023 | <span class="badge-must">Mitigado</span> |
| **Sobrecarga de escopo com Open Finance** | Alta | Alta | Descarte de integrações bancárias via Open Finance no MVP; foco exclusivo em arquivos exportáveis pelo usuário (OFX, PDF e CSV) e captura documental local. | GQ02, ADR 0005 | <span class="badge-must">Mitigado</span> |
| **Viés contra rendas variáveis** | Média | Média | Nenhuma imposição de regra fixa (como 50-30-20) nas respostas; cenários orçamentários flexíveis previstos para evolução no roadmap da Semana 7. | GQ06 | <span class="badge-should">Aceito</span> |

---

## Métricas Objetivas de Validação

Para avaliar empiricamente a eficácia da solução ao longo do roadmap:

1. **Taxa de Importação Correta:**
   `Taxa = lançamentos com data, descrição e valor idênticos ao gabarito ÷ total de lançamentos no gabarito sintético`
2. **Precisão Numérica Determinística:**
   Cálculos são determinísticos e confrontados com gabaritos nos testes. A reprodução dos valores na resposta da LLM é outra métrica: `valores esperados reproduzidos ÷ valores esperados`, acompanhada de números sem suporte e respostas retidas; não se presume acurácia de 100% do chat.
3. **Fundamentação do RAG:**
   `Taxa de fundamentação = respostas sustentadas por fonte oficial identificada ÷ total de respostas avaliadas`
4. **Taxa de Abstenção Correta:**
   `Abstenção correta = consultas sem evidência em que o modelo declarou ausência de dados ÷ total de consultas fora de escopo`
