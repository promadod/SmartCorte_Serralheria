from decimal import Decimal
from .models import ComponenteModelo, ComponenteAcessorio
import json

def calcular_plano_de_corte(modelo, largura_cliente, altura_cliente):
    
    lista_de_corte = []
    componentes_perfil = ComponenteModelo.objects.filter(modelo=modelo)
    peso_total_kg = Decimal(0)
    
    
    PRECO_KG_ALUMINIO = Decimal('45.00') 

    for comp in componentes_perfil:
        medida_base = largura_cliente if comp.referencia_medida == 'L' else altura_cliente
        tamanho_corte_mm = (Decimal(medida_base) * comp.fator_multiplicacao) + comp.desconto_acrescimo_mm
        
        
        comprimento_metros = tamanho_corte_mm / 1000
        peso_peca = comprimento_metros * comp.perfil.peso_kg_metro
        peso_total_pecas = peso_peca * comp.quantidade
        
        peso_total_kg += peso_total_pecas

        lista_de_corte.append({
            'codigo': comp.perfil.codigo,
            'descricao': comp.perfil.descricao,
            'qtd': comp.quantidade,
            'medida_corte': float(tamanho_corte_mm),
            'angulo': comp.angulo_corte,
        })
    
    custo_aluminio = peso_total_kg * PRECO_KG_ALUMINIO

    
    lista_acessorios = []
    componentes_acessorio = ComponenteAcessorio.objects.filter(modelo=modelo)
    custo_acessorios = Decimal(0)

    for comp in componentes_acessorio:
        subtotal = comp.quantidade * comp.acessorio.preco_unitario
        custo_acessorios += subtotal
        
        lista_acessorios.append({
            'codigo': comp.acessorio.codigo,
            'descricao': comp.acessorio.descricao,
            'qtd': comp.quantidade,
            'preco_unit': float(comp.acessorio.preco_unitario),
            'subtotal': float(subtotal)
        })

   
    custo_total = custo_aluminio + custo_acessorios
    margem_lucro = Decimal('1.8')
    preco_final = custo_total * margem_lucro

    return {
        'pecas': lista_de_corte,
        'acessorios': lista_acessorios,
        'peso_total': float(peso_total_kg),
        'custo_material': float(custo_total),
        'preco_venda': float(preco_final)
    }