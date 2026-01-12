from django.contrib import admin
from .models import PerfilAluminio, ModeloEsquadria, ComponenteModelo, ClienteSerralheria, OrcamentoSerralheria, ItemOrcamento, Acessorio, ComponenteAcessorio


class ComponenteInline(admin.TabularInline):
    model = ComponenteModelo
    extra = 1
    fields = ('perfil', 'quantidade', 'referencia_medida', 'fator_multiplicacao', 'desconto_acrescimo_mm', 'angulo_corte')
    verbose_name = "Regra de Corte / Peça"
    verbose_name_plural = "Lista de Cortes deste Modelo"

class AcessorioInline(admin.TabularInline):
    model = ComponenteAcessorio
    extra = 1
    verbose_name = "Acessório / Ferragem"
    verbose_name_plural = "Lista de Acessórios deste Modelo"

@admin.register(ModeloEsquadria)
class ModeloAdmin(admin.ModelAdmin):
    list_display = ('nome', 'id')
    
    inlines = [ComponenteInline, AcessorioInline]


@admin.register(PerfilAluminio)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'descricao', 'linha', 'peso_kg_metro', 'preco_kg_atual')
    search_fields = ('codigo', 'descricao')
    list_filter = ('linha',)



@admin.register(Acessorio)
class AcessorioAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'descricao', 'preco_unitario')
    search_fields = ('codigo', 'descricao')


@admin.register(ClienteSerralheria)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'telefone', 'endereco', 'data_cadastro')
    search_fields = ('nome', 'telefone')


class ItemOrcamentoInline(admin.TabularInline):
    model = ItemOrcamento
    extra = 0
    readonly_fields = ('modelo', 'largura', 'altura', 'quantidade')
    can_delete = False

@admin.register(OrcamentoSerralheria)
class OrcamentoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'data', 'total_estimado', 'status')
    list_filter = ('status', 'data')
    inlines = [ItemOrcamentoInline] 