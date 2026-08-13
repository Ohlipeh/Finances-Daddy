# 💰 Controle Financeiro - Automação e Gestão para uso Pessoal

Sistema web de controle financeiro pessoal e empresarial desenvolvido para otimizar a gestão de fluxo de caixa (receitas e despesas), integrado com automações em nuvem para alertas em tempo real.

---

## 📸 Demonstração do Sistema

* **Tela Principal / Dashboard:**
  <img width="794" height="954" alt="Captura de tela 2026-08-13 203752" src="https://github.com/user-attachments/assets/85705cab-b4db-4244-abcd-dc95b74a6cfc" />

* **Formulário de Movimentações:**
  <img width="794" height="945" alt="Captura de tela 2026-08-13 203819" src="https://github.com/user-attachments/assets/25370c23-34eb-4661-9d60-3362fd91c8e5" />


---

## 🚀 Tecnologias Utilizadas

Este projeto foi construído utilizando uma stack moderna e focada em produtividade e performance:

* **Frontend:** Desenvolvido no [Lovable](https://lovable.dev), proporcionando uma interface limpa, responsiva e focada na experiência do usuário.
* **Banco de Dados:** [Supabase](https://supabase.com) para armazenamento em nuvem e gerenciamento de transações em tempo real.
* **Automação e Integrações (Backendless):** [n8n](https://n8n.io) hospedado na nuvem (Railway) para captura de eventos via Webhooks e tratamento de regras de negócio.
* **Serviço de E-mail:** [Resend API](https://resend.com) para disparos de notificações transacionais automáticas.

---

## ⚙️ Como Funciona a Arquitetura

1. **Entrada de Dados:** O usuário cadastra uma receita ou despesa diretamente pela interface web.
2. **Persistência:** Os dados são salvos instantaneamente no banco de dados do Supabase.
3. **Disparo de Evento (Webhook):** Um webhook envia os dados da transação para o fluxo automatizado configurado no n8n.
4. **Processamento Lógico (If/Else):** O n8n filtra automaticamente se a movimentação é do tipo `receita` ou `despesa`.
5. **Notificação:** Um e-mail personalizado é disparado via Resend avisando sobre a movimentação em tempo real.

---

## 🛠️ Funcionalidades

* [x] Cadastro de receitas e despesas com categorização por tipo.
* [x] Listagem em tempo real das movimentações recentes.
* [x] Botão de exclusão de registros com sincronização direta no banco de dados.
* [x] Notificações automáticas por e-mail integradas via API.
* [x] Arquitetura escalável pronta para expansão de regras de limite de gastos.

---

## 👨‍💻 Desenvolvido por

Criado com foco em soluções práticas e orientadas a resultados por **Andre Felipe**.
