import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import hashlib

# Configuração da página
st.set_page_config(
    page_title="Dashboard Franqueadoras Analytics",
    page_icon="📊",
    layout="wide"
)

# Sistema de autenticação simples
def check_password():
    """Verifica se a senha está correta"""
    def password_entered():
        """Verifica a senha inserida"""
        if st.session_state["password"] == "franqueadoras2024":
            st.session_state["password_correct"] = True
            del st.session_state["password"]  # Remove a senha da sessão
        else:
            st.session_state["password_correct"] = False

    # Primeira execução, mostrar campo de senha
    if "password_correct" not in st.session_state:
        st.title("🔐 Dashboard Franqueadoras Analytics")
        st.markdown("---")
        
        # Criar layout centralizado
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("### Acesso Restrito")
            st.markdown("Digite a senha para acessar o dashboard:")
            
            st.text_input(
                "Senha", 
                type="password", 
                on_change=password_entered, 
                key="password",
                help="Entre em contato com o administrador para obter a senha"
            )
            
            st.markdown("---")
            st.markdown("**Contato:** administrador@empresa.com")
            
        return False
    
    # Senha incorreta, mostrar novamente
    elif not st.session_state["password_correct"]:
        st.title("🔐 Dashboard Franqueadoras Analytics")
        st.markdown("---")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("### Acesso Restrito")
            st.error("❌ Senha incorreta. Tente novamente.")
            
            st.text_input(
                "Senha", 
                type="password", 
                on_change=password_entered, 
                key="password",
                help="Entre em contato com o administrador para obter a senha"
            )
            
            st.markdown("---")
            st.markdown("**Contato:** administrador@empresa.com")
            
        return False
    
    # Senha correta
    else:
        return True

# Paleta de cores personalizada (CMYK convertido para RGB)
COLORS = {
    'primary': '#236666',      # C65 M0 Y0 K60
    'secondary': '#2d6bff',    # C82 M58 Y0 K0
    'light': '#d3ffd3',        # C17 M0 Y17 K0
    'dark': '#0b1c0f'          # C82 M56 Y75 K75
}

@st.cache_data
def load_data():
    """Carrega e processa os dados das planilhas Excel"""
    try:
        # Carregar dados das abas
        df_negativacoes = pd.read_excel('/Users/joaocastrohorta/Downloads/Copy - Report franqueadoras.xlsx', 
                                       sheet_name='base negativações')
        df_protestos = pd.read_excel('/Users/joaocastrohorta/Downloads/Copy - Report franqueadoras.xlsx', 
                                    sheet_name='base protestos')
        
        # Processar dados de negativações
        df_negativacoes['Data da inserção'] = pd.to_datetime(df_negativacoes['Data da inserção'], errors='coerce')
        df_negativacoes['mes_ano_insercao'] = df_negativacoes['Data da inserção'].dt.to_period('M')
        
        # Processar dados de protestos
        df_protestos['Inclusão'] = pd.to_datetime(df_protestos['Inclusão'], errors='coerce')
        df_protestos['mes_ano_inclusao'] = df_protestos['Inclusão'].dt.to_period('M')
        
        # Agrupar Petland e Dra. Mei
        df_negativacoes['Franqueadora_Agrupada'] = df_negativacoes['Franqueadora'].replace({
            'Petland': 'Petland & Dra. Mei',
            'Dra Mei': 'Petland & Dra. Mei'
        })
        
        df_protestos['Franqueadora_Agrupada'] = df_protestos['Franqueadora'].replace({
            'Petland': 'Petland & Dra. Mei',
            'Dra Mei': 'Petland & Dra. Mei'
        })
        
        return df_negativacoes, df_protestos
    
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return None, None

def create_negativacoes_chart(df_franqueadora):
    """Cria gráfico de negativações por mês"""
    # Filtrar dados inseridos
    df_filtered = df_franqueadora[df_franqueadora['inserido'] == 'Sim'].copy()
    
    if df_filtered.empty:
        return go.Figure()
    
    # Agrupar por mês/ano
    df_grouped = df_filtered.groupby('mes_ano_insercao').agg({
        'billingId': 'count',  # Total de negativações
        'Status da negativação': lambda x: (x == 'Negativado').sum()  # Ainda negativados
    }).reset_index()
    
    df_grouped.columns = ['mes_ano', 'total_negativacoes', 'ainda_negativados']
    df_grouped['percentual'] = (df_grouped['ainda_negativados'] / df_grouped['total_negativacoes'] * 100).round(1)
    
    # Converter período para string para exibição
    df_grouped['mes_ano_str'] = df_grouped['mes_ano'].astype(str)
    
    # Criar subplot com eixo Y secundário
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Adicionar barras
    fig.add_trace(
        go.Bar(
            name='Volume Total',
            x=df_grouped['mes_ano_str'],
            y=df_grouped['total_negativacoes'],
            marker_color=COLORS['primary'],
            text=df_grouped['total_negativacoes'],
            textposition='auto'
        ),
        secondary_y=False
    )
    
    fig.add_trace(
        go.Bar(
            name='Ainda Negativados',
            x=df_grouped['mes_ano_str'],
            y=df_grouped['ainda_negativados'],
            marker_color=COLORS['secondary'],
            text=df_grouped['ainda_negativados'],
            textposition='auto'
        ),
        secondary_y=False
    )
    
    # Adicionar linha de percentual
    fig.add_trace(
        go.Scatter(
            name='% Ainda Negativados',
            x=df_grouped['mes_ano_str'],
            y=df_grouped['percentual'],
            mode='lines+markers',
            line=dict(color=COLORS['dark'], width=3),
            marker=dict(size=8),
            text=[f"{p}%" for p in df_grouped['percentual']],
            textposition='top center'
        ),
        secondary_y=True
    )
    
    # Configurar layout
    fig.update_layout(
        title='Negativações Realizadas por Mês',
        xaxis_title='Mês/Ano de Inserção',
        yaxis_title='Quantidade',
        yaxis2_title='Percentual (%)',
        barmode='group',
        height=500,
        showlegend=True,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def create_protestos_chart(df_franqueadora):
    """Cria gráfico de protestos por status"""
    # Filtrar dados válidos (excluir NaT)
    df_filtered = df_franqueadora.dropna(subset=['Inclusão']).copy()
    
    if df_filtered.empty:
        return go.Figure()
    
    # Definir categorias de status
    status_protestado = ['Protestado']
    status_em_via = ['Protestado', 'Solicitado protesto', 'Apontado', 'Enviado à anuência']
    
    # Criar colunas de status
    df_filtered['protestado'] = df_filtered['Status Cartório'].isin(status_protestado)
    df_filtered['em_via'] = df_filtered['Status Cartório'].isin(status_em_via)
    
    # Agrupar por mês/ano
    df_grouped = df_filtered.groupby('mes_ano_inclusao').agg({
        'protestado': 'sum',
        'em_via': 'sum'
    }).reset_index()
    
    df_grouped['total'] = df_grouped['protestado'] + df_grouped['em_via']
    
    # Converter período para string para exibição
    df_grouped['mes_ano_str'] = df_grouped['mes_ano_inclusao'].astype(str)
    
    # Criar gráfico de barras empilhadas
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Protestados',
        x=df_grouped['mes_ano_str'],
        y=df_grouped['protestado'],
        marker_color=COLORS['primary'],
        text=df_grouped['protestado'],
        textposition='inside'
    ))
    
    fig.add_trace(go.Bar(
        name='Em via de serem protestados',
        x=df_grouped['mes_ano_str'],
        y=df_grouped['em_via'],
        marker_color=COLORS['secondary'],
        text=df_grouped['em_via'],
        textposition='inside'
    ))
    
    # Adicionar valores totais sobre as barras
    fig.add_trace(go.Scatter(
        x=df_grouped['mes_ano_str'],
        y=df_grouped['total'],
        mode='text',
        text=df_grouped['total'],
        textposition='top center',
        showlegend=False,
        textfont=dict(size=12, color=COLORS['dark'])
    ))
    
    # Configurar layout
    fig.update_layout(
        title='Volume de Protestos por Status',
        xaxis_title='Mês/Ano de Inclusão',
        yaxis_title='Quantidade',
        barmode='stack',
        height=500,
        showlegend=True,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def create_novos_franqueados_table(df_franqueadora):
    """Cria tabela de novos franqueados negativados por mês"""
    # Filtrar dados inseridos
    df_filtered = df_franqueadora[df_franqueadora['inserido'] == 'Sim'].copy()
    
    if df_filtered.empty:
        return pd.DataFrame(), {}
    
    # Identificar primeiros meses de negativação por franqueado
    df_first_month = df_filtered.groupby('storeTrademarkName').agg({
        'mes_ano_insercao': 'min',
        'billingId': 'count'
    }).reset_index()
    
    # Agrupar por mês de primeira negativação
    df_novos_por_mes = df_first_month.groupby('mes_ano_insercao').agg({
        'storeTrademarkName': 'count',
        'billingId': 'sum'
    }).reset_index()
    
    df_novos_por_mes.columns = ['Mês/Ano', 'Novos Franqueados', 'Total Cobranças Negativadas']
    df_novos_por_mes = df_novos_por_mes.sort_values('Mês/Ano', ascending=False)
    
    # Criar dicionário com detalhes dos franqueados por mês
    detalhes_franqueados = {}
    for mes_ano in df_first_month['mes_ano_insercao'].unique():
        franqueados_mes = df_first_month[df_first_month['mes_ano_insercao'] == mes_ano]
        detalhes_franqueados[str(mes_ano)] = franqueados_mes[['storeTrademarkName', 'billingId']].rename(
            columns={'storeTrademarkName': 'Nome do Franqueado', 'billingId': 'Cobranças Negativadas'}
        )
    
    return df_novos_por_mes, detalhes_franqueados

def main():
    # Verificar autenticação antes de mostrar o dashboard
    if not check_password():
        return
    
    st.title("📊 Dashboard Franqueadoras Analytics")
    st.markdown("---")
    
    # Carregar dados
    df_negativacoes, df_protestos = load_data()
    
    if df_negativacoes is None or df_protestos is None:
        st.error("Não foi possível carregar os dados. Verifique o caminho do arquivo.")
        return
    
    # Obter lista de franqueadoras únicas
    franqueadoras = sorted(df_negativacoes['Franqueadora_Agrupada'].unique())
    
    # Criar abas
    tabs = st.tabs(franqueadoras)
    
    for i, franqueadora in enumerate(franqueadoras):
        with tabs[i]:
            st.header(f"📈 {franqueadora}")
            
            # Filtrar dados por franqueadora
            df_neg_franq = df_negativacoes[df_negativacoes['Franqueadora_Agrupada'] == franqueadora]
            df_prot_franq = df_protestos[df_protestos['Franqueadora_Agrupada'] == franqueadora]
            
            # Criar colunas para os gráficos
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Negativações por Mês")
                fig_neg = create_negativacoes_chart(df_neg_franq)
                if fig_neg.data:
                    st.plotly_chart(fig_neg, use_container_width=True)
                else:
                    st.info("Nenhum dado de negativação encontrado para esta franqueadora.")
            
            with col2:
                st.subheader("Protestos por Status")
                fig_prot = create_protestos_chart(df_prot_franq)
                if fig_prot.data:
                    st.plotly_chart(fig_prot, use_container_width=True)
                else:
                    st.info("Nenhum dado de protesto encontrado para esta franqueadora.")
            
            # Tabela de novos franqueados negativados
            mes_atual = pd.Timestamp.now().to_period('M')
            st.subheader(f"Novos Franqueados Negativados - {mes_atual}")
            
            df_novos, detalhes_franqueados = create_novos_franqueados_table(df_neg_franq)
            
            if not df_novos.empty:
                # Converter período para string para exibição
                df_novos['Mês/Ano'] = df_novos['Mês/Ano'].astype(str)
                
                # Criar tabela com números clicáveis usando expander
                for idx, row in df_novos.iterrows():
                    detalhes_mes = detalhes_franqueados.get(row['Mês/Ano'], pd.DataFrame())
                    
                    # Criar expander com o número clicável
                    with st.expander(f"📅 {row['Mês/Ano']} - {row['Novos Franqueados']} novos franqueados ({row['Total Cobranças Negativadas']} cobranças)", expanded=False):
                        if not detalhes_mes.empty:
                            st.write("**Detalhes dos Franqueados:**")
                            st.dataframe(detalhes_mes, use_container_width=True, hide_index=True)
                        else:
                            st.info("Nenhum detalhe disponível para este mês.")
            else:
                st.info("Nenhum novo franqueado negativado encontrado para esta franqueadora.")

if __name__ == "__main__":
    main()