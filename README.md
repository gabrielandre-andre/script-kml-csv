# SCRIPT CSV <-> KML

Esse script coorelaciona uma base de dados em CSV com um arquivo KML, isso é;

| nome     | estado   | pais     |
|----------|----------|----------|
| PONTO1   | MG       | BRASIL   |
| PONTO2   | CE       | BRASIL   |


O número de colunas e seu nome fica à cargo do utilizador, contanto que a primeira seja mantida como `nome` e suas linhas correspontam **exatamente** como está no arquivo KML


## DEPENDENCIAS:

`pip install pandas`


## DESCRICAO



`database = 'dados.csv'`    Local na pasta raíz do arquivo CSV base

`kml = 'kml_original.kml'`  Local na pasta raíz do arquivo KML

`kml_out = 'kml_saida.kml'` Define o nome na pasta local do arquivo de saída em KML


```
descricao_editada = f"""
                        <h1>DESCRIÇÃO</h1>
                        <p>Olá, sou a descrição! :)</p>
                    """
```

A descrição pode ser alterada por aqui,

Para adicionar elementos que dependem da linha do arquivo CSV adicione o parametro: `resultado.iloc[0]["coluna"] if not resultado.empty else None`



```
descricao_editada = f"""
                        <h1>DESCRIÇÃO</h1>
                        <p>Olá, sou a descrição! :)</p>
                        <p>{resultado.iloc[0]["coluna"] if not resultado.empty else None}</p>
                    """
```

Finalmente, execute o código e obtenha a saída esperada.





