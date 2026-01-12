from django.db import models


class PerfilAluminio(models.Model):
    LINHAS = [
        ('SUPREMA', 'Linha Suprema'),
        ('MEGA32', 'Linha Mega 32'),
        ('GOLD', 'Linha Gold'),
        ('TEMPERADO', 'Vidro Temperado'),
    ]
    
    codigo = models.CharField(max_length=20, unique=True) 
    descricao = models.CharField(max_length=200) 
    linha = models.CharField(max_length=20, choices=LINHAS)
    peso_kg_metro = models.DecimalField(max_digits=5, decimal_places=3)
    preco_kg_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    imagem_perfil = models.ImageField(upload_to='perfis/', null=True, blank=True)

    def __str__(self):
        return f"{self.codigo} - {self.descricao}"
    
class Acessorio(models.Model):
    codigo = models.CharField(max_length=50, unique=True) 
    descricao = models.CharField(max_length=200) 
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2) 
    
    def __str__(self):
        return f"{self.descricao} (R$ {self.preco_unitario})"


class ModeloEsquadria(models.Model):
    
    CATEGORIAS = [
        ('SUPREMA', 'Linha Suprema'),
        ('GOLD', 'Linha Gold'),
        ('TEMPERADO', 'Vidro Temperado'),
        ('INTEGRADA', 'Linha Integrada'),
        ('PADRAO', 'Linha Padrão (Portões)'),
    ]

    nome = models.CharField(max_length=100)
    
    
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    
    
    imagem = models.ImageField(upload_to='tipologias/', null=True, blank=True)

    def __str__(self):
        return f"{self.nome} ({self.categoria})"


class ComponenteModelo(models.Model):
    TIPO_MEDIDA = [
        ('L', 'Baseado na Largura (L)'),
        ('A', 'Baseado na Altura (A)'),
    ]
    
    modelo = models.ForeignKey(ModeloEsquadria, on_delete=models.CASCADE, related_name='componentes')
    perfil = models.ForeignKey(PerfilAluminio, on_delete=models.PROTECT)
    
    quantidade = models.IntegerField(default=1)
    referencia_medida = models.CharField(max_length=1, choices=TIPO_MEDIDA)
    fator_multiplicacao = models.DecimalField(max_digits=5, decimal_places=3, default=1.0) # 1.0 = Medida Cheia
    desconto_acrescimo_mm = models.DecimalField(max_digits=6, decimal_places=1, default=0) # -35mm
    angulo_corte = models.CharField(max_length=20, default="90°")

    def __str__(self):
        return f"{self.perfil.codigo} p/ {self.modelo.nome}"
    
class ComponenteAcessorio(models.Model):
    modelo = models.ForeignKey('ModeloEsquadria', on_delete=models.CASCADE, related_name='acessorios')
    acessorio = models.ForeignKey(Acessorio, on_delete=models.PROTECT)
    
    quantidade = models.IntegerField(default=1) 
    
    def __str__(self):
        return f"{self.quantidade}x {self.acessorio.descricao}"
    

class ClienteSerralheria(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=255, blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class OrcamentoSerralheria(models.Model):
    STATUS_CHOICES = [
        ('RASCUNHO', 'Em Aberto'),
        ('APROVADO', 'Aprovado'),
        ('FINALIZADO', 'Entregue'),
    ]
    cliente = models.ForeignKey(ClienteSerralheria, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    total_estimado = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='RASCUNHO')

    def __str__(self):
        return f"Orçamento #{self.id} - {self.cliente.nome}"


class ItemOrcamento(models.Model):
    orcamento = models.ForeignKey(OrcamentoSerralheria, on_delete=models.CASCADE, related_name='itens')
    modelo = models.ForeignKey(ModeloEsquadria, on_delete=models.PROTECT)
    
    largura = models.DecimalField(max_digits=6, decimal_places=1) 
    altura = models.DecimalField(max_digits=6, decimal_places=1) 
    quantidade = models.IntegerField(default=1)
    
    preco_cobrado = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    
    plano_corte_texto = models.TextField(blank=True, null=True) 

    def __str__(self):
        return f"{self.quantidade}x {self.modelo.nome}"
    