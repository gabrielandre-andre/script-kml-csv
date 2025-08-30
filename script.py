import xml.etree.ElementTree as ET                    #IMPORTA BIBLIOTECA XML
import pandas as pd                                   #IMPORTA O PANDAS

database = 'dados.csv'    #LOCAL DO CSV
kml = 'kml_original.kml'          #LOCAL DO KML
kml_out = 'kml_saida.kml' #ARQUIVO DE SAIDA

descricao_editada = f"""
                        <h1>DESCRIÇÃO</h1>
                        <p>Olá, sou a descrição! :)</p>
                    """


dados = pd.read_csv(database,encoding="latin-1")   #LE ARQUIVO CSV


tree = ET.parse(kml)                               #CARREGA O KML
root = tree.getroot()

ns = {"kml": "http://www.opengis.net/kml/2.2"}


#PERCORRE TODOS OS PLACEMARKS
for placemark in root.findall(".//kml:Placemark", ns):
    name = placemark.find("kml:name", ns)     #PROCURA PELO NOME DO PONTO
    description = placemark.find("kml:description", ns) #PROCURA PELA DESCRICAO DO PONTO

    # EDITA A DECRICAO
    if description is None:
        #CASO NAO HAJA, ADICIONA-A
        description = ET.SubElement(placemark, "description")

    filtro = dados["nome"] == name.text         #OBTEM NOME NO ARQUIVO CSV
    resultado = dados[filtro]                   #OBTEM LINHA COMPLETA
    

    #EDITE A DESCRIÇÃO
    #ADICIONE resultado.iloc[0]["coluna"] if not resultado.empty else None
    description.text = descricao_editada


# SALVA O ARQUIVO
tree.write(kml_out, encoding="utf-8", xml_declaration=True)



