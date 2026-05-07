import streamlit as st
st.title('Novo Computador')
st.subheader('Vamos montar seu pc com o melhor custo benefício!')
usuario = st.text_input('Qual seu nome? ')
valor_placa = 0
valor_hd = 0
valor_ssd = 0

st.subheader('Você ira optar pelo o uso de  placa de video? ')
placa_mae = st.selectbox('Qual tipo de placa mãe?',
                         ['Onboard', 'Offboard']
)
                         
if placa_mae == 'Offboard':
    valor_placa = st.number_input('Qual o valor da placa de video?')
    st.subheader('Vamos prosseguir com o pc! ')
processador = st.number_input('Qual o valor do processador? ')
fonte = st.number_input('Qual o valor da fonte? ')
memoria_ram = st.number_input('Qual o valor da memória ram? ')
monitor = st.number_input('Qual o valor do monitor? ')
teclado = st.number_input('Qual o valor do teclado ')
mouse = st.number_input('Qual o valor do mouse? ')
cooler = st.number_input('Qual o valor do cooler? ')
gabinete = st.number_input('Qual o valor do gabinete? ')

st.subheader('Você vai querer ssd ou hd?')
armazenamento = st.selectbox('Qual tipo de armazenamento?',
                       ['HD', 'SSD']
)
if armazenamento == 'HD':
    st.write('HD é mais barato, porém é mais lento')
    valor_hd = st.number_input('Qual valor do HD?')
elif armazenamento == "SSD":
    st.write('SSD é mais caro, porém é mais rapido')
    valor_ssd = st.number_input('Qual valor do SSD?')

if st.button('Calcular valor total'):
    total = (
        valor_placa +
        processador +
        fonte +
        memoria_ram +
        monitor +
        teclado +
        mouse + 
        cooler +
        gabinete +
        valor_hd + 
        valor_ssd 
    )
    st.success(f'{usuario}, o valor do seu computador é: R${total:.2f}')