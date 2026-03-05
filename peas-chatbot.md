# Atividade 1 – Modelagem PEAS

## Cenário escolhido
Chatbot de suporte técnico (TI)

---

## PEAS

### Performance (Desempenho)
- Resolver o problema do usuário
- Diminuir o tempo de atendimento
- Aumentar a satisfação do cliente
- Evitar a necessidade de encaminhar para um atendente humano

### Environment (Ambiente)
- Plataforma de chat (site ou aplicativo)
- Usuários que entram em contato com dúvidas ou problemas
- Base de conhecimento da empresa (FAQ)
- Sistemas internos da empresa

### Actuators (Atuadores)
- Enviar mensagens de texto
- Enviar links ou tutoriais
- Criar chamados de suporte
- Encaminhar para um atendente humano

### Sensors (Sensores)
- Texto digitado pelo usuário
- Histórico da conversa
- Informações do usuário
- Horário da solicitação

---

## Tipo de agente

Agente baseado em objetivos.

Esse tipo de agente é adequado porque o objetivo do chatbot é resolver o problema do usuário. Para isso ele pode fazer perguntas, buscar respostas na base de conhecimento e decidir qual ação tomar para alcançar esse objetivo.

---

## Classificação do ambiente

Observabilidade: Parcial  
O chatbot não consegue saber exatamente qual é o problema do usuário apenas pela primeira mensagem.

Determinismo: Estocástico  
O comportamento do usuário não é previsível, pois ele pode responder de várias formas.

Episódico ou Sequencial: Sequencial  
A conversa depende das mensagens anteriores.

Estático ou Dinâmico: Dinâmico  
O ambiente muda durante a conversa com o usuário.

Discreto ou Contínuo: Discreto  
A interação acontece por meio de mensagens.

Agente único ou multiagente: Multiagente  
Existe interação entre o chatbot e o usuário.