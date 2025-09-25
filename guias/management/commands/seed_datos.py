from django.core.management.base import BaseCommand
from pedidos.models import Pedido
from transportadores.models import Transportador
from guias.models import GuiaEnvio

class Command(BaseCommand):
    help = "Crea transportadores, pedidos y guías de prueba (ASR: estados=recibido/en_transito/entregado)"

    def handle(self, *args, **kwargs):
        t1, _ = Transportador.objects.get_or_create(codigo="TCC",   defaults={"nombre": "TCC"})
        t2, _ = Transportador.objects.get_or_create(codigo="SERVI", defaults={"nombre": "Servientrega"})
        t3, _ = Transportador.objects.get_or_create(codigo="COORD", defaults={"nombre": "Coordinadora"})

        for i in range(1, 21):
            p, _ = Pedido.objects.get_or_create(
                id_externo=f"ORD-{i:05d}",
                defaults={"estado_pedido": "pagado", "total": 100000 + i}
            )
            tr = [t1, t2, t3][i % 3]
            GuiaEnvio.objects.get_or_create(
                numero_guia=f"TRK-{i:06d}",
                defaults=dict(
                    pedido=p,
                    transportador=tr,
                    estado_envio="recibido",  # ASR: estado inicial
                    destinatario=f"Cliente {i}",
                    direccion="Calle 123 #45-67",
                    ciudad="Bogotá",
                    pais="CO",
                    peso_kg=1.0,
                    largo_cm=10,
                    ancho_cm=10,
                    alto_cm=10,
                    valor_declarado=50000,
                )
            )
        self.stdout.write(self.style.SUCCESS("Seed listo con estados ASR (recibido/en_transito/entregado)."))
