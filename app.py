import streamlit as st
import datetime
import os
import calendar

def verificar_senha():
    def senha_correta():
        # Compara o que você digitou com o que está guardado no cofre secreto da nuvem
        if st.session_state["username"] == st.secrets["USER_ADMIN"] and st.session_state["password"] == st.secrets["SENHA_ADMIN"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
            del st.session_state["username"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.subheader("🔐 Área Restrita - Painel ENCCEJA")
        st.text_input("Usuário", key="username")
        st.text_input("Senha", type="password", key="password")
        st.button("Entrar", on_click=senha_correta)
        return False
    elif not st.session_state["password_correct"]:
        st.subheader("🔐 Área Restrita - Painel ENCCEJA")
        st.text_input("Usuário", key="username")
        st.text_input("Senha", type="password", key="password")
        st.button("Entrar", on_click=senha_correta)
        st.error("😕 Usuário ou senha incorretos")
        return False
    else:
        return True

if not verificar_senha():
    st.stop()

# Configuração da página (layout centered é ótimo para mobile)[cite: 3]
st.set_page_config(page_title="Cronograma ENCCEJA", page_icon="📚", layout="centered")

# Cronograma completo conforme PDF[cite: 3]
cronograma = {
    "Monday": [
        "Matemática: 4 Operações Básicas e Porcentagem",
        "Matemática: Regra de Três Simples e conversão de medidas",
        "Matemática: Leitura de Gráficos e Tabelas",
        "Matemática: Geometria (área e volume) e Estatística"
    ],
    "Tuesday": [
        "Física Prática: consumo de energia, conversão de watts, circuitos elétricos básicos",
        "Química do Dia a Dia: misturas, estados da matéria, processos de reciclagem",
        "Ecologia: cadeia alimentar, sustentabilidade, fontes de energia",
        "Saúde e Biologia: vacinas, métodos contraceptivos, radiação"
    ],
    "Wednesday": [
        "Interpretação de Texto: charges, tirinhas e anúncios",
        "Variação Linguística: norma culta e uso cotidiano",
        "Literatura e Artes: Modernismo e sociedade",
        "Inglês/Espanhol: palavras cognatas"
    ],
    "Thursday": [
        "Direitos Humanos, Constituição e Cidadania",
        "Globalização e Impactos da Tecnologia no Trabalho",
        "Filosofia e Ética: pensadores clássicos",
        "História do Brasil: Era Vargas, escravidão e urbanização"
    ],
    "Friday": ["Atualidades: Vídeos de retrospectiva e resumos do ano"],
    "Saturday": ["Treino de Redação: Estrutura Dissertativo-Argumentativa"],
    "Sunday": ["Simulado Oficial: Provas anteriores"]
}

progress_file = "progresso.txt"
data_inicio = datetime.date(2026, 6, 15)

# Inicializa a data selecionada no estado da sessão do Streamlit[cite: 3]
if 'data_selecionada' not in st.session_state:
    st.session_state.data_selecionada = datetime.date.today()

st.title("📚 Cronograma ENCCEJA")#[cite: 3]

# Barra lateral para navegação rápida[cite: 3]
st.sidebar.header("📅 Navegação")
if st.sidebar.button("Ir para o Dia de Hoje", use_container_width=True):
    st.session_state.data_selecionada = datetime.date.today()
    st.rerun()

# Cálculo do ciclo baseado na data selecionada[cite: 3]
hoje = st.session_state.data_selecionada
dias_passados = (hoje - data_inicio).days
semana_atual = (dias_passados // 7) % 4
dia_eng = hoje.strftime("%A")

dias_pt = {
    "Monday": "Segunda-feira", "Tuesday": "Terça-feira", "Wednesday": "Quarta-feira",
    "Thursday": "Quinta-feira", "Friday": "Sexta-feira", "Saturday": "Sábado", "Sunday": "Domingo"
}

data_formatada = hoje.strftime("%d/%m/%Y")
st.subheader(f"{dias_pt.get(dia_eng, dia_eng)} ({data_formatada})")[cite: 3]
st.write(f"**Ciclo:** Semana {semana_atual + 1}")[cite: 3]

# Seleção do tema do dia[cite: 3]
if dia_eng in ["Monday", "Tuesday", "Wednesday", "Thursday"]:
    tema = cronograma[dia_eng][semana_atual]
else:
    tema = cronograma[dia_eng][0]

st.info(f"**Matéria do Dia:**\n\n{tema}")[cite: 3]

# --- MELHORIA MOBILE: Botões Empilhados para facilitar o toque ---
url_pesquisa = f"https://www.google.com/search?q=exercícios+explicação+encceja+{tema.replace(' ', '+')}"
st.link_button("🔎 PESQUISAR MATERIAL", url_pesquisa, use_container_width=True)

if st.button("✅ TERMINEI O ESTUDO", use_container_width=True, type="primary"):
    with open(progress_file, "a") as f:
        f.write(f"{hoje}: Concluído\n")
    st.success("Estudo registrado com sucesso! Bom descanso!")

# Seção de Simulados / Questões[cite: 3]
if dia_eng == "Sunday" or "Simulado" in tema:
    url_simulado = f"https://www.google.com/search?q=provas+anteriores+encceja+{tema.replace(' ', '+')}+pdf"
    st.link_button("📝 ABRIR SIMULADO / PROVA NO NAVEGADOR", url_simulado, use_container_width=True)

st.divider()[cite: 3]

# Seção de Andamento / Calendário[cite: 3]
st.subheader("📊 Meu Andamento (Calendário)")
st.write("Toque em uma data no calendário abaixo para alterar o dia de estudo:")

# Controles de Mês/Ano empilhados ou lado a lado otimizados[cite: 3]
col_m1, col_m2 = st.columns(2)
with col_m1:
    ano_calc = st.number_input("Ano", min_value=2026, max_value=2030, value=hoje.year)
with col_m2:
    mes_calc = st.number_input("Mês", min_value=1, max_value=12, value=hoje.month)

# Leitura de dias concluídos[cite: 3]
concluidos = []
if os.path.exists(progress_file):
    with open(progress_file, "r") as f:
        concluidos = [linha.split(':')[0].strip() for linha in f.readlines()]

# Desenha o calendário em grid usando colunas do Streamlit[cite: 3]
cal = calendar.monthcalendar(ano_calc, mes_calc)
dias_semana = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]

header_cols = st.columns(7)
for idx, d_nome in enumerate(dias_semana):
    header_cols[idx].write(f"**{d_nome}**")

for semana in cal:
    cols = st.columns(7)
    for idx, dia in enumerate(semana):
        if dia == 0:
            cols[idx].write("")
        else:
            data_atual = datetime.date(ano_calc, mes_calc, dia)

            # Define o emoji de status para o botão do dia[cite: 3]
            if str(data_atual) in concluidos:
                rotulo = f"🟢 {dia}"
            elif data_atual == datetime.date.today():
                rotulo = f"🔵 {dia}"
            else:
                rotulo = f"⚪ {dia}"

            if cols[idx].button(rotulo, key=f"btn_{data_atual}", use_container_width=True):
                st.session_state.data_selecionada = data_atual
                st.rerun()
                st.session_state.data_selecionada = data_atual
                st.rerun()
