
from datetime import date

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from .models import Cultivo


class CultivoTests(TestCase):

    def setUp(self):
        self.usuario = User.objects.create_user(
            username='estudiante1',
            password='ClaveSegura123'
        )

        self.otro_usuario = User.objects.create_user(
            username='estudiante2',
            password='ClaveSegura456'
        )

        self.cultivo = Cultivo.objects.create(
            nombre='Tomate',
            especie='Tomate riñón',
            fecha_siembra=date(2026, 12, 1),
            notas='Planta de prueba',
            propietario=self.usuario
        )

    def test_inicio_carga_correctamente(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.status_code, 200)

    def test_usuario_debe_iniciar_sesion_para_ver_cultivos(self):
        respuesta = self.client.get(reverse('lista_cultivos'))
        self.assertEqual(respuesta.status_code, 302)

    def test_usuario_puede_ver_sus_cultivos(self):
        self.client.login(
            username='estudiante1',
            password='ClaveSegura123'
        )

        respuesta = self.client.get(reverse('lista_cultivos'))

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Tomate')

    def test_usuario_no_ve_cultivos_de_otra_persona(self):
        self.client.login(
            username='estudiante2',
            password='ClaveSegura456'
        )

        respuesta = self.client.get(reverse('lista_cultivos'))

        self.assertEqual(respuesta.status_code, 200)
        self.assertNotContains(respuesta, 'Tomate')

    def test_usuario_no_puede_ver_detalle_ajeno(self):
        self.client.login(
            username='estudiante2',
            password='ClaveSegura456'
        )

        respuesta = self.client.get(
            reverse('detalle_cultivo', args=[self.cultivo.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_puede_registrar_cultivo(self):
        self.client.login(
            username='estudiante1',
            password='ClaveSegura123'
        )

        respuesta = self.client.post(
            reverse('crear_cultivo'),
            {
                'nombre': 'Lechuga',
                'especie': 'Lechuga verde',
                'fecha_siembra': '2026-12-10',
                'notas': 'Cultivo de prueba',
            }
        )

        self.assertEqual(respuesta.status_code, 302)

        self.assertTrue(
            Cultivo.objects.filter(
                nombre='Lechuga',
                propietario=self.usuario
            ).exists()
        )
