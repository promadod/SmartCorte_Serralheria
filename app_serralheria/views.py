from django.shortcuts import render, redirect, get_object_or_404
from .models import ClienteSerralheria, ModeloEsquadria, OrcamentoSerralheria, ItemOrcamento
from .services import calcular_plano_de_corte
import json
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
import os

def criar_orcamento(request):
    if request.method == 'POST':
        
        cliente_id = request.POST.get('cliente_id')
        modelo_id = request.POST.get('modelo_id')
        largura = float(request.POST.get('largura'))
        altura = float(request.POST.get('altura'))
        
        cliente = get_object_or_404(ClienteSerralheria, pk=cliente_id)
        orcamento = OrcamentoSerralheria.objects.create(cliente=cliente)
        
        modelo = get_object_or_404(ModeloEsquadria, pk=modelo_id)
        resultado = calcular_plano_de_corte(modelo, largura, altura)
        
        ItemOrcamento.objects.create(
            orcamento=orcamento,
            modelo=modelo,
            largura=largura,
            altura=altura,
            quantidade=1,
            plano_corte_texto=json.dumps(resultado, indent=2),
            preco_cobrado=resultado['preco_venda']
        )
        
        orcamento.total_estimado = resultado['preco_venda']
        orcamento.save()

        return redirect(f'/orcamento/{orcamento.id}/')

    
    clientes = ClienteSerralheria.objects.all()
    
    
    modelos = ModeloEsquadria.objects.all().order_by('nome')
    
    
    categorias = ModeloEsquadria.CATEGORIAS

    return render(request, 'novo_orcamento.html', {
        'clientes': clientes, 
        'modelos': modelos,
        'categorias': categorias
    })

def detalhe_orcamento(request, id):
    orcamento = get_object_or_404(OrcamentoSerralheria, pk=id)
    
    
    itens_exibicao = []
    for item in orcamento.itens.all():
        lista_cortes = []
        if item.plano_corte_texto:
            try:
                lista_cortes = json.loads(item.plano_corte_texto)
            except:
                lista_cortes = []

        itens_exibicao.append({
            'esquadria': item,
            'cortes': lista_cortes
        })

    
    whatsapp_num = ''.join(filter(str.isdigit, orcamento.cliente.telefone))

    return render(request, 'detalhe_orcamento.html', {
        'orcamento': orcamento,
        'itens_exibicao': itens_exibicao,
        'whatsapp_num': whatsapp_num 
    })

def dashboard(request):
    
    orcamentos = OrcamentoSerralheria.objects.all().order_by('-data')
    
    
    total_vendas = sum(o.total_estimado for o in orcamentos if o.status == 'APROVADO')
    qtd_abertos = orcamentos.filter(status='RASCUNHO').count()
    
    return render(request, 'dashboard.html', {
        'orcamentos': orcamentos,
        'total_vendas': total_vendas,
        'qtd_abertos': qtd_abertos
    })

def gerar_pdf(request, id):
    
    orcamento = get_object_or_404(OrcamentoSerralheria, pk=id)
    itens_exibicao = []
    for item in orcamento.itens.all():
        lista_cortes = []
        if item.plano_corte_texto:
            try:
                lista_cortes = json.loads(item.plano_corte_texto)
            except: pass
        itens_exibicao.append({'esquadria': item, 'cortes': lista_cortes})

   
    template_path = 'pdf_template.html'
    context = {'orcamento': orcamento, 'itens_exibicao': itens_exibicao}
    
    
    response = HttpResponse(content_type='application/pdf')
    
    response['Content-Disposition'] = f'inline; filename="orcamento_{id}.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)
    
    pisa_status = pisa.CreatePDF(html, dest=response)
    
    if pisa_status.err:
        return HttpResponse('Erro ao gerar PDF <pre>' + html + '</pre>')
    return response