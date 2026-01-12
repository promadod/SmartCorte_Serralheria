# 🏗️ SmartCorte - Sistema de Gestão para Serralheria de Alumínio

> Um sistema completo de CRM, Orçamentos e Engenharia de Cortes para vidraçarias e serralherias.

![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Django](https://img.shields.io/badge/Django-5.0-green)
![Bootstrap](https://img.shields.io/badge/Frontend-Bootstrap_5-purple)

## 🎯 Sobre o Projeto

Este sistema foi desenvolvido para automatizar o processo de orçamentação e produção de esquadrias de alumínio. Diferente de planilhas comuns, ele possui uma **"Engine de Engenharia"** que calcula automaticamente os descontos técnicos, folgas e lista de materiais baseada na tipologia (Janelas, Portas, Maximar) e na linha (Suprema, Gold, etc.).

### ✨ Principais Funcionalidades

* **📊 Dashboard Gerencial:** Visão geral de orçamentos, vendas e faturamento.
* **📝 Orçamentos Inteligentes:** Geração de orçamentos calculando peso do alumínio e preço dos componentes.
* **🧮 Plano de Corte Automático:** * Gera a lista exata de perfis a serem cortados.
    * Aplica descontos técnicos automáticos (ex: Marco -26mm, Folha -50mm).
    * Suporta lógica de **Trilho Duplo** e **Trilho Triplo** (Sequencial).
* **📚 Catálogo de Perfis:** Suporte a Linha Suprema e Linha Gold (Perfis SU-xxx e LG-xxx).
* **🖨️ Exportação PDF:** Gera o orçamento formal para envio ao cliente via WhatsApp.
* **🖼️ Visualização Visual:** Mostra a tipologia (desenho técnico) da esquadria durante o orçamento.

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python 3, Django Framework.
* **Banco de Dados:** SQLite (Desenvolvimento) / PostgreSQL (Produção).
* **Frontend:** HTML5, CSS3, Bootstrap 5 (Responsivo).
* **Manipulação de Imagens:** Pillow.
* **Geração de PDF:** WeasyPrint / XHTML2PDF.



## 🧠 Lógica de Engenharia (Exemplos)

O sistema utiliza scripts de gerenciamento (`management commands`) para aplicar regras de negócio complexas:

* **Janela de Correr 2 Folhas (Suprema):**
    * *Marco:* Largura Vão - 26mm.
    * *Folha:* Altura Vão - 50mm.
    * *Travessa:* (Largura / 2) - 90mm.
* **Porta de Correr 3 Folhas (Suprema - Trilho Triplo):**
    * *Marco:* Perfis SU-010/SU-230 (3 Planos).
    * *Travessa:* (Largura / 3) - 53mm.


## 📄 Licença

Este projeto está sob a licença MIT.