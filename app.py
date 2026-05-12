
import streamlit as st
import random

st.set_page_config(
    page_title="Batalha de Conceitos Jurídicos",
    page_icon="⚖️",
    layout="centered"
)

# =========================
# BANCO DE PERGUNTAS
# =========================

PERGUNTAS = [
    {
        "pergunta": "João devia R$ 10.000,00 e entregou uma moto no lugar do dinheiro. O credor aceitou. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "Houve dação em pagamento porque o credor aceitou receber prestação diferente da originalmente devida."
    },
    {
        "pergunta": "Maria devia R$ 5.000,00, mas as partes extinguiram essa dívida e criaram uma nova obrigação. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Novação",
        "explicacao": "Na novação, a obrigação antiga é substituída por uma nova obrigação."
    },
    {
        "pergunta": "Carlos pagou uma dívida que já estava quitada. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Pagamento indevido",
        "explicacao": "Houve pagamento indevido, pois Carlos pagou algo que não devia."
    },
    {
        "pergunta": "Uma empresa devia R$ 100.000,00 e entregou uma sala comercial ao banco, que aceitou. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "É dação em pagamento, pois uma coisa foi aceita no lugar do dinheiro."
    },
    {
        "pergunta": "As partes fizeram um novo contrato deixando claro que a dívida anterior estava extinta. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Novação",
        "explicacao": "Houve intenção de novar, chamada de animus novandi."
    },
    {
        "pergunta": "Rafael transferiu dinheiro para a pessoa errada, achando que era seu credor. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Pagamento indevido",
        "explicacao": "Houve pagamento sem causa jurídica válida para quem recebeu."
    },
    {
        "pergunta": "Um fazendeiro deveria entregar um cavalo, mas entregou um trator aceito pelo credor. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "É dação em pagamento na modalidade coisa por coisa."
    },
    {
        "pergunta": "Lucas deveria entregar 500 sacas de soja, mas pagou o valor equivalente em dinheiro, aceito pelo credor. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "Dinheiro foi aceito no lugar da coisa originalmente devida."
    },
    {
        "pergunta": "Fernanda pagou uma cobrança e depois descobriu que nunca teve aquela dívida. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Pagamento indevido",
        "explicacao": "Ela pagou algo que não era devido."
    },
    {
        "pergunta": "Pedro devia entregar um computador, mas as partes extinguiram essa obrigação e criaram outra de consultoria. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Novação",
        "explicacao": "A obrigação anterior foi substituída por uma nova."
    },
    {
        "pergunta": "Um marceneiro devia entregar um móvel, mas o credor aceitou a reforma do escritório. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "Um serviço foi aceito no lugar da coisa devida."
    },
    {
        "pergunta": "Uma empresa pagou a mesma fatura duas vezes por erro. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Pagamento indevido",
        "explicacao": "Houve pagamento em duplicidade, gerando direito de restituição."
    },
    {
        "pergunta": "Uma dívida antiga foi extinta e assumida por novo devedor, com concordância do credor. Qual instituto pode ocorrer?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Novação",
        "explicacao": "Pode haver novação subjetiva, quando há substituição do sujeito da obrigação."
    },
    {
        "pergunta": "O devedor entregou um carro no valor declarado de R$ 50.000,00 para quitar dívida igual. Qual instituto principal ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "O instituto principal é dação em pagamento. Com valor declarado, podem incidir regras semelhantes à compra e venda."
    },
    {
        "pergunta": "O devedor entregou uma nota promissória de terceiro para quitar sua dívida, e o credor aceitou. Qual instituto principal ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Dação em pagamento",
        "explicacao": "É dação em pagamento com título de crédito, aproximando-se da cessão de crédito."
    },
    {
        "pergunta": "As partes apenas mudaram o prazo de pagamento, sem extinguir a dívida antiga. Houve novação?",
        "opcoes": ["Sim", "Não", "Pagamento indevido"],
        "resposta": "Não",
        "explicacao": "A simples alteração de prazo não gera novação sem intenção clara de novar."
    },
    {
        "pergunta": "O credor recebeu um carro em dação, mas perdeu o veículo porque ele era roubado. O que acontece?",
        "opcoes": ["A dívida original pode voltar", "A dívida continua extinta", "É pagamento indevido"],
        "resposta": "A dívida original pode voltar",
        "explicacao": "Na evicção, a obrigação primitiva pode ser restaurada."
    },
    {
        "pergunta": "O devedor tentou entregar um celular no lugar do dinheiro, mas o credor recusou. Houve dação?",
        "opcoes": ["Sim", "Não", "Novação"],
        "resposta": "Não",
        "explicacao": "Sem aceitação do credor, não há dação em pagamento."
    },
    {
        "pergunta": "Alguém paga valor achando estar obrigado, mas depois prova que não havia dívida exigível. Qual instituto ocorreu?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Pagamento indevido",
        "explicacao": "Houve pagamento sem obrigação jurídica exigível."
    },
    {
        "pergunta": "Qual instituto depende do animus novandi?",
        "opcoes": ["Dação em pagamento", "Novação", "Pagamento indevido"],
        "resposta": "Novação",
        "explicacao": "A novação exige intenção clara de substituir a obrigação anterior."
    },
]

# =========================
# ESTILO
# =========================

st.markdown("""
<style>
    .titulo-principal {
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        color: #1f2937;
        margin-bottom: 0px;
    }
    .subtitulo {
        text-align: center;
        font-size: 20px;
        color: #4b5563;
        margin-bottom: 25px;
    }
    .placar {
        border-radius: 18px;
        padding: 20px;
        background: #f3f4f6;
        border: 1px solid #e5e7eb;
        text-align: center;
    }
    .jogador-ativo {
        border-radius: 18px;
        padding: 18px;
        background: #e0f2fe;
        border: 2px solid #0284c7;
        text-align: center;
        font-size: 22px;
        font-weight: 800;
        color: #075985;
    }
    .caixa-pergunta {
        border-radius: 18px;
        padding: 22px;
        background: white;
        border: 1px solid #e5e7eb;
        margin-top: 20px;
        margin-bottom: 20px;
    }
    .campeao {
        border-radius: 20px;
        padding: 25px;
        background: #dcfce7;
        border: 2px solid #16a34a;
        text-align: center;
        font-size: 28px;
        font-weight: 800;
        color: #166534;
    }
    .empate {
        border-radius: 20px;
        padding: 25px;
        background: #fef9c3;
        border: 2px solid #ca8a04;
        text-align: center;
        font-size: 28px;
        font-weight: 800;
        color: #854d0e;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# FUNÇÕES
# =========================

def iniciar_jogo(nome1, nome2, embaralhar):
    perguntas = PERGUNTAS.copy()
    if embaralhar:
        random.shuffle(perguntas)

    st.session_state.jogo_iniciado = True
    st.session_state.nome1 = nome1.strip() if nome1.strip() else "Jogador 1"
    st.session_state.nome2 = nome2.strip() if nome2.strip() else "Jogador 2"
    st.session_state.pontos1 = 0
    st.session_state.pontos2 = 0
    st.session_state.indice = 0
    st.session_state.respondido = False
    st.session_state.resposta_usuario = None
    st.session_state.perguntas_jogo = perguntas


def reiniciar_jogo():
    for chave in list(st.session_state.keys()):
        del st.session_state[chave]
    st.rerun()


def jogador_atual():
    if st.session_state.indice % 2 == 0:
        return 1, st.session_state.nome1
    return 2, st.session_state.nome2


def registrar_resposta(resposta, correta):
    numero, _ = jogador_atual()
    if resposta == correta:
        if numero == 1:
            st.session_state.pontos1 += 1
        else:
            st.session_state.pontos2 += 1


# =========================
# TELA INICIAL
# =========================

st.markdown('<div class="titulo-principal">⚖️ Batalha de Conceitos</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitulo">Dação em Pagamento x Novação x Pagamento Indevido</div>', unsafe_allow_html=True)

if "jogo_iniciado" not in st.session_state:
    st.info("Configure os dois jogadores ou equipes para iniciar a disputa.")

    col1, col2 = st.columns(2)
    with col1:
        nome1 = st.text_input("Nome do Jogador/Equipe 1", value="Equipe Dação")
    with col2:
        nome2 = st.text_input("Nome do Jogador/Equipe 2", value="Equipe Novação")

    embaralhar = st.checkbox("Embaralhar perguntas", value=True)

    st.markdown("### Regras sugeridas")
    st.write("- Cada jogador responde uma pergunta por vez.")
    st.write("- Cada acerto vale 1 ponto.")
    st.write("- Ao final, o sistema mostra o placar e declara o campeão.")
    st.write("- Em caso de empate, o professor pode fazer uma pergunta oral de desempate.")

    if st.button("🚀 Iniciar Batalha", use_container_width=True):
        iniciar_jogo(nome1, nome2, embaralhar)
        st.rerun()

    st.stop()

# =========================
# JOGO
# =========================

perguntas = st.session_state.perguntas_jogo
total = len(perguntas)
indice = st.session_state.indice

# PLACAR
col1, col2 = st.columns(2)
with col1:
    st.markdown(
        f'<div class="placar"><h3>{st.session_state.nome1}</h3><h1>{st.session_state.pontos1}</h1><p>pontos</p></div>',
        unsafe_allow_html=True
    )
with col2:
    st.markdown(
        f'<div class="placar"><h3>{st.session_state.nome2}</h3><h1>{st.session_state.pontos2}</h1><p>pontos</p></div>',
        unsafe_allow_html=True
    )

st.write("")
st.progress(indice / total)

# FINAL
if indice >= total:
    st.divider()
    st.write("## 🏆 Resultado Final")

    p1 = st.session_state.pontos1
    p2 = st.session_state.pontos2

    col1, col2 = st.columns(2)
    with col1:
        st.metric(st.session_state.nome1, f"{p1} pontos")
    with col2:
        st.metric(st.session_state.nome2, f"{p2} pontos")

    if p1 > p2:
        st.markdown(f'<div class="campeao">🏆 Campeão: {st.session_state.nome1}</div>', unsafe_allow_html=True)
    elif p2 > p1:
        st.markdown(f'<div class="campeao">🏆 Campeão: {st.session_state.nome2}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="empate">🤝 Empate! Hora da pergunta oral de desempate.</div>', unsafe_allow_html=True)

    st.write("")
    st.progress((p1 + p2) / total)

    st.write("### Análise da turma")
    aproveitamento = int(((p1 + p2) / total) * 100)

    if aproveitamento >= 80:
        st.success(f"Aproveitamento geral: {aproveitamento}%. Excelente domínio do conteúdo.")
    elif aproveitamento >= 60:
        st.warning(f"Aproveitamento geral: {aproveitamento}%. Bom resultado, mas ainda cabe revisão.")
    else:
        st.error(f"Aproveitamento geral: {aproveitamento}%. Recomenda-se revisar os conceitos.")

    if st.button("🔄 Jogar novamente", use_container_width=True):
        reiniciar_jogo()

    st.stop()

# PERGUNTA ATUAL
pergunta_atual = perguntas[indice]
numero_jogador, nome_jogador = jogador_atual()

st.markdown(f'<div class="jogador-ativo">🎯 Vez de: {nome_jogador}</div>', unsafe_allow_html=True)

st.write(f"### Rodada {indice + 1} de {total}")
st.progress((indice + 1) / total)

st.markdown('<div class="caixa-pergunta">', unsafe_allow_html=True)
st.write(f"## {pergunta_atual['pergunta']}")
st.markdown('</div>', unsafe_allow_html=True)

resposta = st.radio(
    "Escolha a alternativa:",
    pergunta_atual["opcoes"],
    key=f"pergunta_{indice}",
    index=None
)

if not st.session_state.respondido:
    if st.button("✅ Responder", use_container_width=True):
        if resposta is None:
            st.warning("Escolha uma alternativa antes de responder.")
        else:
            st.session_state.respondido = True
            st.session_state.resposta_usuario = resposta
            registrar_resposta(resposta, pergunta_atual["resposta"])
            st.rerun()

if st.session_state.respondido:
    if st.session_state.resposta_usuario == pergunta_atual["resposta"]:
        st.success(f"✅ {nome_jogador} acertou!")
    else:
        st.error(f"❌ {nome_jogador} errou!")

    st.write("### Explicação")
    st.info(pergunta_atual["explicacao"])
    st.write(f"**Resposta correta:** {pergunta_atual['resposta']}")

    if st.button("➡️ Próxima rodada", use_container_width=True):
        st.session_state.indice += 1
        st.session_state.respondido = False
        st.session_state.resposta_usuario = None
        st.rerun()

st.divider()

with st.expander("📚 Resumo rápido dos conceitos"):
    st.write("**Dação em pagamento:** o credor aceita receber algo diferente para extinguir a dívida.")
    st.write("**Novação:** a obrigação antiga é extinta e substituída por uma nova.")
    st.write("**Pagamento indevido:** alguém paga o que não devia e pode pedir restituição.")
