# Fatiamento de dados por município no Teradata

Script em Python utilizado para extrair registros de uma base Teradata e gerar arquivos segmentados por município.  
O objetivo é facilitar análises cadastrais, cruzamentos e processamento local em operações de larga escala envolvendo CadÚnico, BPC, TB_MACICA e bases correlatas.

## Funcionalidade
- Executa consulta SQL no Teradata  
- Carrega o resultado em pandas  
- Segmenta os dados por código de município  
- Gera um arquivo para cada município  
- Organiza o output para uso operacional e auditorias

Este repositório contém somente o código utilizado, sem dados ou dependências adicionais.
