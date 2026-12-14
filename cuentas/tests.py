
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class RegistroTests(TestCase):

    def test_pagina_registro_carga(self):
        respuesta = self.client.get(reverse('registro'))
        self.assertEqual(respuesta.status_code, 200)

    def test_usuario_puede_registrarse(self):
        respuesta = self.client.post(
            reverse('registro'),
            {
                'username': 'estudiante3',
                'email': 'estudiante3@example.com',
                'password1': 'ClaveSegura123!',
                'password2': 'ClaveSegura123!',
            }
        )

        self.assertTrue(
            User.objects.filter(username='estudiante3').exists()
        )

        self.assertRedirects(
            respuesta,
            reverse('lista_cultivos')
        )
